// One picture per card. Numbers are places on the card (300 wide, y from the top).
static void night() { skyK = .34; paper = {.03, .022, .05}; darkA = .5; darkB = .35; darkC = {.002, .001, .004}; expo = .86; }
static void bright(V hi, V lo) { skyHi = hi; skyLo = lo; }
static void scene(const string& s) {
    const V pink = hex(0xff5f98), coral = hex(0xff5a5f), sun = hex(0xffbe32), mint = hex(0x2fc4a4), blue = hex(0x3f9df0), violet = hex(0x8d6bf0), rose = hex(0xf06292), cream = hex(0xfff0dc);
    const vector<V> party{pink, sun, mint, violet, blue}, sugar{pink, sun, mint, blue, WHITE, coral};
    if (s == "balloon-party") {
        bright({.96, .90, .90}, {.42, .30, .32}); bunting(3, 15, 10, 25, party);
        balloon(31, 195, 26, 23, pink, 8, LATEX, 38, 306); balloon(62, 171, 12, 17, sun, -8, LATEX, 38, 306); balloon(20, 241, 40, 16, mint, 14, LATEX, 38, 306); balloon(60, 225, 46, 14, violet, -10, LATEX, 38, 306);
        balloon(268, 189, 26, 23, blue, -8, LATEX, 262, 312); balloon(238, 167, 12, 16.5, coral, 8, LATEX, 262, 312); balloon(280, 237, 40, 16, sun, -14, LATEX, 262, 312); balloon(240, 221, 46, 14, pink, 10, LATEX, 262, 312);
        halos.push_back({42, 366, 48, 9, {.10, .012, .03}, .34, false}); halos.push_back({260, 366, 42, 9, {.10, .012, .03}, .34, false});
        place(42, 366, 36, 1, 17, 30); gift(48, 38, violet, sun); place(259, 366, 34, 1.42, 15, 0); cupcake(1.18, mint, hex(0xffb3cd), sugar, hex(0xe0213f)); world();
        confetti(46, {4, 48, 296, 370}, {{40, 44, 262, 150}, {84, 146, 218, 302}, {70, 300, 226, 356}, {0, 142, 84, 262}, {216, 140, 300, 260}, {0, 300, 84, 375}, {222, 300, 300, 375}}, party, 2.3, PLASTIC);
    } else if (s == "confetti-pop") {
        night(); bright({.80, .70, 1.0}, {.35, .20, .55}); const vector<V> foil{hex(0xffc94a), hex(0xff5f9e), hex(0x4fd8c8), hex(0x8fa8ff), GOLDC};
        halos.push_back({150, 300, 118, 84, {1.6, .40, .95}, .42, false});
        star(35, 38, 14, 24, GOLDC, 14, FOIL, 14); star(266, 36, 14, 22, hex(0xff5f9e), -16, FOIL, -14); balloon(76, 17, 6, 13, hex(0x7a5cf0), 8); balloon(224, 15, 6, 12.5, hex(0x2fc4b4), -8); balloon(8, 82, 6, 13, hex(0xff5f9e), 6); balloon(295, 80, 6, 13, GOLDC, -6, GOLD);
        halos.push_back({150, 370, 70, 8, {.001, .0, .003}, .7, false});
        place(150, 361, 60, .98, 17); stand(43, 11, GOLDC, GOLD); { layer(1, 35, 25, hex(0xf27fae), hex(0xfff2e6), 13, 17, 5); layer(27, 23, 20, hex(0xfff2e6), hex(0xf0b43c), 10, 12, 9); for (int i = 0; i < 16; i++) { double a = i * 2 * M_PI / 16; dollop({cos(a) * 29.5, 27.2, sin(a) * 29.5}, 3.1, hex(0xfff2e6)); } for (int i = 0; i < 20; i++) { double a = i * 2 * M_PI / 20; dollop({cos(a) * 37, 1.4, sin(a) * 37}, 3.0, hex(0xf7a8c8)); }
            sprinkles(70, [] { double a = R.in(0, 6.28); return V{cos(a) * 35.4, R.in(4, 14), sin(a) * 35.4}; }, foil, 1); for (int i = 0; i < 5; i++) { double a = M_PI * (.5 + (i - 2) * .36) ; candle({cos(a) * 14.5, 48.3, sin(a) * 9 - 3}, 17, 1.7, i % 2 ? hex(0x4fd8c8) : hex(0xff5f9e), WHITE, .55); V w = lamps.back().p; halos.push_back({w.x, CH - w.y, 15, 17, {3.4, 1.5, .4}, .55, false}); } } world();
        for (int sg : {-1, 1}) { double cx = 150 + sg * 122; place(cx, 372, 26, 1, 14, 0, sg * 28); popper(12, 46, sg < 0 ? hex(0x7a5cf0) : hex(0xff5f9e), hex(0xffe9b8)); world(); double mx = 150 + sg * 101, my = 332; for (int i = 0; i < 4; i++) { double a = (-62 + i * 26) * M_PI / 180 * 1.0; V d{sin(a * .55 + sg * -.12) , cos(a * .55 + sg * -.12), 0}; V p = at(mx, my, 24); curl(p, p + V{d.x * (26 + i * 4), d.y * (30 + i * 5), 6.0 * i - 8}, 2.6, 2.6, 2.4, foil[(i + (sg > 0)) % 5]); }
            confetti(20, {mx - 24, 250, mx + 24, 326}, {{92, 262, 208, 375}}, foil, 2.4, FOIL, 34); }
        confetti(74, {3, 3, 297, 320}, {{34, 56, 266, 168}, {60, 166, 240, 182}, {30, 184, 270, 256}, {88, 250, 212, 375}, {10, 12, 62, 64}, {242, 12, 290, 62}}, foil, 2.7);
        for (auto& b : vector<array<double, 4>>{{52, 210, 20, .05}, {262, 176, 26, .045}, {20, 150, 14, .05}, {286, 236, 15, .05}, {118, 40, 16, .05}, {180, 26, 22, .04}}) halos.push_back({b[0], b[1], b[2], b[2], {1.3, .9, 1.4}, b[3], true});
    } else if (s == "sweet-party") {
        CH = 420; bright({.92, .93, .97}, {.36, .32, .36}); bunting(3, 13, 11, 22, party);
        balloon(40, 158, 26, 22, coral, 8, LATEX, 46, 242); balloon(70, 136, 12, 13, sun, -8, LATEX, 46, 242); balloon(20, 200, 40, 14, blue, 14, LATEX, 46, 242); balloon(66, 192, 44, 12, mint, -10, LATEX, 46, 242);
        balloon(260, 158, 26, 22, violet, -8, LATEX, 254, 242); balloon(230, 136, 12, 13, pink, 8, LATEX, 254, 242); balloon(280, 200, 40, 14, sun, -14, LATEX, 254, 242); balloon(234, 192, 44, 12, coral, 10, LATEX, 254, 242);
        halos.push_back({34, 411, 40, 8, {.10, .012, .03}, .3, false}); halos.push_back({266, 411, 40, 8, {.10, .012, .03}, .3, false});
        place(16, 358, 26, 1, 0, -12, 9); lollipop(14, 40, pink, WHITE); place(34, 412, 44, 1.42, 15); cupcake(1, violet, hex(0xfff0c2), sugar, hex(0xe0213f));
        place(268, 411, 30, 1, 17, -28); gift(39, 31, mint, coral); place(221, 405, 56, 1.12, 60, 0, 8); donut(1, hex(0xff7fae), sugar); world();
        confetti(34, {4, 40, 296, 414}, {{20, 40, 280, 130}, {94, 122, 206, 236}, {26, 236, 274, 362}, {0, 118, 84, 244}, {216, 118, 300, 244}, {0, 350, 74, 420}, {52, 362, 248, 400}, {218, 350, 300, 420}}, party, 2.2, PLASTIC);
    } else if (s == "dino-land") {
        bright({.92, .96, .95}, {.38, .42, .30}); darkC = {.02, .045, .015};
        // hills of clay
        place(0, 375, 0); { V g1 = hex(0x8fce62), g2 = hex(0x6dba50); ball({40, -44, 14}, {150, 76, 16}, g2, CLAY, 90); ball({262, -48, 18}, {150, 78, 16}, g2 * .92, CLAY, 90); ball({150, -66, 34}, {230, 84, 20}, g1, CLAY, 100); } world();
        // sun and clouds
        place(262, 40, 8, 1); { ball({0, 0, 0}, {17, 17, 11}, hex(0xffc83a), CLAY, 40); for (int i = 0; i < 12; i++) { double a = i * M_PI / 6; rope({{cos(a) * 22, sin(a) * 22, 0}, {cos(a) * 25, sin(a) * 25, 0}, {cos(a) * 28.5, sin(a) * 28.5, 0}}, [](double t) { return 2.3 * sqrt(max(0.0, 1 - pow(2 * t - 1, 6))) + .02; }, flat(hex(0xffb020)), CLAY, 16, 14); } }
        place(34, 40, 14, .95); cloud(1, CLOUD_A, WHITE); place(276, 118, 12, .62); cloud(1, CLOUD_B, WHITE); place(20, 128, 12, .6); cloud(1, CLOUD_B, WHITE);
        world(); // big leaves behind the dinosaurs
        for (int i = 0; i < 6; i++) { double a = (-75 + i * 30) * M_PI / 180; leaf(at(8, 318, 16), {sin(a), cos(a), .25}, {0, -.2, 1}, 44 - 3 * abs(i - 3), .34, .8, i % 2 ? hex(0x3f9d4d) : hex(0x5bb84e), hex(0xbfe58c), CLAY); leaf(at(294, 312, 16), {sin(a), cos(a), .25}, {0, -.2, 1}, 42 - 3 * abs(i - 2), .34, .8, i % 2 ? hex(0x2f8f5b) : hex(0x53b06a), hex(0xbfe58c), CLAY); }
        place(54, 348, 62, .95, 8, -16); rex(hex(0x5cb85a), hex(0xf6e7a8), hex(0xff8a3c)); { Inside in({9, 98, 0}, 1, 0, 0, 14); hat(8.5, 21, hex(0xff5a7a), hex(0xfff0c8), sun); }
        place(243, 347, 62, .88, 8, 16); longneck(hex(0x4ba7dc), hex(0xe4f3f7), hex(0x2f7fc0)); { Inside in({-31, 99.5, 0}, 1, 0, 0, -10); hat(7.5, 19, sun, hex(0xff6a4d), WHITE); } world();
        // a few flowers and stones
        for (auto& q : vector<array<double, 3>>{{112, 361, 0}, {186, 360, 1}, {12, 360, 2}, {289, 358, 0}, {150, 366, 2}, {76, 367, 1}, {226, 367, 0}}) { place(q[0], q[1], 60, .9, 25); V k = q[2] == 0 ? hex(0xff7fa8) : q[2] == 1 ? WHITE : hex(0xffc83a); for (int i = 0; i < 5; i++) { double a = i * 1.2566; ball({cos(a) * 2.3, sin(a) * 2.3, 0}, {1.7, 1.7, .9}, k, CLAY, 12); } ball({0, 0, .6}, 1.4, q[2] == 2 ? hex(0xff8a3c) : hex(0xffc83a), CLAY, 12); } world();
        confetti(22, {6, 96, 294, 250}, {{26, 88, 274, 132}, {80, 128, 220, 262}, {0, 112, 40, 140}, {256, 104, 296, 130}, {0, 222, 300, 375}}, {hex(0xff7043), hex(0xffca28), hex(0x42a5f5), hex(0xab47bc)}, 2.3, PLASTIC);
    } else if (s == "champagne-gold") {
        night(); bright({1.0, .90, .72}, {.32, .24, .15}); const V black = hex(0x17140f), champ = hex(0xf0d9b0); const vector<V> g{GOLDC, GOLDP, hex(0xd99a35), champ};
        for (auto& b : vector<array<double, 4>>{{66, 62, 24, .07}, {232, 74, 28, .06}, {112, 26, 16, .07}, {196, 30, 19, .07}, {40, 120, 14, .05}, {262, 130, 15, .05}, {150, 60, 60, .03}}) halos.push_back({b[0], b[1], b[2], b[2], {1.7, .82, .30}, b[3], true}); halos.push_back({150, 62, 96, 80, {1.5, .58, .16}, .32, false});
        place(121, 119, 26, .97, 6, 0, -15); flute(.82); place(179, 119, 32, .97, 6, 0, 15); flute(.74); world(); for (int i = 0; i < 26; i++) { double a = R.in(.35, 2.8), l = R.in(4, 20); ball(at(150 + cos(a) * l, 19 - sin(a) * l * .8, 34), R.in(.5, 1.5), hex(0xffe2a0), PLASTIC, 10); }
        balloon(24, 332, 30, 27, black, 10); balloon(62, 353, 44, 19, GOLDC, -8, GOLD); balloon(10, 290, 18, 17, champ, 14); balloon(41, 303, 52, 11, GOLDC, 0, GOLD); balloon(94, 371, 26, 15, champ, -14); balloon(31, 372, 56, 14, champ, 8); balloon(83, 336, 20, 8, black, -10);
        balloon(277, 330, 30, 27, GOLDC, -10, GOLD); balloon(239, 354, 44, 19, black, 8); balloon(292, 288, 18, 17, black, -14); balloon(259, 301, 52, 11, champ, 0); balloon(207, 371, 26, 15, GOLDC, 14, GOLD); balloon(270, 372, 56, 14, champ, -8); balloon(217, 337, 20, 8, champ, 10);
        curl(at(8, -4, 12), at(40, 98, 16), 5, 5, 4, GOLDC, FOIL, 6); curl(at(292, -4, 12), at(262, 94, 16), 5, 5, 4, GOLDC, FOIL, -6); curl(at(38, -4, 8), at(60, 46, 12), 3, 3.6, 3, GOLDP, FOIL, 3); curl(at(262, -4, 8), at(241, 42, 12), 3, 3.6, 3, GOLDP, FOIL, -3);
        confetti(90, {3, 3, 297, 372}, {{100, 0, 200, 124}, {24, 126, 276, 306}, {104, 296, 196, 318}, {0, 268, 108, 375}, {194, 268, 300, 375}}, g, 2.1);
    } else if (s == "unicorn-dream") {
        bright({.98, .92, .99}, {.44, .34, .46}); darkC = {.07, .02, .09}; const vector<V> pastel{hex(0xff9ec4), hex(0xffd27a), hex(0x8fdcc4), hex(0x8ec5ff), hex(0xc3a0ff)};
        halos.push_back({58, 338, 58, 9, {.08, .02, .10}, .32, false}); halos.push_back({244, 338, 62, 9, {.08, .02, .10}, .3, false});
        place(243, 336, 22, 1); rainbow(43, 7, {hex(0xff8f9f), hex(0xffbd7a), hex(0xffe08a), hex(0x96deb4), hex(0x8cc4ff)}); place(206, 334, 40, .80); cloud(1, CLOUD_B, WHITE); place(279, 334, 40, .86); cloud(1, CLOUD_B, WHITE);
        place(56, 337, 50, 1.0, 7, -20); unicorn(hex(0xfff7f5), hex(0xf7a8c8), pastel); world();
        place(150, 140, 46, 1, 16); crown(17, 15, hex(0xff5f98), hex(0x6fb8ff));
        place(28, 30, 12, .66); cloud(1, CLOUD_B, WHITE); place(276, 34, 12, .74); cloud(1, CLOUD_B, WHITE); place(268, 212, 12, .5); cloud(1, CLOUD_B, WHITE);
        for (auto& q : vector<array<double, 5>>{{52, 128, 8, 14, 0}, {250, 132, 9, -12, 1}, {36, 176, 5.5, -10, 4}, {272, 174, 6, 14, 2}, {66, 204, 5, 8, 1}, {240, 238, 5, -8, 0}, {14, 96, 5, 10, 3}, {288, 92, 5, -10, 4}, {150, 330, 6, 6, 1}}) star(q[0], q[1], 14, q[2], pastel[(int)q[4]], q[3], CLAY);
        confetti(26, {6, 8, 294, 330}, {{20, 16, 280, 108}, {78, 100, 222, 258}, {0, 216, 122, 340}, {186, 270, 300, 340}, {0, 10, 48, 44}, {250, 10, 300, 48}}, pastel, 1.7, PLASTIC);
    } else if (s == "golden-laurel") {
        night(); bright({1.0, .88, .68}, {.32, .23, .13}); const V black = hex(0x1b140b), champ = hex(0xf0d9b0); const vector<V> g{GOLDC, GOLDP, hex(0xd99a35), champ};
        halos.push_back({150, 104, 120, 110, {1.5, .60, .17}, .26, false}); for (auto& b : vector<array<double, 4>>{{90, 30, 15, .05}, {214, 40, 20, .045}, {60, 150, 16, .05}, {244, 158, 13, .05}}) halos.push_back({b[0], b[1], b[2], b[2], {1.7, .82, .30}, b[3], true});
        for (int sg : {-1, 1}) { auto P = [=](double t) { double a = (-90 + sg * (8 + t * 148)) * M_PI / 180; return at(150 + cos(a) * 68, 104 - sin(a) * 68, 16); }; vector<V> c; for (int i = 0; i <= 20; i++) c.push_back(P(i / 20.0)); rope(c, [](double t) { return 1.15 - .7 * t; }, flat(GOLDC), GOLD, 80, 10);
            for (int i = 0; i < 15; i++) { double t = .03 + i / 15.0 * .95; V p = P(t), d = norm(P(min(1.05, t + .02)) - P(t - .02)), n = norm(V{p.x - 150, p.y - (CH - 104), 0}); double L = 21 - 6 * t; for (int q : {-1, 1}) leaf(p, d + n * (q * .72) + V{0, 0, .3}, V{R.in(-.3, .3), R.in(-.3, .3), 1}, L * (q < 0 ? .82 : 1), .36, .55, i % 3 ? GOLDC : GOLDP, GOLDP, GOLD); if (i % 3 == 1) ball(p + n * 7 + V{0, 0, 5}, 1.9, champ, LATEX, 16); } leaf(P(.99), P(1) - P(.96), {.1, .1, 1}, 14, .36, .4, GOLDP, GOLDP, GOLD); }
        place(150, 173, 24, 1, 0); bow(20, GOLDC, SATIN); world(); star(150, 24, 18, 9.5, GOLDC, 0);
        balloon(20, 22, 24, 23, black, 10); balloon(54, 8, 14, 15, GOLDC, -10, GOLD); balloon(8, 62, 34, 16, champ, 12); balloon(39, 47, 44, 11, GOLDC, 4, GOLD); balloon(28, 84, 24, 8.5, black, 8);
        balloon(280, 22, 24, 23, GOLDC, -10, GOLD); balloon(246, 8, 14, 15, champ, 10); balloon(292, 62, 34, 16, black, -12); balloon(261, 47, 44, 11, champ, -4); balloon(272, 84, 24, 8.5, GOLDC, -8, GOLD);
        curl(at(3, 380, 10), at(34, 312, 14), 3.4, 4.4, 3.6, GOLDC, FOIL, 4); curl(at(297, 380, 10), at(266, 312, 14), 3.4, 4.4, 3.6, GOLDC, FOIL, -4); curl(at(30, 380, 10), at(64, 350, 12), 2.2, 3.4, 3, GOLDP, FOIL, 2); curl(at(270, 380, 10), at(236, 350, 12), 2.2, 3.4, 3, GOLDP, FOIL, -2);
        confetti(100, {3, 90, 297, 372}, {{62, 16, 238, 192}, {18, 192, 282, 344}, {0, 306, 68, 375}, {232, 306, 300, 375}}, g, 2.0);
    } else if (s == "bestie-hearts") {
        bright({.97, .94, .90}, {.42, .34, .30}); darkC = {.09, .03, .01}; const V teal = hex(0x28b8a8), yel = hex(0xffc02e);
        heart(37, 170, 26, 27, hex(0xf2405e), 12, FOIL, 12); heart(20, 218, 38, 15, yel, -8, FOIL, 10); heart(62, 212, 44, 11, teal, 10, FOIL); star(266, 160, 24, 25, yel, -14, FOIL, -14); heart(278, 208, 36, 17, teal, -12, FOIL, -12); star(240, 200, 44, 11, hex(0xf2405e), 12, FOIL);
        for (auto& q : vector<array<double, 5>>{{35, 197, 44, 300, 26}, {21, 233, 44, 300, 38}, {63, 223, 44, 300, 42}, {262, 184, 256, 300, 24}, {274, 225, 256, 300, 36}, {241, 210, 256, 300, 42}}) { V a = at(q[0], q[1], q[4]), b = at(q[2], q[3], 18); rope({a, mix(a, b, .35) + V{3, 0, 0}, mix(a, b, .7) + V{-2.5, 0, 0}, b}, .3, WHITE, SATIN, 36, 6); }
        place(80, 146, 50, 1, 8, 0, 24); hat(12.5, 32, hex(0xff5a5f), hex(0xfff0c8), yel); 
        halos.push_back({36, 364, 38, 8, {.09, .03, .01}, .3, false}); halos.push_back({262, 364, 44, 8, {.09, .03, .01}, .3, false});
        place(25, 364, 30, 1.42, 15); cupcake(1, coral, hex(0xfff0dc), sugar, hex(0xe0213f)); place(60, 368, 52, 1.22, 15); cupcake(1, teal, hex(0xffb3cd), sugar, yel);
        place(270, 346, 30, 1.72, 64, 0, -10); donut(1, hex(0xff7fae), sugar); place(233, 360, 50, 1.34, 56, 0, 12); donut(1, hex(0x7a4a32), sugar); world();
        confetti(44, {4, 6, 296, 370}, {{36, 22, 264, 126}, {76, 118, 224, 294}, {60, 292, 240, 346}, {0, 138, 78, 300}, {222, 130, 300, 300}, {0, 316, 78, 375}, {216, 328, 300, 375}}, {coral, teal, yel, violet}, 2.5, PLASTIC);
    } else if (s == "toy-blocks") {
        bright({.96, .94, .90}, {.40, .35, .29}); darkC = {.06, .03, .012}; const vector<V> k{hex(0xef3f64), hex(0xffc13a), hex(0x0fae83), hex(0xf5802c), hex(0x3560e0), hex(0x7b4fd0)}; const int order[] = {0, 1, 2, 3, 4, 5, 0, 2, 1, 3, 4, 0, 1, 2};
        auto cube = [&](double cx, double cy, double w, double h, int i) { place(cx, cy, 30, 1); double g = R.in(0, 40); block({0, 0, 0}, {w / 2 - .9, h / 2 - .9, 26}, 3.4, [=](double x, double y) { double q = sin((y * 9 + g) * 1.3 + sin(x * 2.2 + g) * 1.4) * .5 + sin((y * 31 + g * 3) + sin(x * 3 + g) * 2) * .22; return mix(hex(0xf0c993), hex(0xd9a565), .5 + .5 * q); }, SATIN); block({0, 0, 25.6}, {w / 2 - 5.4, h / 2 - 5.4, 1.9}, 1.5, flat(k[i]), PLASTIC); double a = w / 2 - 6.4, b = h / 2 - 6.4; sheet(40, 40, [=](double u, double v) { double x = 2 * u - 1, y = 2 * v - 1; return V{x * a, y * b, 27.4 + 4.6 * pow((1 - pow(x, 4)) * (1 - pow(y, 4)), .8)}; }, flat(k[i]), PLASTIC); };
        for (int i = 0; i < 10; i++) cube(38 + (i % 5) * 56, 67 + (i / 5) * 68, 56, 68, order[i]); for (int i = 0; i < 4; i++) cube(45 + i * 70, 212, 70, 78, order[10 + i]); world();
        balloon(255, 202, 74, 17, hex(0xffc13a), 5); { V a = at(253, 225, 74); rope({a, a + V{2, -7, 0}, a + V{-1.5, -14, 0}, a + V{.5, -22, 0}}, .4, WHITE, SATIN, 30, 8); }
        confetti(26, {4, 4, 296, 371}, {{8, 30, 292, 262}, {20, 262, 280, 366}, {80, 4, 290, 28}}, k, 2.4, PLASTIC);
    }
}
