// Three valleys of the same depth and one step size. Across: the weight. Along the pipe: time. Each rod is one step of gradient descent, computed.
#include "mf.hpp"
using namespace mf;
int main() {
    Scene s(116, 52, -90, 40); s.ground = false; const float H = 1.15f, L = 3.9f, c = 1.32f; int k = 0, T = 9; const V col[] = {RED, GOLD, GREEN};
    for (float a : {2.7f, 2.0f, 1.45f}) {                                       // step size times curvature: above 2, exactly 2, below 2
        const float w = c * std::sqrt(2 / a), x0 = (float[]){.07f, .6f, .95f}[k], cx = (k - 1) * 3.45f;   // half width at height H
        auto P = [=](float x, float t) { return V{cx + w * x, L * t, H * x * x}; };
        s.add(surface([&](float u, float v) { return P(-1 + 2 * u, v); }, 90, 60, .05f), {.color = hex(0xc4dbf5), .gloss = .03f});
        std::vector<V> p; float x = x0; for (int t = 0; t <= T; ++t) { p.push_back(P(x, .03f + .94f * t / T) + V{0, 0, .05f}); if (std::fabs(x) > 1) break; x *= 1 - a; }
        for (size_t i = 0; i + 1 < p.size(); ++i) s.add(cyl(p[i], p[i + 1], .034f), {.color = col[k], .outline = .12f});
        for (V q : p) s.add(sphere(q, .075f), {.color = col[k], .outline = .12f});
        s.mark("end" + std::to_string(k), p.back()); s.mark("top" + std::to_string(k), P(0, 1) + V{0, 0, H}); s.mark("foot" + std::to_string(k), P(0, 0)); ++k;
    }
    s.render("pipes");
}
