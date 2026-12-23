// A layer folds the sheet of inputs. After the fold, one straight cut does the work of two.
#include "mf.hpp"
using namespace mf;
int main() {
  const V UP{0, 0, 1}, AXIS{0, -1, 0}; float angle[3] = {0, 100, 174}; const char *name[3] = {"flat", "turning", "folded"};
  for (int k = 0; k < 3; k++) {
    Scene s(60, 56, -62, 34); s.camera({-0.05f, 0, 0.32f}, 17.0f); s.floor_z = -0.12f; float a = angle[k];
    for (int half = 0; half < 2; half++) {                                        // the right half turns about the crease x = 0
      auto fold = [=](V p) { return half ? rot(p, AXIS, a) : p; }; auto unfold = [=](V p) { return half ? rot(p, AXIS, -a) : p; };
      Paint grid = gridlines([](V) { return QUIET; }, 0.25f, 0.012f, hex(0x9dbce4));
      s.add(surface([=](float u, float v) { return fold({half ? u : u - 1, 2 * v - 1, 0.012f}); }, 8, 8, 0.024f), {.paint = [=](V p) { return grid(unfold(p)); }, .gloss = 0});
      for (int i = 0; i < 4; i++) for (int j = 0; j < 8; j++) {                    // the points travel with the sheet
        V p{(half ? 0.125f : -0.875f) + 0.25f * i, -0.875f + 0.25f * j, 0};
        s.add(sphere(fold(p), 0.062f, 28), {.color = std::fabs(p.x) > 0.5f ? ORANGE : BLUE, .outline = 0.14f}); }
    }
    auto knife = [&](float x) { s.add(box({x, 0, 0.09f}, {0.014f, 2.3f, 0.16f}), {.color = VIOLET, .opacity = 0.4f}); };
    if (k != 1) knife(-0.5f); if (k == 0) knife(0.5f);
    if (k == 1) { std::vector<V> c; for (int i = 0; i <= 40; i++) c.push_back(rot({1.12f, 0, 0}, AXIS, 8 + i * 2.1f) + V{0, 0, 0}); s.add(arrow(c, 0.022f), {.color = INK, .outline = 0}); }
    s.mark("crease", {0, -1, 0.012f}); s.mark("cut", {-0.5f, -1.15f, 0.1f}); s.mark("cut2", {0.5f, -1.15f, 0.1f});
    s.render(name[k]);
  }
}
