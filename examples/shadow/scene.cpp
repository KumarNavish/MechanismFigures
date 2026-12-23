// Three measurements, so the noise is an arrow in space. A model with 1, 2 or 3 parameters can move along a line, a floor or everywhere: it takes in the shadow of the noise.
#include "mf.hpp"
using namespace mf;
int main() {
    const V y = V{.62f, .5f, .68f} * .95f, o{0, 0, 0};
    for (int p : {1, 2, 3}) {
        Scene s(39, 46, -62, 24); s.ground = false; s.frame_box({-.28f, -.38f, -.02f}, {.98f, .98f, .92f}); const V up{0, 0, .02f}, c{.35f, .3f, 0}, z{1.26f, 1.36f, 0};
        if (p == 1) s.add(cyl({-.3f, 0, 0}, {1.0f, 0, 0}, .026f), {.color = hex(0x9cc0ea)}); else s.add(box(c + V{0, 0, -.02f}, z + V{0, 0, .04f}), {.color = hex(0xbcd6f2), .gloss = 0});
        if (p == 3) s.add(box(c + V{0, 0, .475f}, z + V{0, 0, .92f}), {.color = BLUE, .opacity = .10f});
        const V f = p == 1 ? V{y.x, 0, 0} : p == 2 ? V{y.x, y.y, 0} : y; if (p < 3) { s.add(cyl(o + up, y, .02f), {.color = INK, .outline = 0}); for (int i = 0; i < 11; ++i) s.add(cyl(lerp(f, y, i / 11.f), lerp(f, y, (i + .5f) / 11.f), .007f), {.color = INK, .unlit = true, .outline = 0}); }
        s.add(cyl(o + up, f + (p < 3 ? up : o), .042f), {.color = RED}); s.add(sphere(y, .06f), {.color = GOLD}); s.mark("noise", (o + y) * .5f); s.mark("shadow", (o + f) * .5f); s.mark("data", y); s.render("p" + std::to_string(p));
    }
}
