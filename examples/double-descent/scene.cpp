// Two training points, a_i . w = y_i, in the space of the weights. One, two, three features: one axis more each time.
// a_1 = (1, .3, -1), a_2 = (1, .7, .8). Without noise y = 1.2 for both; noise -.6 and +.6 gives .6 and 1.8.
// All positions are solved here from these numbers. Same camera and scale in the three scenes.
#include "mf.hpp"
using namespace mf;
const V A1{1, .3f, -1.f}, A2{1, .7f, .8f}; const float Y1 = .6f, Y2 = 1.8f, Y0 = 1.2f;
const float LO = -1.f, HI = 4.2f, TOP = 1.2f;                      // extent of w2 and w3 drawn
V on(V a, float y, float p, float q) { return {y - a.y * p - a.z * q, p, q}; }
V cross2(float y1, float y2) { float w2 = (y2 - y1) / (A2.y - A1.y); return {y1 - A1.y * w2, w2, 0}; }

Scene stage(float w, float h) {
  Scene s(w, h, -62, 32); s.camera({.42f, 1.7f, .3f}, 8.2f); s.ground = false; return s; }
void axis(Scene &s, V a, V b, const char *n) { s.add(arrow(a, b, .025f, .2f), {.color = INK, .outline = 0}); s.mark(n, b); }
void floor_(Scene &s) { s.add(box({.4f, (LO + HI) / 2, -.09f}, {3.9f, HI - LO, .06f}), {.color = QUIET, .outline = .1f, .gloss = 0}); }
void line(Scene &s, V a, float y, V col, float r) { s.add(tube({on(a, y, LO, 0), on(a, y, HI, 0)}, r), {.color = col, .outline = 0}); }
void dashed(Scene &s, V a, float y, V col) { for (float p = LO; p < HI - .1f; p += .32f) s.add(tube({on(a, y, p, 0), on(a, y, p + .19f, 0)}, .028f), {.color = col, .outline = 0}); }

int main() {
  const V O{0, 0, 0}, W2 = cross2(Y1, Y2), W0 = cross2(Y0, Y0);
  V d = norm(cross(A1, A2)); if (d.z < 0) d = d * -1.f; V W3 = W2 - d * dot(W2, d);   // nearest point of the solution line
  std::printf("norms: p=1 %.3f  p=2 %.3f  p=3 %.3f   slide %.3f\n", (Y1 + Y2) / 2, len(W2), len(W3), len(W2 - W0));
  { Scene s = stage(30, 50); s.camera({1.15f, 0, .1f}, 8.2f); axis(s, {-.7f, 0, 0}, {3.f, 0, 0}, "w1");
    s.add(sphere({Y1, 0, 0}, .15f), {.color = BLUE}); s.add(sphere({Y2, 0, 0}, .15f), {.color = ORANGE});
    s.add(sphere(O, .1f), {.color = INK}); s.add(sphere({Y0, 0, 0}, .15f), {.color = VIOLET});
    s.mark("o", O + s.eye() * .11f); s.mark("one", V{Y1, 0, 0} + s.eye() * .16f); s.mark("two", V{Y2, 0, 0} + s.eye() * .16f); s.mark("fit", V{Y0, 0, 0} + s.eye() * .16f); s.render("p1"); }
  { Scene s = stage(50, 50); floor_(s); axis(s, {-1.7f, 0, 0}, {3.f, 0, 0}, "w1"); axis(s, {0, LO, 0}, {0, 4.7f, 0}, "w2");
    dashed(s, A1, Y0, SKY); dashed(s, A2, Y0, PEACH); line(s, A1, Y1, BLUE, .05f); line(s, A2, Y2, ORANGE, .05f);
    s.add(arrow(O, W2 - norm(W2) * .13f, .06f, .32f), {.color = RED, .outline = 0});
    s.add(sphere(W2, .16f), {.color = RED}); s.add(sphere(W0, .12f), {.color = WHITE}); s.add(sphere(O, .1f), {.color = INK});
    s.mark("o", O + s.eye() * .11f); s.mark("far", W2 + s.eye() * .17f); s.mark("clean", W0 + s.eye() * .13f); s.mark("l1", on(A1, Y1, -.8f, 0) + s.eye() * .06f); s.mark("l2", on(A2, Y2, -.8f, 0) + s.eye() * .06f); s.mark("mid", W2 * .5f); s.render("p2"); }
  { Scene s = stage(52, 50); floor_(s); axis(s, {-1.7f, 0, 0}, {3.f, 0, 0}, "w1"); axis(s, {0, LO, 0}, {0, 4.7f, 0}, "w2"); axis(s, O, {0, 0, 1.7f}, "w3");
    for (int i = 0; i < 2; i++) { V a = i ? A2 : A1, c = i ? ORANGE : BLUE; float y = i ? Y2 : Y1;
      s.add(surface([=](float u, float v) { return on(a, y, LO + (HI - LO) * u, TOP * v); }, 2, 2, .02f), {.color = c, .opacity = .22f});
      line(s, a, y, c, .05f); }
    float t1 = (LO - W2.y) / d.y; s.add(tube({W2, W2 + d * t1}, .085f), {.color = INK, .outline = 0});
    s.add(arrow(O, W3 - norm(W3) * .13f, .06f, .32f), {.color = GREEN, .outline = 0});
    s.add(sphere(W2, .16f), {.color = RED}); s.add(sphere(W3, .17f), {.color = GREEN}); s.add(sphere(O, .1f), {.color = INK});
    s.mark("far", W2 + s.eye() * .17f); s.mark("near", W3 + s.eye() * .18f); s.mark("end", W2 + d * t1); s.mark("o", O + s.eye() * .11f);
    s.mark("pl1", on(A1, Y1, 3.9f, 1.45f)); s.mark("pl2", on(A2, Y2, 3.2f, 1.45f)); s.render("p3"); }
}
