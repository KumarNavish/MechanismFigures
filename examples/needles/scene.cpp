// Height: how strongly the model says "red". The truth is blue everywhere; a few examples have the wrong label (gold, on top) and the model has learned every one. Orange: here it answers wrongly.
#include "mf.hpp"
using namespace mf;
int main() {
    Table pts = load("pts"); const float R = 1.0f;
    for (std::string name : {"fat", "thin"}) {
        Table z = load(name); auto h = [&](float x, float y) { return .75f * z.at((x + R) / (2 * R), (y + R) / (2 * R)); };
        Scene s(58, 46, -62, 30); s.ground = false; s.frame_box({-R, -R, -.2f}, {R, R, .85f}); auto paint = [&](V p) { return h(p.x, p.y) > .375f ? hex(0xee7b1f) : hex(0xd6e6f8); };
        s.add(solid_under(h, {-R, -R}, {R, R}, -.28f, 520), {.paint = surface_and_wall(h, paint, hex(0xbcd3f0)), .outline = .1f, .gloss = .02f});
        for (int i = 0; i < pts.rows; ++i) { bool w = pts(i, 2) > .5f; s.add(sphere({pts(i, 0), pts(i, 1), .75f * pts(i, 2) + .01f}, w ? .05f : .022f), {.color = w ? GOLD : BLUE, .outline = w ? .12f : 0}); } int a = 0, b = 0; for (int i = 0; i < pts.rows; ++i) if (pts(i, 2) > .5f) { if (pts(i, 1) - .5f * pts(i, 0) > pts(a, 1) - .5f * pts(a, 0) || pts(a, 2) < .5f) a = i; if (pts(i, 0) + pts(i, 1) > pts(b, 0) + pts(b, 1) || pts(b, 2) < .5f) b = i; }
        s.mark("wrong", {pts(a, 0), pts(a, 1), .8f}); s.mark("side", {pts(b, 0), pts(b, 1), .6f}); s.render(name);
    }
}
