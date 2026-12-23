// A tray with two holes of the same depth. Each marble is one run, where it was before and after the shaking.
#include "mf.hpp"
using namespace mf;
int main() {
    const float S1 = .4f, S2 = .66f, D = 1.9f, H = .52f; auto h = [=](float x, float y) { return H * std::min(1.9f, std::min((x * x + y * y) / (2 * S1 * S1), ((x - D) * (x - D) + y * y) / (2 * S2 * S2))); };
    for (std::string name : {"before", "after"}) {
        Table m = load(name); Scene s(58, 44, -76, 46); s.ground = false; const V lo{-1.0f, -1.5f, 0}, hi{3.4f, 1.5f, 0};
        s.add(solid_under(h, lo, hi, -.3f, 420), {.color = hex(0xd2e3f8), .gloss = .03f});
        for (int i = 0; i < m.rows; ++i) s.add(sphere({m(i, 0), m(i, 1), h(m(i, 0), m(i, 1)) + .05f}, .062f, 20), {.color = GOLD, .outline = .1f});
        s.mark("narrow", {0, -1.5f, -.3f}); s.mark("wide", {D, -1.5f, -.3f}); s.render(name);
    }
}
