// Draws the balloons-and-gold-ring picture for the birthday card, by following light through a small 3D scene.
// Our own picture: no stock photos. Units match the card (300 x 375).
//   clang++ -O3 -ffast-math -std=c++17 balloons.cpp -o balloons && ./balloons out.pam 4 200
//   ffmpeg -i out.pam out.png && cwebp -q 88 -alpha_q 95 out.png -o ../pictures/balloons-gold-ring.webp
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>
#include <atomic>
using namespace std;
struct V { double x, y, z; };
static V operator+(V a, V b) { return {a.x + b.x, a.y + b.y, a.z + b.z}; }
static V operator-(V a, V b) { return {a.x - b.x, a.y - b.y, a.z - b.z}; }
static V operator*(V a, double k) { return {a.x * k, a.y * k, a.z * k}; }
static V operator*(V a, V b) { return {a.x * b.x, a.y * b.y, a.z * b.z}; }
static double dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static V cross(V a, V b) { return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
static V norm(V a) { return a * (1 / sqrt(dot(a, a))); }
struct Rng { uint64_t s; double operator()() { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return (s >> 11) * (1.0 / 9007199254740992.0); } };
static double lin(int v) { double c = v / 255.0; return c <= .04045 ? c / 12.92 : pow((c + .055) / 1.055, 2.4); }
static V hex(int h) { return {lin(h >> 16 & 255), lin(h >> 8 & 255), lin(h & 255)}; }

struct Mat { V col; bool metal; double rough; };
struct Ball { V c; double r, ry, cs, sn; Mat m; };           // slightly tall, turned by an angle
struct Disc { V c, n; double r; Mat m; };                     // confetti
struct Ring { V c; double R, p; Mat m; };
static vector<Ball> balls; static vector<Disc> discs; static vector<Ring> rings;
static const double PAPER = -20;

struct Hit { double t = 1e18; V n; const Mat* m = nullptr; bool paper = false; };
static double torus(V p, const Ring& r) { double q = sqrt((p.x - r.c.x) * (p.x - r.c.x) + (p.y - r.c.y) * (p.y - r.c.y)) - r.R; double z = p.z - r.c.z; return sqrt(q * q + z * z) - r.p; }
static bool trace(V o, V d, Hit& h, bool any = false, double maxT = 1e18) {
    h.t = maxT;
    for (auto& b : balls) {
        V q = o - b.c; // into the balloon's own frame
        V qo{(q.x * b.cs + q.y * b.sn) / b.r, (-q.x * b.sn + q.y * b.cs) / b.ry, q.z / b.r}, qd{(d.x * b.cs + d.y * b.sn) / b.r, (-d.x * b.sn + d.y * b.cs) / b.ry, d.z / b.r};
        double A = dot(qd, qd), B = dot(qo, qd), C = dot(qo, qo) - 1, D = B * B - A * C;
        if (D <= 0) continue;
        double s = sqrt(D), t = (-B - s) / A; if (t < 1e-4) t = (-B + s) / A;
        if (t < 1e-4 || t >= h.t) continue;
        V p = qo + qd * t; V n{p.x / b.r, p.y / b.ry, p.z / b.r};
        h.t = t; h.m = &b.m; h.n = norm({n.x * b.cs - n.y * b.sn, n.x * b.sn + n.y * b.cs, n.z}); if (any) return true;
    }
    for (auto& c : discs) { double k = dot(d, c.n); if (fabs(k) < 1e-6) continue; double t = dot(c.c - o, c.n) / k; if (t < 1e-3 || t >= h.t) continue; V p = o + d * t - c.c; if (dot(p, p) > c.r * c.r) continue; h.t = t; h.m = &c.m; h.n = k < 0 ? c.n : c.n * -1; if (any) return true; }
    for (auto& r : rings) {
        // only the slab that can hold the ring
        double t0 = 1e-3, t1 = h.t;
        if (fabs(d.z) > 1e-9) { double a = (r.c.z - r.p - o.z) / d.z, b = (r.c.z + r.p - o.z) / d.z; if (a > b) swap(a, b); t0 = max(t0, a); t1 = min(t1, b); } else if (fabs(o.z - r.c.z) > r.p) continue;
        t1 = min(t1, t0 + 420); double t = t0;
        for (int i = 0; i < 160 && t < t1; i++) { double s = torus(o + d * t, r); if (s < 1e-3) break; t += s; }
        if (t < t1 && t > 2e-3) { V p = o + d * t; if (torus(p, r) < 2e-2) { double l = sqrt((p.x - r.c.x) * (p.x - r.c.x) + (p.y - r.c.y) * (p.y - r.c.y)); V q{r.c.x + (p.x - r.c.x) / l * r.R, r.c.y + (p.y - r.c.y) / l * r.R, r.c.z}; V n = norm(p - q); if (dot(n, d) < 0) { h.t = t; h.m = &r.m; h.n = n; if (any) return true; } } }
    }
    return h.m != nullptr;
}

// the studio: soft boxes in a warm room
struct Box { V dir, r, u; double hw, hh; V L; };
static vector<Box> lights;
static void addLight(V dir, double hw, double hh, V L) { V n = norm(dir), r = norm(cross({0, 1, 0}, n)); lights.push_back({n, r, cross(n, r), hw, hh, L}); }
static V sky(V d, bool boxes) {
    double k = .5 + .5 * d.y; V c = V{.34, .24, .23} * (1 - k) + V{.95, .84, .81} * k; c = c * .62;
    double side = exp(-pow((d.x - .86) / .13, 2)); c = c * (1 - .55 * side);                      // darker panel: gives metal its contrast
    c = c * (1 - .5 * exp(-pow((d.x + .1) / .07, 2)) * (d.z < .72 ? 1 : 0));
    if (boxes) for (auto& b : lights) { double z = dot(d, b.dir); if (z <= 0) continue; double u = dot(d, b.r) / z / b.hw, v = dot(d, b.u) / z / b.hh; double q = pow(pow(fabs(u), 8) + pow(fabs(v), 8), .125); if (q < 1) c = c + b.L * (1 - .35 * q * q); }
    return c;
}
static V onb(V n, double a, double b, double c) { V t = norm(fabs(n.x) > .6 ? cross({0, 1, 0}, n) : cross({1, 0, 0}, n)); V s = cross(n, t); return t * a + s * b + n * c; }
static V cosDir(V n, Rng& r) { double u = r(), f = 2 * M_PI * r(), q = sqrt(u); return onb(n, q * cos(f), q * sin(f), sqrt(1 - u)); }
static V direct(V p, V n, Rng& r, double* full = nullptr, double* seen = nullptr) {
    V sum{0, 0, 0};
    for (auto& b : lights) {
        double a = (2 * r() - 1) * b.hw, c = (2 * r() - 1) * b.hh, l2 = 1 + a * a + c * c; V d = (b.dir + b.r * a + b.u * c) * (1 / sqrt(l2));
        double k = dot(n, d); if (k <= 0) continue;
        double w = k * 4 * b.hw * b.hh / (l2 * sqrt(l2)) / M_PI * .85; Hit h; bool blocked = trace(p + n * .02, d, h, true);
        if (full) { *full += w * b.L.y; if (!blocked) *seen += w * b.L.y; }
        if (!blocked) sum = sum + b.L * w;
    }
    return sum;
}
// boxes: the ray may see the soft boxes themselves. Off after a matt bounce, where direct() already counted them (this also avoids grain).
static V shade(V o, V d, Rng& r, int depth, bool boxes) {
    Hit h; trace(o, d, h);
    if (d.z < -1e-6) { double t = (PAPER - o.z) / d.z; if (t > 1e-3 && t < h.t) return V{.93, .80, .78} * .72; } // the card itself, softly lit
    if (!h.m) return sky(d, boxes);
    if (depth > 4) return h.m->col * .4;
    V p = o + d * h.t, n = h.n; if (dot(n, d) > 0) n = n * -1;
    const Mat& m = *h.m; double c = -dot(n, d), f = pow(1 - c, 5);
    auto gloss = [&](double rough) { V g = cosDir(n, r); V q = norm(n * (1 / max(rough, 1e-4)) + g); V o2 = d - q * (2 * dot(d, q)); return dot(o2, n) > 0 ? o2 : d - n * (2 * dot(d, n)); };
    if (m.metal) { V F = m.col + (V{1, 1, 1} - m.col) * f; return F * shade(p + n * .01, gloss(m.rough), r, depth + 1, boxes); }
    double F = .045 + .955 * f;
    if (r() < .5) return shade(p + n * .01, gloss(m.rough), r, depth + 1, boxes) * (F * 2);
    // latex lets a little light through, so the shaded side glows in its own colour
    V body = direct(p, n, r) + shade(p + n * .01, cosDir(n, r), r, depth + 1, false) + m.col * .10;
    return m.col * body * ((1 - F) * 2);
}
static double tone(double x) { x = max(0.0, x) * .74; x = (x * (2.51 * x * .62 + .30)) / (x * (2.43 * x * .62 + .55) + .14); x = min(1.0, x); return x <= .0031308 ? 12.92 * x : 1.055 * pow(x, 1 / 2.4) - .055; }

int main(int argc, char** argv) {
    int K = atoi(argv[2]), N = atoi(argv[3]); const int W = 300 * K, H = 375 * K;
    Mat rose{hex(0xdf4a66), false, .035}, blush{hex(0xf3a3a9), false, .04}, wine{hex(0x7a1239), false, .03}, pearl{hex(0xf4e4da), false, .035}, gold{hex(0xf2bd58), true, .11}, shine{hex(0xf6cd78), true, .04};
    auto ball = [&](double x, double y, double d, double z, Mat m, double tilt) { double a = -tilt * M_PI / 180; balls.push_back({{x, 375 - y, z}, d / 2, d / 2 * 1.08, cos(a), sin(a), m});
        double k = d * .565; balls.push_back({{x + sin(a) * k, 375 - y - cos(a) * k, z}, d * .042, d * .034, cos(a), sin(a), m}); };
#include "balloons.inc"
    rings.push_back({{150, 375 - 122, 0}, 88.5, 4.6, gold}); rings.push_back({{150, 375 - 122, 2.2}, 82.6, 1.2, shine});
    Rng c{88172645463325252ull};
    for (int i = 0; i < 95; i++) { double x = 5 + c() * 290, y = 5 + c() * 216, dx = x - 150, dy = y - 122; V n = norm({c() * 1.6 - .8, c() * 1.6 - .8, .45 + c()}); double s = 1 + c() * 1.5; double k = c(); if (dx * dx + dy * dy < 99 * 99) continue; discs.push_back({{x, 375 - y, -13}, n, s, k < .72 ? gold : k < .88 ? rose : pearl}); }
    addLight({-.62, .70, .62}, .52, .42, V{1, .97, .94} * 6.2); addLight({.86, .30, .62}, .16, .62, V{1, .95, .92} * 3.4); addLight({.05, .9, -.1}, .9, .25, V{1, .93, .9} * 1.6);
    vector<float> out(W * H * 4); atomic<int> row{0}; vector<thread> pool;
    for (unsigned t = 0; t < max(2u, thread::hardware_concurrency() - 2); t++) pool.emplace_back([&] {
        for (int y; (y = row++) < H;) for (int x = 0; x < W; x++) {
            Rng r{(uint64_t)(y * W + x + 1) * 0x9E3779B97F4A7C15ull}; for (int i = 0; i < 4; i++) r();
            double cr = 0, cg = 0, cb = 0, al = 0;
            // look first: an empty spot far from everything needs few samples
            for (int s = 0; s < N; s++) {
                V o{(x + r()) / K, 375 - (y + r()) / K, 300}, d{0, 0, -1}; Hit h; trace(o, d, h);
                if (h.m) { V v = shade(o, d, r, 0, true); double m = max(v.x, max(v.y, v.z)); if (m > 12) v = v * (12 / m); cr += v.x; cg += v.y; cb += v.z; al += 1; }
                else { V p{o.x, o.y, PAPER}; double full = 0, seen = 0; direct(p, {0, 0, 1}, r, &full, &seen); Hit q; bool amb = trace(p, cosDir({0, 0, 1}, r), q, true); double dark = .30 * (1 - seen / full) + .17 * (amb ? 1 : 0); al += dark; cr += .10 * dark; cg += .012 * dark; cb += .03 * dark; }
            }
            float* o = &out[(y * W + x) * 4]; double k = al > 0 ? 1 / al : 0; o[0] = tone(cr * k); o[1] = tone(cg * k); o[2] = tone(cb * k); o[3] = al / N;
        }
    });
    for (auto& t : pool) t.join();
    FILE* f = fopen(argv[1], "wb"); fprintf(f, "P7\nWIDTH %d\nHEIGHT %d\nDEPTH 4\nMAXVAL 255\nTUPLTYPE RGB_ALPHA\nENDHDR\n", W, H);
    vector<uint8_t> b(out.size()); for (size_t i = 0; i < b.size(); i++) b[i] = (uint8_t)(min(1.f, max(0.f, out[i])) * 255 + .5f); fwrite(b.data(), 1, b.size(), f); fclose(f);
}
