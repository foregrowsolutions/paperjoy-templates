// The things on the birthday cards. Each is built around its own origin, standing on y = 0 unless noted; place() puts it on the card.
static const V GOLDC = hex(0xf2bd58), GOLDP = hex(0xf6d08a), WHITE = hex(0xfbf6f0);
static V pick(const vector<V>& c) { return c[min(c.size() - 1, (size_t)(R() * c.size()))]; }

/** A rubber balloon, radius r, centre at (x, y), with a string to (sx, sy) when given. lean in degrees. */
static void balloon(double x, double y, double z, double r, V col, double lean = 0, int m = LATEX, double sx = -1, double sy = 0) {
    place(x, y, z, r, 0, 0, lean); Pts p; for (int i = 0; i <= 24; i++) { double a = M_PI * i / 24, c = cos(a), s = sin(a); p.push_back({s * (c < 0 ? 1 - .10 * c * c : 1), c < 0 ? c * 1.24 : c}); } lathe(p, flat(col), m, 72, 96);
    lathe({{.015, -1.20}, {.05, -1.25}, {.045, -1.28}, {.10, -1.36}, {.085, -1.375}, {.01, -1.33}}, flat(col * .85), m, 18, 24); V k = F({0, -1.3, 0}); world();
    if (sx >= 0) { V e = at(sx, sy, z * .6 + 2); double w = R.in(-5, 5); rope({k, mix(k, e, .3) + V{w, 0, 0}, mix(k, e, .65) + V{-w * .7, 0, 0}, e}, .28, WHITE * .95, SATIN, 40, 6); }
}
/** A foil balloon with the outline R(angle): star or heart. */
static void puff(function<double(double)> out, double deep, V col, int m, double crease = .007) {
    for (int sg : {-1, 1}) sheet(46, 220, [=](double u, double v) { double a = v * 2 * M_PI, r = out(a), k = pow(u, .85), w = 1 + crease * cos(a * 46) * pow(u, 9); return V{sin(a) * r * k * w, cos(a) * r * k * w, sg * deep * pow(max(0.0, 1 - pow(k, 2.3)), .62) * (.45 + .55 * r)}; }, flat(col), m, true);
}
static double starR(double a) { double q = fabs(remainder(a, 2 * M_PI / 5)) / (M_PI / 5); double s = .50 / (.50 * cos(q * M_PI / 5) + (1 - .50 * cos(M_PI / 5)) / sin(M_PI / 5) * sin(q * M_PI / 5)); return s * (1 - .10 * exp(-pow(q / .10, 2))) + .02; }
static double heartR(double a) { double b = remainder(a, 2 * M_PI), s = fabs(b); // from the dip at the top round to the point
    static const double k[] = {.56, .70, .86, .95, .965, .93, .87, .82, .79, .79, .84, .93, 1.05}; double f = s / M_PI * 12; int i = min(11, (int)f); f -= i; auto K = [&](int q) { return k[q < 0 ? -q : q > 12 ? 24 - q : q]; }; double p0 = i == 0 ? .50 : K(i - 1), p1 = K(i), p2 = K(i + 1), p3 = K(i + 2); return p1 + .5 * f * (p2 - p0 + f * (2 * p0 - 5 * p1 + 4 * p2 - p3 + f * (3 * (p1 - p2) + p3 - p0))); }
static void star(double x, double y, double z, double r, V col, double lean = 0, int m = FOIL, double yaw = 0) { place(x, y, z, r, 0, yaw, lean); puff(starR, .42, col, m); world(); }
static void heart(double x, double y, double z, double r, V col, double lean = 0, int m = FOIL, double yaw = 0) { place(x, y, z, r, 0, yaw, lean); puff(heartR, .46, col, m); world(); }

/** One loop of ribbon from the origin, pointing up. */
static void loop(double L, double w, double fat, V col, int m) { sheet(48, 6, [=](double u, double v) { double a = u * 2 * M_PI; double y = L * .5 * (1 - cos(a)), x = fat * L * sin(a) * pow(sin(a * .5), .7); return V{x, y, (v - .5) * w * (.45 + .55 * sin(a * .5))}; }, flat(col), m); }
static void bow(double s, V col, int m = SATIN) {
    for (auto q : vector<array<double, 3>>{{62, 1, 0}, {-62, 1, 0}, {28, .86, 24}, {-28, .86, -24}, {88, .72, 50}, {-88, .72, -50}, {0, .7, 80}}) { Inside in({0, 0, 0}, s * q[1], 0, q[2], q[0]); loop(1, .42, .34, col, m); }
    ball({0, .12 * s, 0}, V{.17, .14, .2} * s, col * .9, m, 14);
}
static void gift(double w, double h, V col, V rib, bool dots = false, int ribM = SATIN) {
    double lid = h * .24, r = w * .025, b = w * .085; V white = mix(col, WHITE, .72);
    auto paper = [=](double u, double v) { if (!dots) return col; double a = (u + 1) * 2.5, c = (v + 1) * 2.5; double q = hypot(a - floor(a) - .5, c - floor(c) - .5); return mix(white, col, step(.2, .24, q)); }; (void)paper;
    block({0, (h - lid) / 2, 0}, {w * .47, (h - lid) / 2, w * .47}, r, flat(col), CLAY); block({0, h - lid / 2, 0}, {w * .5, lid / 2, w * .5}, r, flat(col * 1.06), CLAY);
    for (int q = 0; q < 2; q++) { Inside in({0, 0, 0}, 1, 0, q * 90); block({0, (h - lid) / 2, 0}, {b, (h - lid) / 2 + .02, w * .478}, .15, flat(rib), ribM); block({0, h - lid / 2, 0}, {b, lid / 2 + w * .008, w * .508}, .15, flat(rib), ribM); }
    if (dots) for (int sd = 0; sd < 2; sd++) for (int i = 0; i < 4; i++) for (int j = 0; j < 3; j++) { Inside in({0, 0, 0}, 1, 0, sd ? 90 : 0); double x = (i < 2 ? -1 : 1) * w * (i % 2 ? .20 : .37), y = (h - lid) * (.2 + .3 * j + (i % 2 ? .12 : 0)); if (y > (h - lid) * .92) continue; ball({x, y, w * .47}, {w * .035, w * .035, .12}, white, CLAY, 10); if (sd) ball({x, y, -w * .47}, {w * .035, w * .035, .12}, white, CLAY, 10); }
    Inside in({0, h + w * .02, 0}, 1, 0, 20); bow(w * .42, rib, ribM);
}
static void sprinkles(int n, function<V(void)> where, vector<V> cols, double L = 1.3) { for (int i = 0; i < n; i++) { V p = where(), d = norm({R.in(-1, 1), R.in(-.3, .3), R.in(-1, 1)}) * L; rope({p - d, p, p + d}, L * .32, pick(cols), CLAY, 4, 7); } }
static void candle(V p, double h, double r, V a, V b, double power = 1) {
    Inside in(p); lathe({{.01, h}, {r * .8, h}, {r, h - r * .4}, {r, h * .5}, {r, 0}}, [=](double t, double v) { double q = t * 5 + v * 1; return mix(a, b, step(.45, .5, q - floor(q)) * (1 - step(.95, 1, q - floor(q)))); }, CLAY, 70, 20);
    rope({{0, h - .2, 0}, {.1, h + r * .7, 0}, {.25, h + r * 1.3, 0}}, r * .11, hex(0x3a2a22), MATT, 8, 6); double f = r * 2.5; Inside g({.1, h + r * .8, 0});
    lathe({{.01, 0}, {.30 * f, .22 * f}, {.36 * f, .52 * f}, {.22 * f, 1.0 * f}, {.07 * f, 1.42 * f}, {.004, 1.66 * f}}, [](double t, double) { return mix(V{2.6, .95, .22}, V{3.4, 2.5, 1.0}, exp(-pow((t - .42) / .28, 2))); }, FLAME, 24, 20); V w = F({0, .5 * f, 0}); lamps.push_back({w, V{1, .62, .28} * (900 * power)});
}
/** A round cake layer with icing running down its side. */
static void layer(double y, double r, double h, V cake, V icing, double run, int waves, int seed) {
    Inside in({0, y, 0}); lathe({{.01, h}, {r * .5, h}, {r - 1.4, h}, {r - .3, h - .5}, {r, h - 1.6}, {r, h * .5}, {r, 1.2}, {r - .4, .2}, {r - 1.5, 0}}, flat(cake), CLAY, 60, 120);
    auto drop = [=](double a) { double q = a / (2 * M_PI) * waves; int i = (int)floor(q); double f = q - i; Rng z{(uint64_t)(((i % waves + waves) % waves) * 7919 + seed) * 2654435761ull + 11}; z(); z(); double L = z.in(.35, 1); return run * (.16 + L * pow(sin(M_PI * clamp01(f)), .95)); };
    sheet(60, 420, [=](double u, double v) { double a = v * 2 * M_PI, d = drop(a), e = 1.25; double x, yy; if (u < .3) { x = r * .3 + (r - 1.6 - r * .3) * u / .3; yy = h + e; } else if (u < .5) { double q = (u - .3) / .2 * M_PI / 2; x = r - 1.6 + (1.6 + e) * sin(q); yy = h - 1.6 + (1.6 + e) * cos(q); } else { double q = (u - .5) / .5; yy = h - 1.6 - d * min(1.0, q * 1.12); double end = clamp01((q - .72) / .28); x = r + e * (1 + .22 * step(.4, .8, q)) * sqrt(max(0.0, 1 - end * end)) - .3 * end; } return V{-sin(a) * x, yy, -cos(a) * x}; }, flat(icing), PLASTIC, true);
    lathe({{.01, h + 1.25}, {r * .16, h + 1.25}, {r * .31, h + 1.25}}, flat(icing), PLASTIC, 6, 60);
}
/** Piped cream: a soft twisted peak. */
static void dollop(V p, double r, V col) { Inside in(p); lathe({{r * .8, -.1 * r}, {r, .25 * r}, {r * .92, .55 * r}, {r * .62, .95 * r}, {r * .3, 1.3 * r}, {.01, 1.62 * r}}, flat(col), CLAY, 30, 72, [](double a, double t) { return 1 + .13 * cos(8 * (a + t * 1.1)) * (1 - t * .4); }); }
static void plate(double r, V col, int m) { lathe({{.01, .2}, {r * .8, .2}, {r * .97, .7}, {r, 0}, {r * .97, -.8}, {r * .55, -1.4}, {.01, -1.4}}, flat(col), m, 40, 100); }
static void stand(double r, double h, V col, int m) { plate(r, col, m); lathe({{r * .22, -1}, {r * .10, -h * .3}, {r * .12, -h * .5}, {r * .09, -h * .7}, {r * .3, -h * .93}, {r * .46, -h}, {.01, -h}}, flat(col), m, 50, 60); }
static void cupcake(double s, V cup, V cream, vector<V> spr, V top_) {
    Inside in({0, 0, 0}, s); lathe({{.01, 0}, {6.6, 0}, {7.2, .5}, {8.2, 5}, {9.6, 11}, {9.9, 11.8}, {9.3, 11.6}}, [=](double, double v) { return mix(cup, WHITE, .35 * pow(.5 + .5 * cos(v * 2 * M_PI * 26), 3)); }, CLAY, 40, 260, [](double a, double t) { return 1 + .035 * cos(26 * a) * min(1.0, t * 3); });
    ball({0, 11, 0}, {9.6, 4.4, 9.6}, hex(0xd99a5b), CLAY, 24); vector<V> c; const int n = 90; for (int i = 0; i <= n; i++) { double t = double(i) / n, a = t * 3.35 * 2 * M_PI + 2.4, r = 6.9 * pow(1 - t, .85); c.push_back({cos(a) * r, 13.2 + t * 14.5, sin(a) * r}); }
    rope(c, [](double t) { return (3.7 - 2.2 * t) * (t > .94 ? (1 - t) / .06 * .8 + .2 : 1); }, flat(cream), CLAY, 420, 22); lathe({{8, 12}, {6, 18}, {3, 24}, {.01, 27}}, flat(cream), CLAY, 16, 40);
    sprinkles(46, [] { double t = R(), a = R.in(0, 2 * M_PI), r = 9.4 * pow(1 - t, .8) + .9; return V{cos(a) * r, 14.5 + t * 12.5, sin(a) * r}; }, spr, .75); ball({0, 30, 0}, 3.1, top_, PLASTIC, 20); rope({{0, 32.6, 0}, {.6, 35.5, 0}, {2.4, 38, 0}}, .28, hex(0x5d7a3a), CLAY, 12, 6);
}
static void donut(double s, V icing, vector<V> spr) {
    Inside in({0, 0, 0}, s); auto P = [](double A, double b, double r) { double q = 7.2 + cos(b) * r; return V{cos(A) * q, sin(b) * r * .92, sin(A) * q}; };
    sheet(90, 40, [=](double u, double v) { return P(u * 2 * M_PI, v * 2 * M_PI, 4.2); }, [](double, double v) { double b = v * 2 * M_PI; return mix(hex(0xd9944f), hex(0xf2cf96), exp(-pow(remainder(b, M_PI) / .28, 2))); }, CLAY, true);
    sheet(160, 36, [=](double u, double v) { double A = u * 2 * M_PI, lo = -.12 + .22 * sin(A * 7) + .12 * sin(A * 4 + 1), hi = M_PI + .1 - .2 * sin(A * 6 + 2), b = lo + (hi - lo) * v, e = sqrt(max(0.0, 1 - pow(2 * v - 1, 10))); return P(A, b, 4.2 + .62 * e); }, flat(icing), PLASTIC);
    sprinkles(60, [&] { double A = R.in(0, 2 * M_PI), b = R.in(.45, 2.6); return P(A, b, 5.0); }, spr, .7);
}
static void lollipop(double r, double stick, V a, V b) { // its centre is the origin
    rope({{0, 0, 0}, {0, -r - stick * .5, 0}, {0, -r - stick, 0}}, r * .075, WHITE, CLAY, 10, 12);
    for (int sg : {-1, 1}) sheet(110, 260, [=](double u, double v) { double q = v * 2 * M_PI; return V{sin(q) * r * u, cos(q) * r * u, sg * r * .26 * pow(max(0.0, 1 - pow(u, 5)), .5)}; }, [=](double u, double v) { double q = v * 3 + u * 2.6; q -= floor(q); return mix(a, b, step(.44, .5, q) * (1 - step(.94, 1, q))); }, PLASTIC, true);
}
static void hat(double r, double h, V a, V b, V pom, int style = 0) {
    lathe({{r, 0}, {r * .5, h * .5}, {r * .02, h}}, [=](double t, double v) { if (style == 0) { double q = t * 5 + v * 2; q -= floor(q); return mix(a, b, step(.45, .5, q) * (1 - step(.95, 1, q))); } double y = (1 - t) * 5.5, k = floor(y), n = 9, x = v * n + fmod(k, 2) * .5; double c = hypot((x - floor(x) - .5) * (1 - t) * 6.28 * r / n / (h / 5.5), y - k - .5); return mix(b, a, step(.2, .25, c)); }, CLAY, 150, 240);
    for (int i = 0; i < 26; i++) { double q = i * 2 * M_PI / 26; ball({cos(q) * r, .2, sin(q) * r}, r * .13, pom, CLAY, 9); } Rng z{77}; z(); for (int i = 0; i < 150; i++) { V d = norm({z.in(-1, 1), z.in(-1, 1), z.in(-1, 1)}); rope({V{0, h, 0} + d * (r * .08), V{0, h, 0} + d * (r * .34)}, r * .035, pom * z.in(.85, 1.1), CLAY, 3, 5); }
}
/** A curl of ribbon from a to b. */
static void curl(V a, V b, double turns, double r, double w, V col, int m = FOIL, double bend = 0) {
    V d = norm(b - a), s = norm(cross(d, {0, 0, 1})), k = cross(s, d); double L = len(b - a); sheet((int)(turns * 40) + 20, 4, [=](double u, double v) { double q = u * turns * 2 * M_PI, e = r * (.35 + .65 * sin(M_PI * clamp01(u * .9 + .1))); return a + d * (u * L) + s * (sin(q) * e + bend * sin(M_PI * u)) + k * (cos(q) * e + r) + d * ((v - .5) * w); }, flat(col), m); }
struct Zone { double x0, y0, x1, y1; };
static void confetti(int n, Zone in, vector<Zone> avoid, vector<V> cols, double big = 2.4, int m = FOIL, double zmax = 12) {
    for (int i = 0, k = 0; i < n && k < n * 40; k++) { double x = R.in(in.x0, in.x1), y = R.in(in.y0, in.y1); bool no = false; for (auto& a : avoid) if (x > a.x0 - 4 && x < a.x1 + 4 && y > a.y0 - 4 && y < a.y1 + 4) no = true; if (no) continue; i++;
        place(x, y, R.in(4, zmax), big * R.in(.6, 1.15), R.in(-60, 60), R.in(-60, 60), R.in(0, 180)); double q = R(), a = R.in(.2, .7); V c = pick(cols); if (q < .55) sheet(6, 3, [=](double u, double v) { double t = (u - .5) * 2; return V{t, (v - .5) * 1.1, a * t * t * .5}; }, flat(c), m); else if (q < .85) lathe({{.01, 0}, {.4, .02}, {.75, .0}}, flat(c), m, 3, 18); else puff(starR, .12, c, m); }
    world(); }
static void bunting(double y0, double sag, int n, double flag, vector<V> cols, double z = 6) {
    vector<V> c; auto Y = [=](double t) { return y0 + sag * 4 * t * (1 - t); }; for (int i = 0; i <= 30; i++) { double t = i / 30.0; c.push_back(at(-6 + 312 * t, Y(t), z)); } rope(c, .55, WHITE, SATIN, 120, 8);
    for (int i = 0; i < n; i++) { double t = (i + .5) / n, w = 312.0 / n * .84, tl = R.in(-4, 4), wv = R.in(0, 6); place(-6 + 312 * t, Y(t), z, 1, R.in(-10, 4), R.in(-12, 12), -atan((Y(t + .01) - Y(t - .01)) / 6.24) * 57.3 + tl * .4); V k = cols[i % cols.size()];
        sheet(24, 18, [=](double u, double v) { double q = 2 * v - 1; return V{q * w * .5 * (1 - u), -flag * u + .4, .9 * sin(q * 2.4 + wv + u * 2) * (u + .15)}; }, [=](double u, double v) { double e = min(u * flag, min(v, 1 - v) * w * (1 - u)); double s = exp(-pow((e - 1.6) / .28, 2)); return mix(k, WHITE, .45 * s); }, MATT); rope({{-w * .5, .3, .2}, {0, .3, .4}, {w * .5, .3, .2}}, .9, WHITE, MATT, 8, 8); } world(); }
/** A leaf from b along d, facing up. */
static void leaf(V b, V d, V up, double L, double wide, double bend, V col, V vein, int m) {
    d = norm(d); V s = norm(cross(d, up)), n = cross(s, d); double wav = R.in(0, 6.28);
    sheet(26, 12, [=](double t, double v) { double q = 2 * v - 1, w = L * wide * .5 * pow(sin(M_PI * pow(min(.9995, max(.0005, t)), .74)), .9), a = bend * t, l = fabs(bend) < 1e-3 ? t * L : L * sin(a) / bend, r = fabs(bend) < 1e-3 ? 0 : -L * (1 - cos(a)) / bend; return b + d * l + s * (q * w) + n * (r + .28 * fabs(q) * w + .02 * L * sin(wav + t * 6) * fabs(q)); }, [=](double, double v) { return mix(col, vein, .6 * exp(-pow((2 * v - 1) / .08, 2))); }, m); }
static void cloud(double s, vector<array<double, 4>> b, V col) { Inside in({0, 0, 0}, s); Sdf f = [=](V p) { double d = 1e9; for (auto& q : b) d = smin(d, len(p - V{q[0], q[1], q[2]}) - q[3], 2.5); return max(d, -(p.y + 4)); }; V lo{1e9, 1e9, 1e9}, hi{-1e9, -1e9, -1e9}; for (auto& q : b) { lo = {min(lo.x, q[0] - q[3] - 1), min(lo.y, q[1] - q[3] - 1), min(lo.z, q[2] - q[3] - 1)}; hi = {max(hi.x, q[0] + q[3] + 1), max(hi.y, q[1] + q[3] + 1), max(hi.z, q[2] + q[3] + 1)}; } clay(f, lo, hi, .42, [=](V) { return col; }, CLAY); }
static const vector<array<double, 4>> CLOUD_A{{-15, 1, 0, 7}, {-6, 5, 1, 9.5}, {6, 7, 0, 11}, {17, 2, 1, 8}, {0, 0, 4, 7}, {10, 0, 4, 7}}, CLOUD_B{{-10, 1, 0, 6.5}, {0, 5, 0, 9}, {10, 1, 1, 7}, {2, 0, 4, 6.5}};
static void rainbow(double r, double w, vector<V> cols) { for (size_t i = 0; i < cols.size(); i++) { double q = r - i * w; sheet(90, 24, [=](double u, double v) { double a = M_PI * u, b = v * 2 * M_PI, k = q + cos(b) * w * .53; return V{-cos(a) * k, sin(a) * k, sin(b) * w * .75}; }, flat(cols[i]), CLAY, true); } }
static void eye(V p, double r, V n = {0, 0, 1}, V iris = hex(0x1c1518)) { n = norm(n); ball(p - n * (r * .35), r, iris, PLASTIC, 22); ball(p + n * (r * .52) + V{-r * .30, r * .36, 0}, r * .26, WHITE * 1.05, MATT, 10); ball(p + n * (r * .60) + V{r * .26, -r * .26, 0}, r * .13, WHITE, MATT, 8); }
static void smile(Sdf f, double x0, double y0, double x1, double y1, double sag, double r, V col) { vector<V> c; for (int i = 0; i <= 12; i++) { double t = i / 12.0; c.push_back(front(f, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - sag * 4 * t * (1 - t)) + V{0, 0, r * .3}); } rope(c, [=](double t) { return r * (.55 + .45 * sin(M_PI * t)); }, flat(col), CLAY, 40, 8); }
static void cone(V p, V d, double r, double h, V col, int m) { d = norm(d); V s = norm(cross(d, fabs(d.z) > .8 ? V{1, 0, 0} : V{0, 0, 1})), k = cross(s, d); sheet(16, 24, [=](double u, double v) { double a = v * 2 * M_PI, q = r * (1 - pow(u, 1.6)) + .02; return p + d * (h * u) + (s * cos(a) + k * sin(a)) * q; }, flat(col), m, true); }

/** A friendly T. rex, facing right, about 104 tall. */
static void rex(V skin, V belly, V spike) {
    Sdf f = [](V p) { V m{p.x, p.y, fabs(p.z)}; double d = egg(p, {-2, 37, 0}, {23, 25, 20}); d = smin(d, egg(p, {7, 56, 0}, {16, 17, 14.5}), 12); d = smin(d, egg(p, {15, 84, 0}, {20, 18, 17}), 11); d = smin(d, egg(p, {31, 78, 0}, {16, 11.5, 13.5}), 9);
        d = smin(d, cap(p, {-14, 30, 0}, {-36, 17, 0}, 15, 9), 9); d = smin(d, cap(p, {-36, 17, 0}, {-60, 21, 0}, 9, 2.6), 7); d = smin(d, cap(m, {-2, 26, 13}, {1, 9, 15}, 11, 8.6), 5); d = smin(d, egg(m, {7, 5, 15.5}, {12, 5.6, 8.5}), 4); d = smin(d, cap(m, {17, 54, 11}, {29, 49, 14}, 4.4, 3.6), 3); d = smin(d, cap(m, {29, 49, 14}, {31, 53, 14}, 3.4, 2.8), 2); return max(d, -p.y); };
    clay(f, {-66, -1, -28}, {52, 106, 28}, .75, [=](V p) { double b = p.x - (-1 + .22 * (p.y - 40)) - 8 + .012 * p.z * p.z * -1; double k = p.y < 68 && p.y > 13 && fabs(p.z) < 13.5 ? step(-1, 3, b) * step(13, 17, p.y) * (1 - step(62, 68, p.y)) * (1 - step(10.5, 13, fabs(p.z))) : 0; V c = mix(skin, skin * .78, .5 * step(60, 90, p.y - p.x * .5) + .0); for (auto& q : vector<V>{{-14, 50, 16}, {-20, 38, 17}, {-8, 60, 11}, {-26, 28, 12}, {4, 97, 10}, {-2, 88, 12}, {-40, 22, 7}}) { double e = hypot(p.x - q.x, p.y - q.y); c = mix(c, skin * .62, .7 * (1 - step(2.2, 3.2, e))); } return mix(c, belly, k); }, CLAY);
    vector<V> bk{{4, 102, 0}, {-4, 96, 0}, {-8, 86, 0}, {-9, 75, 0}, {-12, 64, 0}, {-20, 54, 0}, {-26, 44, 0}, {-32, 34, 0}, {-41, 26, 0}, {-51, 23, 0}}; for (size_t i = 0; i < bk.size(); i++) { V n = norm(V{f(bk[i] + V{1, 0, 0}) - f(bk[i] - V{1, 0, 0}), f(bk[i] + V{0, 1, 0}) - f(bk[i] - V{0, 1, 0}), 0}); V p = bk[i] - n * (f(bk[i]) + 1.4); double s = i < 7 ? 1 : 1 - (i - 6) * .2; cone(p, n, 4.6 * s, 8.6 * s, spike, CLAY); }
    V e = front(f, 23, 90); eye(e, 4.3, {.25, .1, 1}); V e2 = front(f, 43, 84); ball(e2, {1.1, .8, .6}, skin * .35, CLAY, 10); smile(f, 22, 76, 44.5, 78, 3.4, .75, skin * .3); V ch = front(f, 20, 80); ball(ch - V{0, 0, .7}, {3.6, 2.4, 1}, hex(0xf59a8a), CLAY, 14);
    for (int i = 0; i < 3; i++) { double x = 28 + i * 5.4; V t = front(f, x, 73.2 + (i == 2 ? .6 : 0)); cone(t + V{0, .6, -.2}, {0, -1, .15}, 1.2, 2.5, WHITE, CLAY); } for (int sg : {-1, 1}) for (int i = 0; i < 3; i++) ball({17.5 - fabs(i - 1.0) * .8, 2.6, sg * 15.5 + (i - 1) * 4.6}, {2, 1.9, 1.7}, WHITE, CLAY, 10);
}
/** A gentle long-necked dinosaur, facing left, about 100 tall. */
static void longneck(V skin, V belly, V spot) {
    Sdf f = [](V p) { V m{p.x, p.y, fabs(p.z)}; double d = egg(p, {4, 33, 0}, {30, 20, 19}); d = smin(d, cap(p, {-16, 38, 0}, {-27, 62, 0}, 14, 9.5), 12); d = smin(d, cap(p, {-27, 62, 0}, {-30, 82, 0}, 9.5, 8.5), 6); d = smin(d, egg(p, {-34, 90, 0}, {13, 11.5, 11.5}), 6); d = smin(d, egg(p, {-45, 86, 0}, {9, 7, 8.5}), 6);
        d = smin(d, cap(p, {28, 32, 0}, {48, 21, 0}, 13, 7.5), 9); d = smin(d, cap(p, {48, 21, 0}, {68, 27, 0}, 7.5, 2.2), 6); d = smin(d, cap(m, {-12, 22, 11}, {-13, 5, 12}, 8.6, 8), 4); d = smin(d, cap(m, {20, 22, 11}, {21, 5, 12}, 9, 8.2), 4); return max(d, -p.y); };
    vector<V> sp{{-6, 45, 0}, {8, 47, 0}, {21, 43, 0}, {1, 36, 0}, {15, 35, 0}, {30, 34, 0}, {-22, 52, 0}, {-25, 66, 0}, {-28, 77, 0}, {42, 27, 0}, {53, 24, 0}};
    clay(f, {-58, -1, -26}, {74, 106, 26}, .75, [=](V p) { V c = skin; for (size_t i = 0; i < sp.size(); i++) { double e = hypot(p.x - sp[i].x, p.y - sp[i].y), r = 2.2 + (i * 7 % 5) * .42; c = mix(c, spot, .9 * (1 - step(r - .4, r + .4, e))); } double k = 1 - step(15, 21, p.y + .1 * fabs(p.z) + (p.x > 34 ? 10 : 0)); if (p.x > -22 && p.x < 34 && fabs(p.z) < 9) c = mix(c, belly, k * step(11.5, 14, p.y) * step(8, 10, min(fabs(p.x + 13), fabs(p.x - 21)))); return mix(c, belly, .75 * step(-22, -27, p.x + .0 * p.y) * (p.y < 78 && p.y > 40 ? step(3, 7, -(p.x + 24) + (62 - p.y) * -.28) : 0)); }, CLAY);
    V e = front(f, -36, 93.5); eye(e, 3.7, {-.25, .1, 1}); V n = front(f, -50, 88.6); ball(n, {.9, .7, .5}, skin * .35, CLAY, 10); smile(f, -52, 84, -37, 84.5, 2.8, .65, skin * .3); V ch = front(f, -34, 87); ball(ch - V{0, 0, .7}, {3.1, 2.1, .9}, hex(0xf59a8a), CLAY, 14);
    for (int x : {-13, 21}) for (int sg : {-1, 1}) for (int i = 0; i < 3; i++) ball({x - 7.4 + fabs(i - 1.0) * .9, 2.2, sg * 12.0 + (i - 1) * 4.2}, {1.7, 1.7, 1.6}, WHITE, CLAY, 10);
}
/** A little unicorn, facing right, about 105 tall with its horn. */
static void unicorn(V coat, V hoof, vector<V> hair) {
    Sdf f = [](V p) { V m{p.x, p.y, fabs(p.z)}; double d = egg(p, {-2, 35, 0}, {25, 17, 15.5}); d = smin(d, cap(p, {14, 40, 0}, {22, 60, 0}, 13, 10.5), 9); d = smin(d, egg(p, {25, 72, 0}, {16.5, 15.5, 14.5}), 7); d = smin(d, egg(p, {38, 65, 0}, {11.5, 9.5, 10}), 8);
        d = smin(d, cap(m, {-17, 27, 8.5}, {-18, 4, 9}, 7.6, 6.4), 4); d = smin(d, cap(m, {13, 27, 8.5}, {14, 4, 9}, 7.4, 6.2), 4); d = smin(d, cap(m, {17, 84, 8}, {14.5, 94, 10}, 4.3, 1.2), 2.5); return max(d, -p.y); };
    clay(f, {-30, -1, -22}, {52, 98, 22}, .62, [=](V p) { V c = coat; c = mix(c, hoof, 1 - step(6.8, 7.4, p.y)); c = mix(c, hex(0xffc9d8), .55 * step(37, 46, p.x) * step(50, 56, p.y)); return c; }, CLAY);
    { Inside in({26, 85, 0}, 1, 0, 0, -16); lathe({{4.2, -2}, {3.9, 2}, {2.4, 12}, {1.1, 20}, {.02, 25}}, flat(GOLDC), GOLD, 160, 48, [](double a, double t) { double q = t * 6.5 - a / (2 * M_PI); q -= floor(q); return 1 + .14 * pow(sin(M_PI * q), .8) - .06; }); }
    auto lock = [&](vector<V> c, double r, V k) { rope(c, [=](double t) { return r * pow(max(0.0, sin(M_PI * (.16 + .84 * t))), .75) * sqrt(1 - pow(1 - min(1.0, t / .10), 2)) + .02; }, [=](double t, double v) { return mix(k, k * .82, .5 + .5 * cos(v * 6.283 * 3)) * (.95 + .1 * t); }, CLAY, 60, 22); }; int n = hair.size();
    for (int i = 0; i < 7; i++) { double t = i / 6.0; V a = mix({19, 88, 0}, {-1, 47, 0}, t) + V{-3 * sin(M_PI * t), 0, 0}; for (int sg : {-1, 1}) { double z = sg * 6; lock({a + V{3, 2, z * .4}, a + V{-7, 1, z}, a + V{-13, -6, z * 1.7}, a + V{-11, -14, z * 1.9}, a + V{-17, -17, z * 1.8}}, 4.6, hair[(i + (sg > 0)) % n]); } }
    for (int i = 0; i < 3; i++) lock({{20.0 + i * 1.5, 88, 3.0 + i}, {27.0 + i, 90.0 - i, 8.0 + i * 1.6}, {31.0 + i, 84.0 - i * 2, 12.0 + i * .8}, {29.0 + i * 1.4, 78.0 - i * 2, 14.6}}, 3.1, hair[i % n]);
    for (int i = 0; i < 6; i++) { double z = (i - 2.5) * 2.6; lock({{-22, 42, z * .4}, {-34, 47.0 - i, z}, {-43, 38.0 - i * 1.2, z * 1.4}, {-42, 24.0 - i, z * 1.5}, {-50, 14.0 + i * .8, z * 1.3}}, 5.2, hair[i % n]); }
    V e = front(f, 31, 73); eye(e, 3.9, {.35, .05, 1}, hex(0x2a1838)); for (int i = 0; i < 3; i++) { double a = 2.3 + i * .38; V q = e + V{cos(a) * 3.6, sin(a) * 3.6, 1.2}; rope({q, q + V{cos(a) * 1.7, sin(a) * 1.7 + .4, .5}}, .38, hex(0x2a1838), CLAY, 4, 6); }
    V ch = front(f, 28, 65); ball(ch - V{0, 0, .6}, {3.2, 2.1, .9}, hex(0xff9fbb), CLAY, 14); V nn = front(f, 45.5, 66.5); ball(nn, {.8, 1, .5}, hex(0xd98aa0), CLAY, 10); smile(f, 35, 59.6, 45.5, 60.4, 1.8, .5, hex(0xb05a78));
}
static void crown(double r, double h, V gem1, V gem2) {
    const int n = 9; sheet(40, 360, [=](double u, double v) { double a = v * 2 * M_PI, q = v * n; q = fabs(q - floor(q) - .5) * 2; double H = h * (.42 + .58 * pow(q, 1.25)); return V{-sin(a) * r * (1 + .20 * u * H / h), u * H, -cos(a) * r * (1 + .20 * u * H / h)}; }, flat(GOLDC), GOLD, true);
    for (double y : {.02, .30}) sheet(120, 12, [=](double u, double v) { double a = u * 2 * M_PI, b = v * 2 * M_PI, q = r * (1 + .07 * y) + cos(b) * r * .06; return V{cos(a) * q, h * y + sin(b) * r * .06, sin(a) * q}; }, flat(GOLDP), FOIL, true);
    for (int i = 0; i < n; i++) { double a = i * 2 * M_PI / n; V d{sin(a), 0, -cos(a)}; ball(d * (r * 1.20) + V{0, h * 1.05, 0}, r * .10, WHITE, LATEX, 16); double b = a + M_PI / n; V e{sin(b), 0, -cos(b)}; ball(e * (r * 1.05) + V{0, h * .165, 0}, r * .095, i % 2 ? gem1 : gem2, PLASTIC, 14); } }
/** A champagne flute, about 100 tall. */
static void flute(double fill) {
    lathe({{15, 0}, {14.6, .6}, {8, 1.4}, {2, 3}, {1.1, 8}, {1.0, 24}, {1.5, 36}, {4.5, 42}, {9.4, 53}, {11.6, 68}, {11.4, 84}, {10.2, 100}}, flat(WHITE), GLASS, 110, 90); lathe({{9.8, 99.7}, {10.2, 100.4}, {10.5, 99.8}, {10.2, 99.2}, {9.8, 99.7}}, flat(GOLDC), GOLD, 14, 90); lathe({{14.6, .2}, {15.2, .7}, {14.7, 1}}, flat(GOLDC), GOLD, 8, 90); lathe({{1.2, 34}, {1.9, 35.6}, {1.9, 36.6}, {1.6, 38}}, flat(GOLDC), GOLD, 12, 30);
    double h = 43 + 45 * fill; Pts p{{.01, 40.6}, {3.6, 42}, {8.7, 53}, {10.9, 68}}; p.push_back({10.75, h}); p.push_back({10.3, h + .3}); p.push_back({.01, h + .3}); lathe(p, [](double t, double) { return mix(hex(0xd98f1e), hex(0xf7cf72), clamp01(t * 1.2)); }, SATIN, 60, 70); for (int i = 0; i < 70; i++) { double a = R.in(0, 6.28), y = R.in(48, h - 1), q = curve(p, .2)[0]; (void)q; double r = y < 53 ? 6 : y < 60 ? 9.6 : 10.8; ball({cos(a) * r, y, sin(a) * r}, R.in(.25, .6), hex(0xfff0c4), PLASTIC, 7); }
    for (int i = 0; i < 40; i++) { double a = R.in(0, 6.28); ball({cos(a) * R.in(4, 9.8), h + .5, sin(a) * R.in(4, 9.8)}, R.in(.4, .9), hex(0xfff3d6), PLASTIC, 8); } }
/** A party popper lying along y, mouth up. */
static void popper(double r, double h, V a, V b) { lathe({{.01, 0}, {r * .22, .4}, {r * .3, h * .12}, {r * .62, h * .56}, {r, h}, {r * .92, h}, {r * .5, h * .6}}, [=](double t, double v) { double q = t * 6 + v * 2; q -= floor(q); return t > .82 ? GOLDP : mix(a, b, step(.45, .5, q) * (1 - step(.95, 1, q))); }, CLAY, 140, 90); lathe({{r * .97, h - 1.2}, {r * 1.08, h - .6}, {r * 1.06, h + .3}, {r * .95, h + .2}}, flat(GOLDC), GOLD, 14, 60); }
