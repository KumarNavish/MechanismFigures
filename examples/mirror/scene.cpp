// The plane holds everything the model can say, the truth among it. The fit is the point of the plane nearest to the noisy data.
#include "mf.hpp"
using namespace mf;
int main() {
    Scene s(78, 52, -64, 21); s.ground = false; s.camera({.05f, 0, .55f}, 20.5f);
    const V truth{-.85f, .1f, .03f}, y{.75f, -.35f, 1.35f}, fit{y.x, y.y, .03f}, back = norm(truth - fit); const float r = .034f, q = .17f;
    s.add(box({0, 0, -.02f}, {3.0f, 2.3f, .05f}), {.color = CONTEXT, .gloss = 0});
    s.add(cyl(truth, y, r * .55f), {.color = INK, .outline = 0}); s.add(cyl(truth, fit, r), {.color = RED}); s.add(cyl(fit, y, r), {.color = BLUE});
    s.add(tube({fit + back * q, fit + back * q + V{0, 0, q}, fit + V{0, 0, q}}, .008f), {.color = INK, .unlit = true, .outline = 0});
    for (auto [p, c] : {std::pair{truth, INK}, {y, GOLD}, {fit, WHITE}}) s.add(sphere(p, .085f), {.color = c});
    s.mark("truth", truth); s.mark("data", y); s.mark("fit", fit); s.mark("all", (truth + y) * .5f); s.mark("left", (fit + y) * .5f); s.mark("added", (truth + fit) * .5f); s.render("scene");
}
