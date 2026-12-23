// One solid, three shadows: a single projection does not identify the object.
#include "mf.hpp"
using namespace mf;
int main() {
  Scene s(110, 92, -48, 24);
  // Inside the cylinder (circle from above), the box (square from the front) and the wedge (triangle from the side).
  auto body = [](V p) { float cyl = std::sqrt(p.x * p.x + p.y * p.y) - 1, tall = std::fabs(p.z) - 1, wedge = (2 * std::fabs(p.y) + p.z - 1) / std::sqrt(5.f); return std::max({cyl, tall, wedge}); };
  s.ground = false; float D = 2.35f;
  s.add(sdf(body, {-1.1f, -1.1f, -1.1f}, {1.1f, 1.1f, 1.1f}, 150), {.color = ORANGE});
  // Each wall is painted with the exact projection of the solid.
  auto wall = [&](V c, V size, std::function<bool(V)> in) { s.add(box(c, size), {.paint = [=](V p) { return in(p) ? hex(0x3d78d6) : QUIET; }, .gloss = 0}); };
  wall({0, 0, -D - 0.04f}, {4.1f, 4.1f, 0.08f}, [](V p) { return p.x * p.x + p.y * p.y < 1; });
  wall({0, D + 0.04f, -0.3f}, {4.1f, 0.08f, 4.1f}, [](V p) { return std::fabs(p.x) < 1 && std::fabs(p.z) < 1; });
  wall({-D - 0.04f, 0, -0.3f}, {0.08f, 4.1f, 4.1f}, [](V p) { return std::fabs(p.z) < 1 && 2 * std::fabs(p.y) + p.z < 1; });
  for (V d : {V{0, 0, -1}, V{0, 1, 0}, V{-1, 0, 0}}) s.add(arrow(d * 1.25f, d * (D - 0.1f), 0.028f), {.color = INK, .outline = 0});
  s.mark("circle", {0.6f, -0.6f, -D}); s.mark("square", {0.9f, D, 0.85f}); s.mark("triangle", {-D, -0.55f, -0.5f}); s.mark("solid", {0.55f, -0.1f, 0.75f});
  s.render("shadows");
}
