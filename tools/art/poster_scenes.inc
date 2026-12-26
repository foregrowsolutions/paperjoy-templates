// Pictures for shop posters, named after their template. Numbers are places on the poster (300 x 424, y from the top).
/** One stage curtain, tied back with a gold rope. g: -1 left, 1 right. */
static void stageCurtain(int g, V col) {
    const double H = CH, tieY = 262; auto inner = [=](double y) { double t = y / tieY; return y < tieY ? 58 - 34 * pow(t, 1.7) : 24 + 22 * pow((y - tieY) / (H - tieY), .8); };
    auto X = [=](double d) { return g < 0 ? d - 8 : 308 - d; };
    sheet(170, 200, [=](double u, double v) { double y = -8 + (H + 20) * u, w = inner(max(0.0, y)) + 8, pinch = 1 - .72 * exp(-pow((y - tieY) / 34, 2)); double s = v + .018 * sin(y * .021 + v * 5); double f = sin(s * 2 * M_PI * 5.5) + .28 * sin(s * 2 * M_PI * 11 + 1); return at(X(s * w), y, 15 + 8.0 * pinch * f * (.55 + .45 * min(1.0, w / 80))); },
          [=](double, double v) { return col * (1 + .06 * sin(v * 90)); }, SATIN);
    double w = inner(tieY); vector<V> c; for (int i = 0; i <= 12; i++) { double t = i / 12.0; c.push_back(at(X(-4 + (w + 9) * t), tieY - 9 + 12 * t + 4 * sin(M_PI * t), 27 * sqrt(max(0.05, 1 - pow(2 * t - 1, 4))))); }
    for (double o : {-2.6, 0.0, 2.6}) { vector<V> d = c; for (auto& p : d) p.y += o; rope(d, 1.7, GOLDC, GOLD, 70, 12); }
    V k = at(X(w + 5), tieY + 3, 30); ball(k, {5, 5.4, 5}, GOLDC, GOLD, 24); for (int i = 0; i < 46; i++) { double a = i * 2.39996, r = 4.6 * sqrt((i + .5) / 46); rope({k + V{cos(a) * r * .5, -3, sin(a) * r * .5}, k + V{cos(a) * r, -14, sin(a) * r}, k + V{cos(a) * r * 1.25, -27 - 2 * sin(i * 1.7), sin(a) * r * 1.2}}, .62, i % 3 ? GOLDC : GOLDP, SATIN, 10, 6); } rope({k + V{-4, -5.5, 3}, k + V{0, -6.4, 5.5}, k + V{4, -5.5, 3}}, 1.2, GOLDP, GOLD, 12, 10);
}
/** The short curtain along the top, hanging in curves with a gold fringe. */
static void valance(int n, double top_, double sag, V col) {
    double W = 316.0 / n; for (int i = 0; i < n; i++) { double x0 = -8 + W * i; auto low = [=](double t) { return top_ + sag * pow(sin(M_PI * t), .75); };
        sheet(60, 80, [=](double u, double v) { double y = -6 + (low(v) + 6) * u, q = u * low(v) / 9.5; return at(x0 + W * v, y, 30 + 7 * sin(M_PI * v) + 1.7 * sin(q * 2 * M_PI + 0.6 * sin(v * 6)) * sin(M_PI * v)); }, flat(col), SATIN);
        vector<V> e; for (int k = 0; k <= 16; k++) { double t = k / 16.0; e.push_back(at(x0 + W * t, low(t), 31.5 + 7 * sin(M_PI * t))); } rope(e, 1.5, GOLDC, GOLD, 60, 10);
        for (int k = 0; k < 30; k++) { double t = (k + .5) / 30; V p = at(x0 + W * t, low(t), 31.5 + 7 * sin(M_PI * t)); rope({p, p - V{0, 7.0, 0}}, .72, k % 2 ? GOLDC : GOLDP, SATIN, 3, 6); } }
}
static bool posters(const string& s) {
    if (s == "po-coming-soon") {
        CH = 424; night(); bright({1.0, .90, .84}, {.36, .22, .34}); expo = .92; const V red = hex(0xa80f24);
        glowAt(150, 250, 84, 70, {2.6, 1.0, .75}, .42); glowAt(150, 296, 100, 24, {2.4, .9, .9}, .42);
        stageCurtain(-1, red); stageCurtain(1, red); valance(4, 20, 17, red);
        place(150, 306, 46, 1, 14); lathe({{.01, 0}, {60, 0}, {61, 1}, {61, 7}, {60, 8}, {.01, 8}}, flat(hex(0x3a1a5c)), PLASTIC, 60, 120); lathe({{61.4, 6.2}, {61.9, 7.2}, {61.4, 8.2}}, flat(GOLDC), GOLD, 8, 120);
        place(150, 298, 46, 1, 14); lathe({{.01, 0}, {45, 0}, {46, 1}, {46, 6}, {45, 7}, {.01, 7}}, flat(hex(0x4a2478)), PLASTIC, 60, 120); lathe({{46.4, 5.2}, {46.9, 6.2}, {46.4, 7.2}}, flat(GOLDC), GOLD, 8, 120);
        place(150, 291, 50, 1, 14, -24); gift(56, 48, hex(0x6a24d8), hex(0xf0a818), false, SATIN); world();
        lamps.push_back({at(150, 214, 130), V{1.0, .82, .62} * 2600});
        star(84, 240, 40, 7.5, GOLDC, 14); star(217, 228, 40, 8.5, GOLDC, -12); star(228, 272, 44, 5, GOLDP, 8); star(73, 277, 44, 5, GOLDP, -10);
        confetti(38, {50, 200, 250, 300}, {{104, 196, 196, 320}}, {GOLDC, hex(0xff5f98), hex(0x6fd0ff), hex(0xb08bff)}, 2.5);
    } else return false;
    return true;
}
