// Draws the pictures for the birthday cards (balloons, cakes, gifts, dinosaurs, a unicorn ...), by following light
// through small 3D scenes. Our own pictures: no stock photos. Units match the card; y counts from the top in the scenes.
//   clang++ -O3 -ffast-math -std=c++17 party.cpp -o party && ./party <scene> out.pam 4 160
// The scenes are in party_scenes.inc.
#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <string>
#include <thread>
#include <vector>
using namespace std;
struct V { double x, y, z; };
static V operator+(V a, V b) { return {a.x + b.x, a.y + b.y, a.z + b.z}; }
static V operator-(V a, V b) { return {a.x - b.x, a.y - b.y, a.z - b.z}; }
static V operator*(V a, double k) { return {a.x * k, a.y * k, a.z * k}; }
static V operator*(V a, V b) { return {a.x * b.x, a.y * b.y, a.z * b.z}; }
static double dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static V cross(V a, V b) { return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
static double len(V a) { return sqrt(dot(a, a)); }
static V norm(V a) { double l = len(a); return l > 0 ? a * (1 / l) : V{0, 0, 1}; }
static V mix(V a, V b, double t) { return a * (1 - t) + b * t; }
static double clamp01(double x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
static double step(double a, double b, double x) { x = clamp01((x - a) / (b - a)); return x * x * (3 - 2 * x); }
static double top(V v) { return max(v.x, max(v.y, v.z)); }
struct Rng { uint64_t s; double operator()() { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return (s >> 11) * (1.0 / 9007199254740992.0); } double in(double a, double b) { return a + (b - a) * (*this)(); } };
static double lin(int v) { double c = v / 255.0; return c <= .04045 ? c / 12.92 : pow((c + .055) / 1.055, 2.4); }
static V hex(int h) { return {lin(h >> 16 & 255), lin(h >> 8 & 255), lin(h & 255)}; }

// ---- materials
struct Mat { double rough = .4; double coat = 0; double glow = .05; double thin = 0; bool metal = false, glass = false; double emit = 0; };
static vector<Mat> mats{
    {.035, 1, .10}, {.38, .6, .07}, {.12, 1, 0, 0, true}, {.055, 1, 0, 0, true}, {.26, .9, .05}, {.5, 0, .04}, {.5, 0, .12, .35}, {.02, 1, 0, 0, false, true}, {.5, 0, 0, 0, false, false, 1}, {.10, 1, .06}};
enum { LATEX, CLAY, GOLD, FOIL, SATIN, MATT, PETAL, GLASS, FLAME, PLASTIC };

// ---- placing things: the current frame
struct Frame { V a{1, 0, 0}, b{0, 1, 0}, c{0, 0, 1}, o{0, 0, 0}; V operator()(V p) const { return o + a * p.x + b * p.y + c * p.z; } V dir(V p) const { return a * p.x + b * p.y + c * p.z; } };
static Frame F; static double CH = 375;
static V rot(V p, double rx, double ry, double rz) {
    rx *= M_PI / 180; ry *= M_PI / 180; rz *= M_PI / 180; p = {p.x * cos(ry) + p.z * sin(ry), p.y, -p.x * sin(ry) + p.z * cos(ry)};
    p = {p.x, p.y * cos(rx) - p.z * sin(rx), p.y * sin(rx) + p.z * cos(rx)}; return {p.x * cos(rz) - p.y * sin(rz), p.x * sin(rz) + p.y * cos(rz), p.z}; }
/** Things built next stand at (x, y) of the card, z towards the viewer; tilt shows them from above, yaw turns, roll leans left. */
static void place(double x, double y, double z, double s = 1, double tilt = 0, double yaw = 0, double roll = 0) { F = {rot({s, 0, 0}, tilt, yaw, roll), rot({0, s, 0}, tilt, yaw, roll), rot({0, 0, s}, tilt, yaw, roll), {x, CH - y, z}}; }
static void world() { F = Frame(); }
static V at(double x, double y, double z) { return {x, CH - y, z}; }
struct Inside { Frame old; Inside(V o, double s = 1, double tilt = 0, double yaw = 0, double roll = 0) : old(F) { Frame n; n.o = F(o); n.a = F.dir(rot({s, 0, 0}, tilt, yaw, roll)); n.b = F.dir(rot({0, s, 0}, tilt, yaw, roll)); n.c = F.dir(rot({0, 0, s}, tilt, yaw, roll)); F = n; } ~Inside() { F = old; } };

// ---- shapes, all made of small triangles
struct Tri { V a, e1, e2, na, nb, nc; array<float, 9> col; int m; };
static vector<Tri> tris; static Rng R{0x9E3779B97F4A7C15ull};
using Fn = function<V(double, double)>;
static void tri(V a, V b, V c, V na, V nb, V nc, V ca, V cb, V cc, int m) { V k = cross(b - a, c - a); if (dot(k, k) < 1e-14) return; tris.push_back({a, b - a, c - a, na, nb, nc, {(float)ca.x, (float)ca.y, (float)ca.z, (float)cb.x, (float)cb.y, (float)cb.z, (float)cc.x, (float)cc.y, (float)cc.z}, m}); }
/** A bent sheet: f(u, v) gives the point, col(u, v) its colour. wrap: v = 0 and v = 1 are the same line. */
static void sheet(int nu, int nv, Fn f, Fn col, int m, bool wrap = false, Fn nf = nullptr) {
    vector<V> p((nu + 1) * (nv + 1)), n(p.size(), V{0, 0, 0}), c(p.size()); auto id = [&](int i, int j) { return i * (nv + 1) + j; };
    for (int i = 0; i <= nu; i++) for (int j = 0; j <= nv; j++) { double u = double(i) / nu, v = double(j) / nv; p[id(i, j)] = F(f(u, v)); c[id(i, j)] = col(u, v); if (nf) n[id(i, j)] = norm(F.dir(nf(u, v))); }
    auto each = [&](auto g) { for (int i = 0; i < nu; i++) for (int j = 0; j < nv; j++) { g(id(i, j), id(i + 1, j), id(i + 1, j + 1)); g(id(i, j), id(i + 1, j + 1), id(i, j + 1)); } };
    if (!nf) { each([&](int a, int b, int d) { V k = cross(p[b] - p[a], p[d] - p[a]); n[a] = n[a] + k; n[b] = n[b] + k; n[d] = n[d] + k; });
        if (wrap) for (int i = 0; i <= nu; i++) n[id(i, 0)] = n[id(i, nv)] = n[id(i, 0)] + n[id(i, nv)]; for (auto& k : n) k = norm(k); }
    each([&](int a, int b, int d) { tri(p[a], p[b], p[d], n[a], n[b], n[d], c[a], c[b], c[d], m); });
}
static Fn flat(V c) { return [=](double, double) { return c; }; }
using Pts = vector<array<double, 2>>;
static array<double, 2> curve(const Pts& p, double t) { int n = p.size() - 1; double f = t * n; int i = min(n - 1, (int)f); f -= i; auto P = [&](int k) { return p[max(0, min(n, k))]; }; array<double, 2> o; for (int k = 0; k < 2; k++) { double a = P(i - 1)[k], b = P(i)[k], c = P(i + 1)[k], d = P(i + 2)[k]; o[k] = b + .5 * f * (c - a + f * (2 * a - 5 * b + 4 * c - d + f * (3 * (b - c) + d - a))); } return o; }
/** Turned on a lathe: profile points are (radius, height); wave(angle, t) can swell the radius. */
static void lathe(Pts pr, Fn col, int m, int nu = 48, int nv = 64, function<double(double, double)> wave = nullptr) {
    sheet(nu, nv, [=](double t, double v) { auto q = curve(pr, t); double a = v * 2 * M_PI, r = max(.0005, q[0]) * (wave ? wave(a, t) : 1); return V{-sin(a) * r, q[1], -cos(a) * r}; }, col, m, true); }
static void ball(V c, V r, V col, int m, int n = 28) { sheet(n, n * 2, [=](double t, double v) { double a = v * 2 * M_PI, b = t * M_PI; return c + V{-sin(a) * sin(b) * r.x, cos(b) * r.y, -cos(a) * sin(b) * r.z}; }, flat(col), m, true); }
static void ball(V c, double r, V col, int m, int n = 28) { ball(c, {r, r, r}, col, m, n); }
static V along(const vector<V>& c, double t) { int n = c.size() - 1; double f = t * n; int i = min(n - 1, (int)f); f -= i; auto P = [&](int k) { return c[max(0, min(n, k))]; }; V a = P(i - 1), b = P(i), d = P(i + 1), e = P(i + 2); return b + (d - a + (a * 2 - b * 5 + d * 4 - e + ((b - d) * 3 + e - a) * f) * f) * (.5 * f); }
/** A round rope through the points; r(t) its thickness. */
static void rope(vector<V> c, function<double(double)> r, Fn col, int m, int nu = 40, int nv = 12) {
    sheet(nu, nv, [=](double u, double v) { V p = along(c, u), d = norm(along(c, min(1.0, u + .01)) - along(c, max(0.0, u - .01))); V s = norm(cross(d, fabs(d.z) > .9 ? V{0, 1, 0} : V{0, 0, 1})), k = cross(s, d); double a = v * 2 * M_PI; return p + (s * cos(a) + k * sin(a)) * max(.001, r(u)); }, col, m, true); }
static void rope(vector<V> c, double r, V col, int m, int nu = 40, int nv = 10) { rope(c, [=](double) { return r; }, flat(col), m, nu, nv); }
/** A box with soft edges, centred; h = half sizes. */
static void block(V c, V h, double r, Fn col, int m) {
    for (int ax = 0; ax < 3; ax++) for (int sg : {-1, 1}) {
        auto pq = [=](double u, double v, V& q, V& n) { auto g = [&](double t, double e) { const int k = 6; double x = t * 18; return x < k ? -e + r * x / k : x > 18 - k ? e - r * (18 - x) / k : -e + r + (2 * e - 2 * r) * (x - k) / (18 - 2 * k); };
            double e[3] = {h.x, h.y, h.z}, p[3]; int a = (ax + 1) % 3, b = (ax + 2) % 3; p[ax] = sg * e[ax]; p[a] = g(u, e[a]); p[b] = g(v, e[b]); double z[3], l = 0; for (int i = 0; i < 3; i++) { z[i] = max(-(e[i] - r), min(e[i] - r, p[i])); } V d{p[0] - z[0], p[1] - z[1], p[2] - z[2]}; n = norm(d); q = V{z[0], z[1], z[2]} + n * r; (void)l; };
        sheet(18, 18, [=](double u, double v) { V q, n; pq(u, v, q, n); return c + q; }, [=](double u, double v) { V q, n; pq(u, v, q, n); return col(q.x / h.x, q.y / h.y); }, m, false, [=](double u, double v) { V q, n; pq(u, v, q, n); return n; });
    } }
// soft modelling-clay shapes: f < 0 is inside
using Sdf = function<double(V)>;
static double smin(double a, double b, double k) { double h = max(k - fabs(a - b), 0.0) / k; return min(a, b) - h * h * k * .25; }
static double cap(V p, V a, V b, double r1, double r2) { V d = b - a; double t = clamp01(dot(p - a, d) / dot(d, d)); return len(p - a - d * t) - (r1 + (r2 - r1) * t); }
static double egg(V p, V c, V r) { V q = p - c; double k = len({q.x / r.x, q.y / r.y, q.z / r.z}), g = len({q.x / (r.x * r.x), q.y / (r.y * r.y), q.z / (r.z * r.z)}); return g > 0 ? k * (k - 1) / g : -min(r.x, min(r.y, r.z)); }
static void clay(Sdf f, V lo, V hi, double h, function<V(V)> col, int m) {
    int nx = (hi.x - lo.x) / h + 2, ny = (hi.y - lo.y) / h + 2, nz = (hi.z - lo.z) / h + 2; vector<float> g((size_t)nx * ny * nz); auto id = [&](int i, int j, int k) { return ((size_t)i * ny + j) * nz + k; };
    { atomic<int> q{0}; vector<thread> th; for (int t = 0; t < 6; t++) th.emplace_back([&] { for (int i; (i = q++) < nx;) for (int j = 0; j < ny; j++) for (int k = 0; k < nz; k++) g[id(i, j, k)] = f(lo + V{i * h, j * h, k * h}); }); for (auto& t : th) t.join(); }
    vector<int> at(g.size(), -1); vector<V> p, n, c;
    for (int i = 0; i + 1 < nx; i++) for (int j = 0; j + 1 < ny; j++) for (int k = 0; k + 1 < nz; k++) {
        double v[8]; int in = 0; for (int q = 0; q < 8; q++) { v[q] = g[id(i + (q & 1), j + (q >> 1 & 1), k + (q >> 2))]; in += v[q] < 0; } if (!in || in == 8) continue; V s{0, 0, 0}; int e = 0;
        for (int a = 0; a < 8; a++) for (int b : {1, 2, 4}) if (!(a & b) && (v[a] < 0) != (v[a | b] < 0)) { double t = v[a] / (v[a] - v[a | b]); auto P = [&](int q) { return V{double(q & 1), double(q >> 1 & 1), double(q >> 2)}; }; s = s + mix(P(a), P(a | b), t); e++; }
        V w = lo + (V{(double)i, (double)j, (double)k} + s * (1.0 / e)) * h; double d = h * .6; at[id(i, j, k)] = p.size(); p.push_back(F(w)); n.push_back(norm(F.dir(norm(V{f(w + V{d, 0, 0}) - f(w - V{d, 0, 0}), f(w + V{0, d, 0}) - f(w - V{0, d, 0}), f(w + V{0, 0, d}) - f(w - V{0, 0, d})})))); c.push_back(col(w)); }
    auto quad = [&](int a, int b, int d, int e) { if (min(min(a, b), min(d, e)) < 0) return; tri(p[a], p[b], p[d], n[a], n[b], n[d], c[a], c[b], c[d], m); tri(p[a], p[d], p[e], n[a], n[d], n[e], c[a], c[d], c[e], m); };
    for (int i = 1; i + 1 < nx; i++) for (int j = 1; j + 1 < ny; j++) for (int k = 1; k + 1 < nz; k++) { bool s = g[id(i, j, k)] < 0;
        if (s != (g[id(i + 1, j, k)] < 0)) quad(at[id(i, j - 1, k - 1)], at[id(i, j, k - 1)], at[id(i, j, k)], at[id(i, j - 1, k)]);
        if (s != (g[id(i, j + 1, k)] < 0)) quad(at[id(i - 1, j, k - 1)], at[id(i, j, k - 1)], at[id(i, j, k)], at[id(i - 1, j, k)]);
        if (s != (g[id(i, j, k + 1)] < 0)) quad(at[id(i - 1, j - 1, k)], at[id(i, j - 1, k)], at[id(i, j, k)], at[id(i - 1, j, k)]); }
}
/** The front of a clay shape at (x, y): where eyes and mouths are put. */
static V front(Sdf f, double x, double y, double z = 60) { for (; z > -60; z -= .1) if (f({x, y, z}) < 0) break; return {x, y, z}; }

// ---- light
struct Box { V dir, r, u; double hw, hh; V L; }; static vector<Box> lights;
struct Lamp { V p, L; }; static vector<Lamp> lamps;                         // candle flames
struct Halo { double x, y, rx, ry; V c; double a; bool disc; }; static vector<Halo> halos;  // soft glows and floor shadows on the card itself
static V paper{.67, .58, .56}, skyLo{.34, .26, .25}, skyHi{.95, .87, .84}; static double skyK = .62, expo = .80, darkA = .30, darkB = .17; static V darkC{.10, .012, .03};
static void addLight(V dir, double hw, double hh, V L) { V n = norm(dir), r = norm(cross({0, 1, 0}, n)); lights.push_back({n, r, cross(n, r), hw, hh, L}); }

struct Hole { double x, y, w, h, r; bool has(double px, double py) const { double dx = fabs(px - x - w / 2) - (w / 2 - r), dy = fabs(py - y - h / 2) - (h / 2 - r); return hypot(max(dx, 0.0), max(dy, 0.0)) + min(0.0, max(dx, dy)) <= r; } }; static vector<Hole> holes;  // photo spots: no shadow or glow falls on them
struct Powder { double x, y, r; V c; double a, seed; }; static vector<Powder> powders;       // clouds of Holi colour
static double lattice(double x, double y) { auto h = [](int i, int j) { uint32_t n = i * 374761393u + j * 668265263u; n = (n ^ (n >> 13)) * 1274126177u; return ((n ^ (n >> 16)) & 65535) / 65535.0; }; int i = (int)floor(x), j = (int)floor(y); double u = x - i, v = y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - v) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * v; }
static double cloudy(double x, double y) { double s = 0, a = .5; for (int k = 0; k < 6; k++) { s += a * lattice(x, y); x = x * 2.03 + 17.1; y = y * 2.03 + 5.3; a *= .5; } return s; }

// ---- finding what a ray meets
struct Node { V lo, hi; int l, r, first, count; }; static vector<Node> nodes;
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
    auto inv = [](double x) { return 1 / (fabs(x) < 1e-12 ? 1e-12 : x); }; V i{inv(d.x), inv(d.y), inv(d.z)}; int st[64], n = 0; st[n++] = 0;
    while (n) {
        const Node& b = nodes[st[--n]]; double x0 = (b.lo.x - o.x) * i.x, x1 = (b.hi.x - o.x) * i.x, y0 = (b.lo.y - o.y) * i.y, y1 = (b.hi.y - o.y) * i.y, z0 = (b.lo.z - o.z) * i.z, z1 = (b.hi.z - o.z) * i.z;
        double a = max(max(min(x0, x1), min(y0, y1)), max(min(z0, z1), 0.0)), c = min(min(max(x0, x1), max(y0, y1)), min(max(z0, z1), h.t)); if (a > c) continue;
        if (b.count) for (int j = b.first; j < b.first + b.count; j++) {
            const Tri& t = tris[j]; if (any && (mats[t.m].glass || mats[t.m].emit > 0)) continue; V p = cross(d, t.e2); double q = dot(t.e1, p); if (fabs(q) < 1e-12) continue; q = 1 / q; V s = o - t.a; double u = dot(s, p) * q; if (u < 0 || u > 1) continue;
            V w = cross(s, t.e1); double v = dot(d, w) * q; if (v < 0 || u + v > 1) continue; double e = dot(t.e2, w) * q; if (e < 1e-3 || e >= h.t) continue; h = {e, u, v, &t}; if (any) return true;
        } else { st[n++] = b.l; st[n++] = b.r; }
    }
    return h.k != nullptr;
}
static V sky(V d, bool boxes) {
    double k = .5 + .5 * d.y; V c = (skyLo * (1 - k) + skyHi * k) * skyK; c = c * (1 - .55 * exp(-pow((d.x - .86) / .13, 2))); c = c * (1 - .5 * exp(-pow((d.x + .1) / .07, 2)) * (d.z < .72 ? 1 : 0));
    if (boxes) for (auto& b : lights) { double z = dot(d, b.dir); if (z <= 0) continue; double u = dot(d, b.r) / z / b.hw, v = dot(d, b.u) / z / b.hh, q = pow(pow(fabs(u), 8) + pow(fabs(v), 8), .125); if (q < 1) c = c + b.L * (1 - .35 * q * q); }
    return c;
}
static V around(V n, Rng& r) { double u = r(), f = 2 * M_PI * r(), q = sqrt(u); V t = norm(fabs(n.x) > .6 ? cross({0, 1, 0}, n) : cross({1, 0, 0}, n)), s = cross(n, t); return t * (q * cos(f)) + s * (q * sin(f)) + n * sqrt(1 - u); }
static V direct(V p, V n, Rng& r, double* full = nullptr, double* seen = nullptr) {
    V sum{0, 0, 0};
    for (auto& b : lights) { double a = (2 * r() - 1) * b.hw, c = (2 * r() - 1) * b.hh, l2 = 1 + a * a + c * c; V d = (b.dir + b.r * a + b.u * c) * (1 / sqrt(l2)); double k = dot(n, d); if (k <= 0) continue;
        double w = k * 4 * b.hw * b.hh / (l2 * sqrt(l2)) / M_PI * .85; Hit h; bool no = trace(p + n * .02, d, h, true); if (full) { *full += w * b.L.y; if (!no) *seen += w * b.L.y; } if (!no) sum = sum + b.L * w; }
    if (!full) for (auto& b : lamps) { V q = b.p + V{r() - .5, r() - .5, r() - .5} * 2, d = q - p; double l = len(d); d = d * (1 / l); double k = dot(n, d); if (k <= 0) continue; Hit h; h.t = l - .5; if (!trace(p + n * .02, d, h, true)) sum = sum + b.L * (k / (l * l + 30)); }
    return sum;
}
struct Surf { V p, n, g, c; const Mat* m; };
static Surf surf(V o, V d, const Hit& h) {
    const Tri& k = *h.k; double w = 1 - h.u - h.v; auto& q = k.col; Surf s; s.m = &mats[k.m]; s.n = norm(k.na * w + k.nb * h.u + k.nc * h.v); s.g = norm(cross(k.e1, k.e2)); s.c = {q[0] * w + q[3] * h.u + q[6] * h.v, q[1] * w + q[4] * h.u + q[7] * h.v, q[2] * w + q[5] * h.u + q[8] * h.v};
    if (dot(s.n, s.g) < 0) s.g = s.g * -1; if (dot(s.g, d) > 0) { s.n = s.n * -1; s.g = s.g * -1; } if (dot(s.n, d) > -.02) s.n = norm(s.n - d * (dot(s.n, d) + .02)); s.p = o + d * h.t; return s;
}
static V gloss(V d, const Surf& s, double rough, Rng& r) { V q = norm(s.n * (1 / max(rough, 1e-4)) + around(s.n, r)); V a = d - q * (2 * dot(d, q)); if (dot(a, s.g) <= 0) a = d - s.n * (2 * dot(d, s.n)); if (dot(a, s.g) <= 0) a = d - s.g * (2 * dot(d, s.g)); return a; }
static V shade(V o, V d, Rng& r, int depth, bool boxes);
static V look(const Surf& s, V d, Rng& r, int depth, bool boxes) {
    const Mat& m = *s.m; if (m.emit > 0) return boxes ? s.c * m.emit : s.c * .2; double c = max(0.0, -dot(s.n, d)), f = pow(1 - c, 5); V p = s.p + s.g * .012;
    if (m.metal) { V k = s.c + (V{1, 1, 1} - s.c) * f; return k * shade(p, gloss(d, s, m.rough, r), r, depth + 1, boxes); }
    double K = (.045 + .955 * f * (1 - m.rough)) * m.coat; V shine{0, 0, 0}; if (!depth && K > 0) shine = shade(p, gloss(d, s, m.rough, r), r, 1, boxes) * K; // both parts at once: less grain
    double q = K <= 0 || !depth ? 0 : .2; if (q > 0 && r() < q) return shade(p, gloss(d, s, m.rough, r), r, depth + 1, boxes) * (K / q);
    if (m.thin > 0 && r() < m.thin) { V n = s.n * -1, b = s.p - s.g * .02; return shine + s.c * (direct(b, n, r) + shade(b, around(n, r), r, depth + 1, false)) * ((1 - K) / (1 - q)); }
    V body = direct(p, s.n, r) + shade(p, around(s.n, r), r, depth + 1, false) + s.c * m.glow; return shine + s.c * body * ((1 - K) / (1 - q));
}
static V shade(V o, V d, Rng& r, int depth, bool boxes) {
    for (int pass = 0; pass < 12; pass++) { Hit h; trace(o, d, h);
        if (d.z < -1e-6) { double t = -o.z / d.z; if (t > 1e-3 && t < h.t) return paper; } if (!h.k) return sky(d, boxes); Surf s = surf(o, d, h);
        if (s.m->glass) { double k = .05 + .95 * pow(1 - max(0.0, -dot(s.n, d)), 4); if (r() < k && depth < 4) { d = d - s.n * (2 * dot(d, s.n)); depth++; } o = s.p + d * .02; continue; }
        if (depth > 4) return s.c * .35; return look(s, d, r, depth, boxes); }
    return sky(d, false);
}
static double tone(double x) { x = max(0.0, x) * expo; x = (x * (2.51 * x * .62 + .30)) / (x * (2.43 * x * .62 + .55) + .14); x = min(1.0, x); return x <= .0031308 ? 12.92 * x : 1.055 * pow(x, 1 / 2.4) - .055; }

#include "party_things.inc"
#include "party_scenes.inc"
#include "festival_things.inc"
#include "festival_scenes.inc"
#include "people_scenes.inc"
#include "poster_scenes.inc"

int main(int argc, char** argv) {
    int K = atoi(argv[3]), N = atoi(argv[4]); if (!person(argv[1]) && !posters(argv[1])) { scene(argv[1]); if (tris.empty()) festival(argv[1]); } const int W = 300 * K, H = (int)CH * K;
    if (lights.empty()) { addLight({-.62, .70, .62}, .52, .42, V{1, .97, .94} * 6.2); addLight({.86, .30, .62}, .16, .62, V{1, .95, .92} * 3.4); addLight({.05, .9, -.1}, .9, .25, V{1, .93, .9} * 1.6); }
    nodes.reserve(tris.size()); build(0, tris.size()); fprintf(stderr, "%s: %zu triangles\n", argv[1], tris.size());
    vector<float> out((size_t)W * H * 4); atomic<int> row{0}; vector<thread> pool;
    for (unsigned t = 0; t < max(2u, thread::hardware_concurrency() - 2); t++) pool.emplace_back([&] {
        for (int y; (y = row++) < H;) for (int x = 0; x < W; x++) {
            Rng r{(uint64_t)(y * W + x + 1) * 0x9E3779B97F4A7C15ull}; for (int i = 0; i < 4; i++) r(); V sum{0, 0, 0}; double al = 0;
            for (int s = 0; s < N; s++) {
                V o{(x + r()) / K, CH - (y + r()) / K, 300}, d{0, 0, -1}; double px = o.x, py = CH - o.y, left = 1; bool done = false;
                for (int pass = 0; pass < 10 && !done; pass++) { Hit h; trace(o, d, h); if (!h.k || (o + d * h.t).z < 0) break; Surf q = surf(o, d, h);
                    if (q.m->glass) { double k = .045 + .95 * pow(1 - max(0.0, -dot(q.n, d)), 3.2); V c = shade(q.p + q.g * .02, d - q.n * (2 * dot(d, q.n)), r, 1, true) * k; double a = min(1.0, max(k * .7, top(c) * .8)); sum = sum + c * left; al += a * left; left *= 1 - a; o = q.p + d * .02; continue; }
                    V v = look(q, d, r, 0, true); double m = top(v); if (m > 9) v = v * (9 / m); sum = sum + v * left; al += left; done = true; }
                if (done) continue;
                bool hole = false; for (auto& g : holes) hole |= g.has(px, py); if (hole) continue;
                V p{px, CH - py, 0}; double full = 0, seen = 0; direct(p, {0, 0, 1}, r, &full, &seen); Hit q; bool amb = trace(p + V{0, 0, .02}, around({0, 0, 1}, r), q, true); double dark = darkA * (1 - seen / full) + darkB * (amb ? 1 : 0);
                sum = sum + darkC * (dark * left); al += dark * left; left *= 1 - dark;
                for (auto& g : powders) { double dx = (px - g.x) / g.r, dy = (py - g.y) / g.r, e = hypot(dx, dy); if (e > 1.5) continue; double w = cloudy(dx * 2.2 + g.seed, dy * 2.2 + 3), n = cloudy(dx * 2.6 + w * 1.6 + g.seed * 3, dy * 2.6 + w * 1.6), a = g.a * step(.02, .42, n * 1.25 + .28 - e * .95), k = .72 + .62 * cloudy(dx * 4.2 + g.seed + w, dy * 4.2 - w); double grain = lattice(px * 5, py * 5); if (e > .7 && grain > .86) a = max(a, .75 * (1 - step(.8, 1.45, e))); sum = sum + mix(g.c * k, {1, 1, 1}, .10 * step(.55, .8, n)) * (a * left); al += a * left; left *= 1 - a; }
                for (auto& g : halos) { double e = hypot((px - g.x) / g.rx, (py - g.y) / g.ry), a = g.disc ? g.a * (1 - step(.93, 1, e)) * (.75 + .25 * e) : e < 1 ? g.a * pow(1 - e * e, 2.2) : 0; sum = sum + g.c * (a * left); al += a * left; left *= 1 - a; }
            }
            float* o = &out[((size_t)y * W + x) * 4]; double k = al > 0 ? 1 / al : 0; { double a = tone(sum.x * k), b = tone(sum.y * k), c = tone(sum.z * k), g = .3 * a + .59 * b + .11 * c; auto v = [&](double x) { return (float)clamp01(g + (x - g) * 1.14); }; o[0] = v(a); o[1] = v(b); o[2] = v(c); } o[3] = min(1.0, al / N);
        }
    });
    for (auto& t : pool) t.join();
    FILE* f = fopen(argv[2], "wb"); fprintf(f, "P7\nWIDTH %d\nHEIGHT %d\nDEPTH 4\nMAXVAL 255\nTUPLTYPE RGB_ALPHA\nENDHDR\n", W, H);
    vector<uint8_t> b(out.size()); for (size_t i = 0; i < b.size(); i++) b[i] = (uint8_t)(min(1.f, max(0.f, out[i])) * 255 + .5f); fwrite(b.data(), 1, b.size(), f); fclose(f);
}
