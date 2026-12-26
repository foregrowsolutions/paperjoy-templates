// The made-up people on the resume templates: head and shoulders, built from soft shapes. Nobody real.
// Sizes: a head is about 36 wide and 40 high around (0, 0, 0), looking along z.
enum { SKIN = 10, HAIR, CLOTH };
static function<V(V)> plain(V c) { return [=](V) { return c; }; }
struct Look { V skin, hair, lip; bool woman = false, open = true; double brow = 1; };
static double around0(V p) { return atan2(fabs(p.x), p.z); } // 0 = front, pi = back
static double strands(V p, double k) { double a = atan2(p.x, p.z); return .30 * sin(a * k + p.y * .10 + 1.5 * noise1(p.y * .15 + a * 3)) + .16 * sin(a * k * 2.3 + p.y * .2); }
static double headShape(V p) {
    V m{fabs(p.x), p.y, p.z}; double d = egg(p, {0, 4, -1}, {17.0, 18.4, 17.6}); d = smin(d, egg(p, {0, -8.5, 3}, {12.6, 13.2, 12.4}), 9); d = smin(d, egg(m, {8.2, -5.2, 9.6}, {5.4, 5.0, 4.8}), 4);
    d = smin(d, egg(m, {17.6, -1.6, -1.5}, {2.4, 4.8, 3.2}), 1.4); d = smin(d, cap(p, {0, 1.5, 15.6}, {0, -4.4, 18.4}, 1.2, 2.15), 2.6); d = smin(d, len(m - V{1.9, -4.9, 16.9}) - 1.25, 1.4); return d; }
static double skinShape(V p) { return smin(headShape(p), cap(p, {0, -14, -3}, {0, -40, -5}, 8.2, 9.6), 4); }
static double bodyShape(V p) { V m{fabs(p.x), p.y, p.z}; double d = cap(m, {6, -45.5, -5}, {26.5, -52, -6}, 8.0, 9.4); d = smin(d, cap(m, {28, -56, -6}, {32, -95, -4}, 9.0, 9.4), 6); d = smin(d, egg(p, {0, -76, -3}, {27.5, 36, 14.0}), 8); return smin(d, cap(p, {0, -38, -5}, {0, -50, -5}, 10, 13), 6); }
static V onHead(double x, double y, double up = 0) { V q = front(headShape, x, y); return q + V{0, 0, up}; }
static V onBody(double x, double y, double up = 0) { V q = front(bodyShape, x, y); return q + V{0, 0, up}; }

static void face(const Look& k) {
    clay(skinShape, {-24, -44, -22}, {24, 26, 24}, .42, [=](V p) { V c = k.skin; double x = fabs(p.x); double b = exp(-pow(hypot(x - 9.2, p.y + 6.2) / 4.6, 2)) * (p.z > 0); c = mix(c, c * V{1.12, .62, .55}, b * (k.woman ? .55 : .34)); if (p.z > 14 && p.y < -2) c = mix(c, c * V{1.06, .80, .74}, .5 * exp(-pow(hypot(x, p.y + 4.6) / 3.4, 2))); if (x > 16) c = c * V{1.02, .86, .80}; return c; }, SKIN);
    V white{.90, .88, .86}, iris = hex(0x4a2614), dark = hex(0x120b0a);
    for (int g : {-1, 1}) {
        double ex = g * 6.5, ey = .6; V q = onHead(ex, ey); V o = q + V{0, 0, -.55}; Inside e(o, 1, -4, g * 13.0);
        ball({0, 0, 0}, {2.95, 2.55, 1.5}, white, PLASTIC, 30);
        ball({-g * .15, -.05, .62}, {2.2, 2.25, 1.05}, iris, PLASTIC, 26); ball({-g * .15, -.05, 1.0}, {1.35, 1.40, .84}, dark, PLASTIC, 22); ball({.62 - g * .15, .85, 1.62}, {.52, .52, .28}, V{1.6, 1.6, 1.6}, FLAME, 12); ball({-.62 - g * .15, -.8, 1.55}, {.26, .26, .16}, V{1.0, 1.0, 1.0}, FLAME, 10);
        vector<V> up, lid; for (int i = 0; i <= 12; i++) { double t = -1 + i / 6.0, a = t * 1.35; up.push_back({sin(a) * 3.2, cos(a) * 2.35 + .05, 1.42 - .95 * t * t}); lid.push_back({sin(a) * 3.35, cos(a) * 2.75 + .32, 1.12 - .95 * t * t}); }
        rope(lid, [](double t) { return .30 + .62 * sin(M_PI * t); }, flat(k.skin * V{.96, .84, .80}), SKIN, 30, 12);
        rope(up, [=](double t) { double s = g > 0 ? t : 1 - t; return (k.woman ? .30 : .20) * (.6 + .9 * s); }, flat(dark), MATT, 30, 8);
        if (k.woman) for (int i = 0; i < 3; i++) { double a = g * (.95 + i * .17); V p{sin(a) * 3.25, cos(a) * 2.45, .85 - i * .14}; rope({p, p + V{g * .75, .38 + .18 * (2 - i), .25}, p + V{g * 1.25, .95 + .2 * (2 - i), .25}}, [](double t) { return .19 * (1 - .8 * t); }, flat(dark), MATT, 8, 6); }
    }
    for (int g : {-1, 1}) { vector<V> b; for (int i = 0; i <= 8; i++) { double t = i / 8.0, x = 2.9 + 7.8 * t; b.push_back(onHead(g * x, 6.6 + 1.55 * sin(M_PI * min(1.0, t * .92 + .10)) - .75 * t, .12)); } rope(b, [=](double t) { return (k.woman ? .50 : .82) * k.brow * (.62 + .75 * sin(M_PI * min(1.0, t * .75 + .25))) * (1 - .55 * t * t); }, flat(k.hair * .9), HAIR, 40, 12); }
    if (k.open) { auto mouth = [=](double u, double v) { double x = (2 * u - 1), w = 5.0, t = -11.0 + 1.5 * x * x, l = -13.7 + 4.2 * x * x; return onHead(x * w, t * (1 - v) + l * v, .16); }; sheet(30, 10, mouth, [=](double, double v) { return v < .86 ? V{.88, .86, .83} : hex(0x7a2a2a); }, PLASTIC);
        vector<V> a, b; for (int i = 0; i <= 14; i++) { double u = i / 14.0; a.push_back(mouth(u, 0) + V{0, .08, .10}); b.push_back(mouth(u, 1) + V{0, -.12, .14}); } rope(a, [=](double t) { return (k.woman ? .52 : .36) * (.35 + .75 * sin(M_PI * t)); }, flat(k.lip), SATIN, 40, 10); rope(b, [=](double t) { return (k.woman ? .68 : .50) * (.30 + .8 * sin(M_PI * t)); }, flat(k.lip * 1.06), SATIN, 40, 10); }
    else { vector<V> a, b; for (int i = 0; i <= 12; i++) { double x = -1 + i / 6.0; a.push_back(onHead(x * 4.5, -12.3 + 1.7 * x * x, .10)); } for (int i = 0; i <= 8; i++) { double x = -1 + i / 4.0; b.push_back(onHead(x * 2.7, -13.3 + .7 * x * x, .02)); } rope(a, [](double t) { return .22 + .24 * sin(M_PI * t); }, flat(k.lip * .62), SATIN, 40, 8); rope(b, [](double t) { return .25 + .55 * sin(M_PI * t); }, flat(k.lip), SATIN, 30, 10); }
}
/** The lowest point of a short haircut, going round the head. */
static double hairline(double a, double front) { return front - (front - 4.0) * step(.72, 1.02, a) - 8.5 * step(1.02, 1.20, a) + 6.5 * step(1.36, 1.52, a) - 15 * step(1.75, 2.1, a); }
static void shortHair(V col, double quiff, int side, double fr = 11.5) {
    Sdf f = [=](V p) { double a = around0(p), d = egg(p, {0, 5.4, -1.6}, {18.6, 19.2, 19.0}); double low = d + .9 * step(9, 0, p.y); if (quiff > 0) { d = smin(low, egg(p, {side * 2.0, 20.5, 6.5}, {14.2, 5.2 * quiff, 10.5}), 5); d = smin(d, egg(p, {side * 5.0, 19.0, 10.5}, {10.0, 4.2 * quiff, 6.4}), 5); } else d = low;
        double w = .42 * sin((p.x * side + p.z * .55) * 1.25 + p.y * .5 + noise1(p.z * .3) * 2) + .2 * sin((p.x * side + p.z * .5) * 2.7 + p.y); d += w * step(6, 15, p.y) + .3 * strands(p, 30) * step(12, 4, p.y); double L = hairline(a, fr + .8 * sin(p.x * .5)); double q = L - p.y; double k = max(d, -(-q)); return max(k, q) + 0 * k; };
    clay(f, {-24, -16, -25}, {24, 32, 24}, .36, plain(col), HAIR); }
static void longHair(V col, double part, double L, double wave) {
    Sdf f = [=](V p) { double d = egg(p, {0, 5.8, -2.4}, {19.4, 20.0, 19.6}); double x = p.x - part, line = 15.2 - .035 * x * x - .30 * fabs(x) + 1.2 * exp(-x * x / 3); d = max(d, (line - p.y) * step(-4, 6, p.z) + (-60 - p.y) * step(6, -4, p.z)); d += .55 * exp(-x * x / .5) * (p.y > 12);
        d = smin(d, egg(p, {0, -12, -11}, {21, 30, 9.5}), 6); double sw = wave * sin(p.y * .30 + (p.x > 0 ? .6 : 0)); V m{fabs(p.x - sw * (p.x > 0 ? 1 : -1) * step(4, -14, p.y)), p.y, p.z}; d = smin(d, cap(m, {15.4, 11, 5}, {18.2, -8, 2.5}, 4.2, 4.7), 3.2); d = smin(d, cap(m, {18.2, -8, 2.5}, {19.0, L * .6, 3.5}, 4.7, 5.8), 3); d = smin(d, cap(m, {19.0, L * .6, 3.5}, {17.0, L, 6.5}, 5.8, 3.6), 3);
        double t = step(16, 4, p.y), a = atan2(m.x - 17.5, p.z - 2.0), b = atan2(x, p.y - 2); return d + (1 - t) * (.26 * sin(b * 34 + p.z * .15) + .12 * sin(b * 73)) + t * (.34 * sin(a * 9 + p.y * .07) + .16 * sin(a * 21 + p.y * .1)); };
    clay(f, {-31, L - 8, -26}, {31, 30, 24}, .42, plain(col), HAIR); }
static void bunHair(V col, double bunY) {
    Sdf f = [=](V p) { double d = egg(p, {0, 5.2, -1.8}, {18.2, 18.9, 18.9}), x = p.x, a = around0(p), line = 13.2 - .012 * x * x - .12 * fabs(x) - 4 * step(.95, 1.12, a) + 1.0 * exp(-x * x / 2) - 3.0 * step(1.12, 1.35, a) - 9 * step(1.7, 2.1, a); d += .45 * exp(-x * x / .35) * (p.z > 0) + .26 * sin(atan2(p.x, p.y - 2) * 34 + p.z * .2) + .12 * sin(atan2(p.x, p.y - 2) * 71); return max(d, line - p.y); };
    clay(f, {-23, -14, -24}, {23, 28, 22}, .36, plain(col), HAIR);
    Sdf b = [=](V p) { V q = p - V{0, bunY, -6}; double l = hypot(q.x, q.y); return egg(q, {0, 0, 0}, {10.4, 8.6, 9.0}) + .5 * sin(atan2(q.y, q.x) * 3 + l * 1.7) + .16 * sin(atan2(q.y, q.x) * 9 + l * 4.4); }; clay(b, {-13, bunY - 11, -18}, {13, bunY + 11, 6}, .36, plain(col), HAIR); }
static void beard(V col, bool full) {
    Sdf f = [=](V p) { double a = around0(p), top = full ? -9.0 + 9.5 * step(.52, 1.12, a) : -14.5; double d = headShape(p) - .95; double x = fabs(p.x); double mouth = hypot(x / 5.9, (p.y + 12.2) / 2.7); d = max(d, (1 - mouth) * 2.6); double must = max(max(headShape(p) - 1.1, fabs(p.y + 8.6 + .035 * x * x) - 1.25), x - 6.4); double b = max(max(d, p.y - top), -p.y - 40); b = max(b, -(p.z + 1)); return min(b, must) + .15 * sin(p.x * 3.4 + .5 * sin(p.y * .5)) + .07 * sin(p.x * 7.3 + p.y * .4); };
    clay(f, {-19, -24, -2}, {19, 3, 22}, .30, plain(col), HAIR); }
static void moustache(V col) { for (int g : {-1, 1}) { vector<V> b; for (int i = 0; i <= 8; i++) { double t = i / 8.0; b.push_back(onHead(g * (.2 + 5.6 * t), -8.2 - 1.3 * t * t, .25)); } rope(b, [](double t) { return 1.05 * (1 - .72 * t * t) + .08 * sin(t * 40); }, flat(col), HAIR, 50, 14); } }

/** A neat edge along a V neck: half width w at the height y0, meeting at y1. */
static void vEdge(V col, double w, double y0, double y1, double r = .62) { for (int g : {-1, 1}) { vector<V> c; for (int i = 0; i <= 14; i++) { double t = i / 14.0, y = y0 + (y1 - y0) * t; V q = onBody(g * (w * pow(1 - t, .8) + .25), y, .12); q.z = max(q.z, -5.0); c.push_back(q); } rope(c, r, col, CLOTH, 40, 12); } }
/** A shirt collar standing round the neck, open at the front. */
static void collar(V col, double gap = .30, double drop = 6.5) { for (int g : {-1, 1}) sheet(60, 16, [=](double u, double v) { double a = g * (gap + (M_PI - gap) * u), f = exp(-pow((fabs(a) - gap) / .42, 2)), r = 10.6 + 2.6 * v + 1.6 * f * v; double y = -29.5 - 1.6 * f - v * (6.0 + drop * f); return V{sin(a) * r, y, -4.4 + cos(a) * r * (1.0 + .16 * f * v) + 1.6 * f}; }, flat(col), CLOTH); }
struct Outfit { V main, shirt; double top = 7.5, low = -78; };
/** Jacket or coat: the shirt shows in the V. */
static void jacket(V main, V shirt, V skin, double deep, double wide = 9.0, double low = -76, double lapel = 7.0) {
    auto edge = [=](double y) { return max(0.0, wide * (y - low) / (-37 - low)); };
    clay([=](V p) { double e = edge(p.y) + .4, in = p.z > 0 ? fabs(p.x) - e : 9; return bodyShape(p) - .7 * step(-.5, .5, in); }, {-50, -86, -20}, {50, -33, 16}, .5, [=](V p) { if (p.z > -4 && p.y > -37 - deep && fabs(p.x) < 5.6 * pow((p.y + 37 + deep) / deep, .8)) return skin; return p.z > 0 && fabs(p.x) < edge(p.y) ? shirt : main; }, CLOTH);
    for (int g : {-1, 1}) sheet(70, 14, [=](double u, double v) { double y = -41 + (low + 41) * u, notch = u > .30 && u < .35 ? .55 : 1, w = lapel * (u < .33 ? .30 + 2.2 * u : 1.18 * (1 - pow((u - .33) / .67, 1.5))) * notch; double x = edge(y) - .9 + w * v; V q = onBody(g * x, y, 1.05 + .55 * sin(M_PI * v)); q.z = max(q.z, -4.0); return q; }, flat(main * 1.10), CLOTH);
    vEdge(shirt, 5.6, -37, -37 - deep);
    for (int g : {-1, 1}) { vector<V> c; for (int i = 0; i <= 14; i++) { double y = -35.5 - 16.0 * i / 14; V q = onBody(g * (edge(y) + .5), y, .55); q.z = max(q.z, -5.5); c.push_back(q); } rope(c, [](double t) { return 1.25 - .75 * t; }, flat(main * 1.10), CLOTH, 50, 14); }
}
static void shirtFront(V col, V button, V skin) { clay(bodyShape, {-50, -86, -20}, {50, -33, 16}, .4, [=](V p) { return p.z > -4 && p.y > -44 && fabs(p.x) < 5.2 * pow((p.y + 44) / 7, .8) ? skin : col; }, CLOTH); sheet(30, 8, [](double u, double v) { return onBody((v - .5) * 4.2, -44.5 - 30 * u, .35 * sin(M_PI * v) + .25); }, flat(col * .96), CLOTH); for (int i = 0; i < 4; i++) { V p = onBody(0, -48.5 - i * 7.0, .8); ball(p, {.85, .85, .35}, button, PLASTIC, 12); } vEdge(col, 5.2, -37, -44, .5); }
static void earrings(V col, int m, double r = 1.0) { for (int g : {-1, 1}) { ball({g * 18.6, -7.2, .6}, r, col, m, 16); } }
/** Neck opening of a kurta or top: skin inside an oval, with a border. */
static void roundTop(V col, V border, V skin, double w, double d, int bm = CLOTH) {
    auto in = [=](V p) { return hypot(p.x / w, (p.y + 37) / d); }; clay([=](V p) { return bodyShape(p) + (p.z > -4 && in(p) < 1 ? .5 : 0); }, {-50, -86, -20}, {50, -33, 16}, .5, [=](V p) { return p.z > -4 && in(p) < 1 ? skin : col; }, CLOTH);
    vector<V> c; for (int i = 0; i <= 24; i++) { double a = -1.45 + 2.9 * i / 24; c.push_back(onBody(sin(a) * w, -37 - cos(a) * d, .15)); } rope(c, .85, border, bm, 80, 12); }

static bool person(const string& s) {
    if (s.rfind("rs-", 0)) return false;
    CH = 300; mats.push_back({.46, .32, .11}); mats.push_back({.30, .55, .04}); mats.push_back({.62, .10, .07});
    paper = {.62, .58, .58}; darkA = .22; darkB = .10; darkC = {.05, .03, .06}; expo = .86;
    addLight({-.55, .55, .80}, .50, .46, V{1, .96, .92} * 5.2); addLight({.90, .25, .45}, .20, .70, V{.92, .95, 1} * 3.6); addLight({.05, .95, -.15}, .9, .3, V{1, .95, .92} * 2.0); addLight({.35, -.1, 1}, .5, .5, V{1, .96, .94} * .7);
    auto stand = [](double yaw, double roll = 0, double sc = 2.95, double y = 142) { place(150, y, 78, sc, 3, yaw, roll); };
    Look k; auto wear = [](auto g) { Inside o({0, 7.5, 0}); g(); };
    if (s == "rs-right-hand") { stand(-9, 1); k = {hex(0xc98a60), hex(0x1d1412), hex(0xa85a48)}; face(k); shortHair(k.hair, 1.0, 1); wear([&] { jacket(hex(0x2f2670), hex(0xf4f2fb), k.skin, 6); collar(hex(0xf7f5ff)); }); }
    else if (s == "rs-masthead") { stand(9, -1); k = {hex(0xdca17a), hex(0x2a1610), hex(0xc23a55), true}; face(k); longHair(k.hair, -4, -38, .8); wear([&] { jacket(hex(0x2c2c40), hex(0xfff6f2), k.skin, 13, 10); collar(hex(0xfffaf6), .52, 5.5); }); earrings(GOLDC, GOLD); }
    else if (s == "rs-chalkboard") { stand(-8, 1); k = {hex(0xb67a50), hex(0x16100f), hex(0xa83a42), true}; face(k); bunHair(k.hair, 25); wear([&] { roundTop(hex(0xc98316), hex(0x9c2436), k.skin, 11.5, 9); }); earrings(GOLDC, GOLD, 1.3); ball(onHead(0, 8.4, 0), {.85, .85, .4}, hex(0xb01030), PLASTIC, 14);
        for (int g : {-1, 1}) { vector<V> r; for (int i = 0; i <= 28; i++) { double a = i * 2 * M_PI / 28; r.push_back({g * 6.7 + cos(a) * 4.9, .4 + sin(a) * 4.5, 18.9 - .10 * fabs(cos(a) * 4.9 + g * 6.7)}); } rope(r, .42, hex(0x5a2418), PLASTIC, 90, 12); rope({{g * 11.6, 1.2, 17.6}, {g * 17.0, 1.2, 10}, {g * 18.8, .8, 1}}, .40, hex(0x5a2418), PLASTIC, 24, 10); } rope({{-1.9, 1.2, 18.7}, {0, 2.0, 19.4}, {1.9, 1.2, 18.7}}, .40, hex(0x5a2418), PLASTIC, 14, 10); }
    else if (s == "rs-site-ready") { stand(9, -1); k = {hex(0xa2673f), hex(0x140e0d), hex(0x8a463a)}; k.brow = 1.15; face(k); shortHair(k.hair, 0, 1, 12.5); moustache(k.hair); wear([&] { shirtFront(hex(0xc24a10), hex(0xfff0e0), k.skin); collar(hex(0xca5214), .26, 5); });
        Inside h({0, 9.5, -1}, 1, -7); V y = hex(0xffc21a); lathe({{20.6, 0}, {20.9, 3}, {20.2, 9}, {16.8, 15}, {10, 18.6}, {.01, 19.6}}, flat(y), PLASTIC, 60, 90); sheet(16, 90, [](double u, double v) { double a = v * 2 * M_PI, r = 20.4 + u * (1.6 + 7.5 * pow(max(0.0, cos(a)), 1.6)); return V{-sin(a) * r, .5 - u * 1.2 - u * 1.5 * pow(max(0.0, cos(a)), 2), cos(a) * r * 1.0}; }, flat(y), PLASTIC, true); rope({{0, 6, 21.0}, {0, 14, 17.8}, {0, 20.0, 7}, {0, 20.6, -4}, {0, 15, -17}}, 1.9, y, PLASTIC, 50, 16); for (int g : {-1, 1}) rope({{g * 8.0, 6, 19.2}, {g * 7.4, 14, 15.6}, {g * 6.4, 18.8, 6}, {g * 6.4, 19.0, -4}}, 1.0, y, PLASTIC, 40, 12); }
    else if (s == "rs-bento") { stand(-9, 2); k = {hex(0xc4875c), hex(0x1c100d), hex(0xb8394c), true}; face(k); longHair(k.hair, 4, -34, 1.6); wear([&] { roundTop(hex(0xe8921c), hex(0xf0a63a), k.skin, 11, 7.5); }); earrings(WHITE, PLASTIC, 1.1); }
    else if (s == "rs-half-moon") { stand(-7, 1); k = {hex(0x8a5434), hex(0x120c0b), hex(0x9c3a40), true}; face(k); bunHair(k.hair, 25); earrings(GOLDC, GOLD, .9); Inside up({0, 7.5, 0}); jacket(hex(0xf7fafc), hex(0x12788f), k.skin, 9, 11, -80, 7); collar(hex(0xf9fbfd), .62, 5.0);
        vector<V> c; for (int g : {-1, 1}) { c = {{g * 6.0, -30, -13}, {g * 12.5, -33, -6}, onBody(g * 12.6, -42, 2.2), onBody(g * 10.5, -52, 2.4), onBody(g * 6.0, -62, 2.4), onBody(0, -70, 2.4)}; rope(c, 1.05, hex(0x2a3a4a), PLASTIC, 70, 14); } }
    else if (s == "rs-night-mode") { stand(9, -1); k = {hex(0xd0946a), hex(0x23130e), hex(0xb06050)}; face(k); shortHair(k.hair, 1.15, -1); beard(k.hair, true); { Inside up({0, 7.5, 0}); clay(bodyShape, {-50, -86, -20}, {50, -33, 16}, .5, plain(hex(0x343a52)), CLOTH);
        vector<V> h; for (int i = 0; i <= 20; i++) { double a = .16 + (2 * M_PI - .32) * i / 20; h.push_back({sin(a) * 14.0, -37.5 - 5.5 * max(0.0, cos(a)), -5 + cos(a) * 14.5}); } rope(h, [](double t) { return 4.4 - 1.6 * pow(fabs(2 * t - 1), 6); }, flat(hex(0x3d4460)), CLOTH, 90, 20); for (V e : {h.front(), h.back()}) ball(e, 2.75, hex(0x3d4460), CLOTH, 20); for (int g : {-1, 1}) { V a = onBody(g * 4.0, -46, 1.2), b = onBody(g * 4.8, -57, 1.0); rope({a, mix(a, b, .5) + V{g * .4, 0, .4}, b}, .55, hex(0x7ee0b5), CLOTH, 20, 10); } }
        vector<V> b; for (int i = 0; i <= 20; i++) { double a = -1.62 + 3.24 * i / 20; b.push_back({sin(a) * 21.8, 1 + cos(a) * 25.6, -1.5}); } rope(b, 1.5, hex(0x23262e), PLASTIC, 90, 16); for (int g : {-1, 1}) { Inside c({g * 19.0, -1.5, -.5}, 1, 0, g * 90.0); Inside d({0, 0, 0}, 1, 90); lathe({{.01, 5.6}, {5.0, 5.4}, {7.0, 4.2}, {7.4, 2.4}, {7.0, .2}, {5, -.6}, {.01, -.8}}, [](double t, double) { return t < .34 ? hex(0x7ee0b5) : hex(0x23262e); }, PLASTIC, 50, 60); } }
    return true;
}
