// Averaging the weights: iterates circle on the walls of a valley, so the loss at their mean is lower than at any of them.
#include "mf.hpp"
#include <random>
using namespace mf;
float loss(float x, float y) { return 0.36f * x * x + 0.46f * y * y + 0.08f * x * x * y; }

int main() {
  Scene s(116, 82, -58, 42);
  float R = 1.7f;
  auto top = isolines([](V p) { return ramp(BLUES, 0.02f + 0.36f * p.z); }, [](V p) { return loss(p.x, p.y); }, {0.15f, 0.45f, 0.9f, 1.5f}, 0.013f, hex(0x3f72bd));
  s.add(solid_under(loss, {-R, -R}, {R, R}, -0.3f), {.paint = surface_and_wall(loss, top)});

  // Real iterates of gradient descent with noise of fixed length. Every 19th one is drawn.
  std::mt19937 g(4); std::uniform_real_distribution<float> angle(0, 2 * PI); std::vector<V> it; V w{1, 0.8f}, mean; int N = 0;
  for (int t = 0; t < 400; t++) {
    float a = angle(g), gx = 0.72f * w.x + 0.16f * w.x * w.y, gy = 0.92f * w.y + 0.08f * w.x * w.x;
    w.x -= 0.75f * (gx + 1.35f * std::cos(a)); w.y -= 0.75f * (gy + 1.35f * std::sin(a));
    if (t >= 40) { mean = mean + w; N++; if (t % 28 == 0) it.push_back({w.x, w.y, loss(w.x, w.y)}); }
  }
  mean = mean / N; mean.z = loss(mean.x, mean.y); float sum = 0; for (V p : it) sum += p.z / it.size();
  V avg{mean.x, mean.y, sum};                                  // the mean of the losses hangs above the loss of the mean
  for (V p : it) {
    s.add(sphere(p + V{0, 0, 0.06f}, 0.062f), {.color = ORANGE});
    s.add(tube({p + V{0, 0, 0.06f}, avg}, 0.008f), {.color = ORANGE, .outline = 0, .shadow = false});
  }
  s.add(sphere(avg, 0.062f), {.color = ORANGE});
  s.add(arrow(avg - V{0, 0, 0.06f}, mean + V{0, 0, 0.16f}, 0.02f), {.color = INK, .outline = 0});
  s.add(sphere(mean + V{0, 0, 0.07f}, 0.09f), {.color = VIOLET});
  V high = it[0]; for (V p : it) if (dot(p, s.right()) > dot(high, s.right())) high = p;
  s.mark("iterate", high + V{0, 0, 0.06f} + s.eye() * 0.065f); s.mark("avg", avg + s.eye() * 0.07f); s.mark("mean", mean + V{0, 0, 0.07f} + s.eye() * 0.1f);
  std::printf("%zu iterates, mean loss %.2f, loss of the mean %.3f\n", it.size(), sum, mean.z);
  s.render("valley");
}
