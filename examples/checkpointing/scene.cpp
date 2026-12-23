// Backpropagation needs the input a_i of every layer i, last layer first. Time runs right, layers run into the page.
// Each beam is one stored activation, from the step that makes it to the step that uses it. The skyline counts the beams.
#include "mf.hpp"
using namespace mf;

const int N = 16; const float DY = 0.74f, DZ = 0.62f, BACK = N * DY + 1.1f;
struct Beam { int layer; float from, to; bool again; };

void draw(const char *name, const std::vector<Beam> &beams, const std::vector<V> &path, int steps) {
  Scene s(124, 46, -90, 40); s.camera({22, 6.2f, 4.1f}, 2.62f);
  s.add(box({22, 7.5f * DY, -0.15f}, {44.6f, 16.6f * DY, 0.3f}), {.color = QUIET, .outline = 0.1f, .gloss = 0});
  for (auto &b : beams) s.add(box({(b.from + b.to) / 2, b.layer * DY, 0.2f}, {b.to - b.from, 0.44f, 0.34f}), {.color = b.again ? ORANGE : BLUE, .outline = 0.08f});
  float top = 0, right = 0;
  for (int t = 0; t < steps; t++) { int n = 0; for (bool again : {false, true}) for (auto &b : beams) if (b.again == again && b.from <= t && b.to > t) {
      s.add(box({t + 0.5f, BACK, (n + 0.5f) * DZ}, {0.92f, 0.92f, DZ * 0.8f}), {.color = again ? ORANGE : BLUE, .outline = 0.06f}); n++; }
    if (n * DZ > top) top = n * DZ, right = t + 1; }
  s.add(tube(path, 0.11f), {.color = INK, .outline = 0});
  s.mark("peak", {right, BACK, top}); s.mark("path", lerp(path[0], path[1], 0.45f)); s.mark("kept", {beams[2].from + 14, beams[2].layer * DY, 0.4f});
  for (auto &b : beams) if (b.again) { s.mark("again", {b.to - 0.4f, b.layer * DY, 0.4f}); break; }
  s.mark("turn", path[1]); s.mark("first", {-0.4f, 0, 0}); s.mark("last", {-0.4f, 15 * DY, 0}); s.mark("sky", {0, BACK, 1.2f}); s.mark("end", {float(steps), 0, 0.4f}); s.mark("redo", path.size() > 3 ? lerp(path[2], path[3], 0.5f) : path[2]);
  s.render(name);
}

int main() {
  std::vector<Beam> all, few; std::vector<V> p, q; auto at = [](float t, float layer) { return V{t, layer * DY, 0.55f}; };
  for (int i = 0; i < N; i++) all.push_back({i, float(i), float(2 * N - i), false});
  p = {at(0, 0), at(16, 15.5f), at(32, -0.5f)}; draw("all", all, p, 32);
  // Keep every fourth input. Before each group of four goes backward, run three of its layers again.
  q = {at(0, 0), at(16, 15.5f)}; float t = 16;
  for (int g = 12; g >= 0; g -= 4) {
    few.push_back({g, float(g), t + 7, false});
    for (int j = 1; j < 4; j++) few.push_back({g + j, t + j, t + 7 - j, true});
    q.push_back(at(t, g - 0.5f)); q.push_back(at(t + 3, g + 3.3f)); q.push_back(at(t + 7, g - 0.5f)); t += 7;
  }
  std::stable_sort(few.begin(), few.end(), [](const Beam &a, const Beam &b) { return a.again < b.again; });
  draw("few", few, q, 44);
}
