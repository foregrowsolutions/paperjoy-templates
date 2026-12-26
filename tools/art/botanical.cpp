// Draws eucalyptus leaves and cream roses for the edges of a card, by following light through a small 3D scene.
// Our own picture: no stock photos. Units match the card (300 x 375), y counted from the top in the scene file.
//   clang++ -O3 -ffast-math -std=c++17 botanical.cpp -o botanical && ./botanical out.pam 4 200
#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <thread>
#include <vector>
using namespace std;
static const double EXPOSURE = .86;
struct V { double x, y, z; };
static V operator+(V a, V b) { return {a.x + b.x, a.y + b.y, a.z + b.z}; }
static V operator-(V a, V b) { return {a.x - b.x, a.y - b.y, a.z - b.z}; }
static V operator*(V a, double k) { return {a.x * k, a.y * k, a.z * k}; }
static V operator*(V a, V b) { return {a.x * b.x, a.y * b.y, a.z * b.z}; }
static double dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static V cross(V a, V b) { return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
static V norm(V a) { double l = sqrt(dot(a, a)); return l > 0 ? a * (1 / l) : V{0, 0, 1}; }
static V mix(V a, V b, double t) { return a * (1 - t) + b * t; }
struct Rng { uint64_t s; double operator()() { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return (s >> 11) * (1.0 / 9007199254740992.0); } double in(double a, double b) { return a + (b - a) * (*this)(); } };
static double lin(int v) { double c = v / 255.0; return c <= .04045 ? c / 12.92 : pow((c + .055) / 1.055, 2.4); }
static V hex(int h) { return {lin(h >> 16 & 255), lin(h >> 8 & 255), lin(h & 255)}; }

// ---- triangles
struct Tri { V a, e1, e2, na, nb, nc, ca, cb, cc; float thin, gloss; };
static vector<Tri> tris;
static Rng R{0x9E3779B97F4A7C15ull};
/** A bent sheet: f(u, v) gives the point, col(u, v) its colour; u, v in 0..1. thin = light that shines through. */
static void sheet(int nu, int nv, function<V(double, double)> f, function<V(double, double)> col, float thin, float gloss) {
    vector<V> p((nu + 1) * (nv + 1)), n(p.size(), V{0, 0, 0}), c(p.size());
    auto id = [&](int i, int j) { return i * (nv + 1) + j; };
    for (int i = 0; i <= nu; i++) for (int j = 0; j <= nv; j++) { p[id(i, j)] = f(double(i) / nu, double(j) / nv); p[id(i, j)].z = max(p[id(i, j)].z, .4 + .02 * j); /* never through the paper */ c[id(i, j)] = col(double(i) / nu, double(j) / nv); }
    vector<array<int, 3>> t;
    for (int i = 0; i < nu; i++) for (int j = 0; j < nv; j++) { t.push_back({id(i, j), id(i + 1, j), id(i + 1, j + 1)}); t.push_back({id(i, j), id(i + 1, j + 1), id(i, j + 1)}); }
    for (auto& q : t) { V k = cross(p[q[1]] - p[q[0]], p[q[2]] - p[q[0]]); for (int i : q) n[i] = n[i] + k; }
    for (auto& k : n) k = norm(k);
    for (auto& q : t) { V k = cross(p[q[1]] - p[q[0]], p[q[2]] - p[q[0]]); if (dot(k, k) < 1e-12) continue; tris.push_back({p[q[0]], p[q[1]] - p[q[0]], p[q[2]] - p[q[0]], n[q[0]], n[q[1]], n[q[2]], c[q[0]], c[q[1]], c[q[2]], thin, gloss}); }
}
static void tube(vector<V> c, double r0, double r1, V col) {
    int n = c.size() - 1;
    sheet(n, 8, [&](double u, double v) { int i = min(n - 1, int(u * n + 1e-9)); double f = u * n - i; V p = mix(c[i], c[i + 1], f), d = norm(c[min(n, i + 1)] - c[max(0, i)]); V s = norm(cross(d, {0, 0, 1})), k = cross(s, d); double a = v * 2 * M_PI, r = r0 + (r1 - r0) * u; return p + s * (cos(a) * r) + k * (sin(a) * r); }, [&](double, double) { return col; }, 0, .1f);
}
/** One leaf from base b, pointing along d, its face turned to up; round = width / length. */
static void leaf(V b, V d, V up, double L, double round, double bend, double fold, V col, V vein, double pointed) {
    d = norm(d); V s = norm(cross(d, up)); V n = cross(s, d); double tw = R.in(-.25, .25), wav = R.in(0, 6.28), shade = R.in(.86, 1.12);
    auto width = [=](double t) { double k = pow(sin(M_PI * pow(t, pointed < .5 ? .82 : .72)), pointed < .5 ? .62 : .95); return L * round * .5 * k; };
    sheet(22, 12, [=](double t, double v) {
        double q = 2 * v - 1, w = width(min(.9995, max(.0005, t))), a = bend * t; // the middle line curves over
        double along = fabs(bend) < 1e-3 ? t * L : L * sin(a) / bend, rise = fabs(bend) < 1e-3 ? 0 : -L * (1 - cos(a)) / bend;
        double x = q * w, h = fold * fabs(q) * w - .10 * w * q * q + .035 * L * sin(wav + t * 7 + q * 2) * fabs(q) + tw * x * t;
        return b + d * along + s * x + n * (rise + h);
    }, [=](double t, double v) {
        double q = fabs(2 * v - 1); double mid = exp(-pow(q / .07, 2)), side = pow(max(0.0, cos((t * 9 + q * 2.6) * M_PI)), 14) * .16 * (1 - q * .4);
        V c = col * (shade * (.93 + .12 * t)); c = mix(c, vein, min(.75, mid * .6 + side)); return mix(c, V{.62, .45, .33}, .16 * pow(q, 6)); // a dry rim
    }, .34f, .5f);
}
/** A branch along a curve with leaves in pairs that get smaller towards the tip. */
static void branch(V a, V m, V b, int pairs, double L, double round, V col, V vein, V stem, double spread, double pointed, double from = .1) {
    auto at = [=](double t) { return a * ((1 - t) * (1 - t)) + m * (2 * t * (1 - t)) + b * (t * t); };
    vector<V> c; for (int i = 0; i <= 24; i++) c.push_back(at(i / 24.0)); tube(c, .95, .4, stem);
    for (int i = 0; i < pairs; i++) {
        double t = from + (1 - from) * (i + .15) / pairs; V p = at(t), d = norm(at(min(1.0, t + .02)) - at(t - .02)), s = norm(cross({0, 0, 1}, d));
        double k = (1 - .5 * t) * R.in(.88, 1.12);
        for (int g : {-1, 1}) {
            double sp = spread * R.in(.8, 1.2); V dir = d * cos(sp) + s * (g * sin(sp)) + V{0, 0, R.in(-.05, .38)}; V up = norm(V{R.in(-.42, .42), R.in(-.42, .42), 1});
            leaf(p + d * R.in(-1.2, 1.2), dir, up, L * k, round * R.in(.9, 1.1), R.in(.1, .75), R.in(.05, .32), col * R.in(.85, 1.15), vein, pointed);
        }
    }
    leaf(at(.985), norm(at(1) - at(.95)) + V{0, 0, .1}, {R.in(-.2, .2), .1, 1}, L * .52, round * .85, .3, .2, col, vein, pointed);
}
/** A garden rose seen from the front: petals wind outwards, open more and curl at the lip. */
static void rose(V c, double D, V inner, V outer, V axis) {
    V z = norm(axis), x = norm(cross({0, 1, 0}, z)), y = cross(z, x); const int N = 34; double rad = D / 2;
    for (int i = 0; i < N; i++) {
        double q = pow((i + .5) / N, .82), ph = i * 2.39996 + R.in(-.12, .12), top = rad * (.07 + .90 * q), H = rad * (.92 - .62 * pow(q, 1.5)), half = 1.45 - .72 * q;
        double curl = q * R.in(.8, 1.2), lift = R.in(-.03, .03) * rad, w1 = R.in(0, 6.28), dip = R.in(.0, .10) * q, tint = R.in(.95, 1.04);
        sheet(20, 22, [=](double t, double v) {
            double s = 2 * v - 1, edge = 1 - .30 * pow(fabs(s), 3.2) - dip * exp(-pow(s / .22, 2)), k = t * edge;
            double r = top * (.10 + .90 * pow(k, .62)), h = H * (1 - pow(1 - k, 2.0));
            double lip = max(0.0, k - .66) / .34; r += rad * .15 * curl * lip * lip; h -= rad * .20 * curl * lip * lip * (1 + .35 * cos(3 * s + w1));
            r *= 1 + .045 * sin(w1 + s * 4 + k * 3) * k; double a = ph + s * half * (.55 + .45 * k) + .1 * q * k;
            return c + x * (cos(a) * r) + y * (sin(a) * r) + z * (h + lift - q * rad * .16);
        }, [=](double t, double v) { double s = fabs(2 * v - 1); V col = mix(inner, outer, min(1.0, .15 + q * .75 + t * .35)); return mix(col, outer * V{1.03, .97, .92}, .25 * pow(t, 6)) * (tint * (.97 + .03 * cos(s * 40 + t * 3))); }, .42f, .12f);
    }
}
static void bead(V c, double r, V col) { sheet(10, 14, [=](double u, double v) { double a = u * M_PI, b = v * 2 * M_PI; return c + V{sin(a) * cos(b), sin(a) * sin(b), cos(a)} * r; }, [=](double, double) { return col; }, .3f, .1f); }
/** Baby's breath: thin stems with tiny white blossoms. */
static void breath(V a, V dir, double L, int n) {
    dir = norm(dir); V s = norm(cross({0, 0, 1}, dir)); V end = a + dir * L; tube({a, a + dir * (L * .5) + s * 1.2, end}, .28, .16, hex(0x9aa482));
    for (int i = 0; i < n; i++) { double t = R.in(.35, 1), g = R.in(-1, 1); V b = a + dir * (L * t), e = b + dir * R.in(2, 6) + s * (g * L * .24) + V{0, 0, R.in(1, 7)}; tube({b, mix(b, e, .5) + dir * .6, e}, .16, .12, hex(0x9aa482));
        for (int k = 0; k < 5; k++) { double f = k * 1.2566 + g; bead(e + V{cos(f) * .75, sin(f) * .75, 0}, .62, hex(0xfdf8f0)); } bead(e + V{0, 0, .5}, .5, hex(0xf3e2b8)); }
}

// ---- finding what a ray meets
struct Node { V lo, hi; int l, r, first, count; };
static vector<Node> nodes;
static int build(int a, int b) {
    Node n; n.lo = {1e18, 1e18, 1e18}; n.hi = {-1e18, -1e18, -1e18}; n.first = a; n.count = 0; n.l = n.r = -1; V cl = n.lo, ch = n.hi;
    auto grow = [](V& lo, V& hi, V p) { lo = {min(lo.x, p.x), min(lo.y, p.y), min(lo.z, p.z)}; hi = {max(hi.x, p.x), max(hi.y, p.y), max(hi.z, p.z)}; };
    for (int i = a; i < b; i++) { V p = tris[i].a, q = p + tris[i].e1, r = p + tris[i].e2; grow(n.lo, n.hi, p); grow(n.lo, n.hi, q); grow(n.lo, n.hi, r); grow(cl, ch, (p + q + r) * (1 / 3.0)); }
    int me = nodes.size(); nodes.push_back(n); if (b - a <= 4) { nodes[me].count = b - a; return me; }
    V e = ch - cl; int ax = e.x > e.y && e.x > e.z ? 0 : e.y > e.z ? 1 : 2; auto key = [&](const Tri& t) { V c = t.a * 3 + t.e1 + t.e2; return ax == 0 ? c.x : ax == 1 ? c.y : c.z; };
    int m = (a + b) / 2; nth_element(tris.begin() + a, tris.begin() + m, tris.begin() + b, [&](const Tri& s, const Tri& t) { return key(s) < key(t); });
    int l = build(a, m), r = build(m, b); nodes[me].l = l; nodes[me].r = r; return me;
}
struct Hit { double t = 1e18, u = 0, v = 0; const Tri* k = nullptr; };
static bool trace(V o, V d, Hit& h, bool any = false) {
    V i{1 / (fabs(d.x) < 1e-12 ? 1e-12 : d.x), 1 / (fabs(d.y) < 1e-12 ? 1e-12 : d.y), 1 / (fabs(d.z) < 1e-12 ? 1e-12 : d.z)}; int st[64], n = 0; st[n++] = 0;
    while (n) {
        const Node& b = nodes[st[--n]]; double x0 = (b.lo.x - o.x) * i.x, x1 = (b.hi.x - o.x) * i.x, y0 = (b.lo.y - o.y) * i.y, y1 = (b.hi.y - o.y) * i.y, z0 = (b.lo.z - o.z) * i.z, z1 = (b.hi.z - o.z) * i.z;
        double a = max(max(min(x0, x1), min(y0, y1)), max(min(z0, z1), 0.0)), c = min(min(max(x0, x1), max(y0, y1)), min(max(z0, z1), h.t)); if (a > c) continue;
        if (b.count) for (int j = b.first; j < b.first + b.count; j++) {
            const Tri& t = tris[j]; V p = cross(d, t.e2); double q = dot(t.e1, p); if (fabs(q) < 1e-12) continue; q = 1 / q; V s = o - t.a; double u = dot(s, p) * q; if (u < 0 || u > 1) continue;
            V w = cross(s, t.e1); double v = dot(d, w) * q; if (v < 0 || u + v > 1) continue; double e = dot(t.e2, w) * q; if (e < 1e-3 || e >= h.t) continue; h = {e, u, v, &t}; if (any) return true;
        } else { st[n++] = b.l; st[n++] = b.r; }
    }
    return h.k != nullptr;
}

// ---- light: a big window on the upper left and a bright room
struct Box { V dir, r, u; double hw, hh; V L; };
static vector<Box> lights;
static void addLight(V dir, double hw, double hh, V L) { V n = norm(dir), r = norm(cross({0, 1, 0}, n)); lights.push_back({n, r, cross(n, r), hw, hh, L}); }
static V sky(V d) { double k = .5 + .5 * d.y; return (V{.52, .46, .41} * (1 - k) + V{.92, .90, .87} * k) * .80; }
static V around(V n, Rng& r) { double u = r(), f = 2 * M_PI * r(), q = sqrt(u); V t = norm(fabs(n.x) > .6 ? cross({0, 1, 0}, n) : cross({1, 0, 0}, n)), s = cross(n, t); return t * (q * cos(f)) + s * (q * sin(f)) + n * sqrt(1 - u); }
static V direct(V p, V n, Rng& r, double* full = nullptr, double* seen = nullptr) {
    V sum{0, 0, 0};
    for (auto& b : lights) { double a = (2 * r() - 1) * b.hw, c = (2 * r() - 1) * b.hh, l2 = 1 + a * a + c * c; V d = (b.dir + b.r * a + b.u * c) * (1 / sqrt(l2)); double k = dot(n, d); if (k <= 0) continue;
        double w = k * 4 * b.hw * b.hh / (l2 * sqrt(l2)) / M_PI; Hit h; bool no = trace(p + n * .02, d, h, true); if (full) { *full += w; if (!no) *seen += w; } if (!no) sum = sum + b.L * w; }
    return sum;
}
static V shade(V o, V d, Rng& r, int depth) {
    Hit h; trace(o, d, h);
    if (d.z < -1e-6) { double t = -o.z / d.z; if (t > 1e-3 && t < h.t) return V{.95, .88, .80} * .80; }
    if (!h.k) return sky(d); if (depth > 4) return {.2, .2, .16};
    const Tri& k = *h.k; double w = 1 - h.u - h.v; V n = norm(k.na * w + k.nb * h.u + k.nc * h.v), g = norm(cross(k.e1, k.e2)), c = k.ca * w + k.cb * h.u + k.cc * h.v;
    if (dot(n, g) < 0) g = g * -1; if (dot(g, d) > 0) { n = n * -1; g = g * -1; } V p = o + d * h.t;
    if (r() < k.thin) { V m = n * -1; return c * V{1.06, 1.05, .82} * (direct(p - g * .02, m, r) + shade(p - g * .02, around(m, r), r, depth + 1)); }
    V light = direct(p + g * .01, n, r) + shade(p + g * .01, around(n, r), r, depth + 1); V out = c * light;
    if (depth == 0 && k.gloss > 0) for (auto& b : lights) { V q = norm(b.dir - d); double s = pow(max(0.0, dot(n, q)), 26) * k.gloss * .11; Hit z; if (s > .003 && !trace(p + g * .02, b.dir, z, true)) out = out + b.L * s; } // a waxy sheen
    return out;
}
static double tone(double x) { x = max(0.0, x) * EXPOSURE; x = (x * (2.51 * x * .62 + .30)) / (x * (2.43 * x * .62 + .55) + .14); x = min(1.0, x); return x <= .0031308 ? 12.92 * x : 1.055 * pow(x, 1 / 2.4) - .055; }

int main(int argc, char** argv) {
    int K = atoi(argv[2]), N = atoi(argv[3]); const int W = 300 * K, H = 375 * K;
    auto at = [](double x, double y, double z) { return V{x, 375 - y, z}; };
#include "botanical.inc"
    addLight({-.60, .62, .62}, .55, .45, V{1, .965, .91} * 4.2); addLight({.75, .2, .65}, .3, .5, V{.95, .97, 1} * .9);
    nodes.reserve(tris.size()); build(0, tris.size()); fprintf(stderr, "%zu triangles\n", tris.size());
    vector<float> out(W * H * 4); atomic<int> row{0}; vector<thread> pool;
    for (unsigned t = 0; t < max(2u, thread::hardware_concurrency() - 2); t++) pool.emplace_back([&] {
        for (int y; (y = row++) < H;) for (int x = 0; x < W; x++) {
            Rng r{(uint64_t)(y * W + x + 1) * 0x9E3779B97F4A7C15ull}; for (int i = 0; i < 4; i++) r();
            double cr = 0, cg = 0, cb = 0, al = 0;
            for (int s = 0; s < N; s++) {
                V o{(x + r()) / K, 375 - (y + r()) / K, 300}, d{0, 0, -1}; Hit h; trace(o, d, h);
                if (h.k) { V v = shade(o, d, r, 0); double m = max(v.x, max(v.y, v.z)); if (m > 6) v = v * (6 / m); cr += v.x; cg += v.y; cb += v.z; al += 1; }
                else { V p{o.x, o.y, 0}; double full = 0, seen = 0; direct(p, {0, 0, 1}, r, &full, &seen); Hit q; bool amb = trace(p + V{0, 0, .02}, around({0, 0, 1}, r), q, true); double dark = .30 * (1 - seen / full) + .20 * (amb ? 1 : 0); al += dark; cr += .055 * dark; cg += .03 * dark; cb += .016 * dark; }
            }
            float* o = &out[(y * W + x) * 4]; double k = al > 0 ? 1 / al : 0; o[0] = tone(cr * k); o[1] = tone(cg * k); o[2] = tone(cb * k); o[3] = al / N;
        }
    });
    for (auto& t : pool) t.join();
    FILE* f = fopen(argv[1], "wb"); fprintf(f, "P7\nWIDTH %d\nHEIGHT %d\nDEPTH 4\nMAXVAL 255\nTUPLTYPE RGB_ALPHA\nENDHDR\n", W, H);
    vector<uint8_t> b(out.size()); for (size_t i = 0; i < b.size(); i++) b[i] = (uint8_t)(min(1.f, max(0.f, out[i])) * 255 + .5f); fwrite(b.data(), 1, b.size(), f); fclose(f);
}
