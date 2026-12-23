// "none" "sqrt" "full": softmax weights of three keys are a point in a triangle. Height = trace of diag(w) - w w^T = 1 - |w|^2.
#include "mf.hpp"
#include <fstream>
#include <sstream>
using namespace mf;
const V KEY[3] = {BLUE, ORANGE, VIOLET};
std::vector<std::vector<float>> csv(const std::string &f) {
  std::ifstream in("../" + f); std::string l, c; std::vector<std::vector<float>> r;
  while (std::getline(in, l)) { std::stringstream s(l); r.emplace_back(); while (std::getline(s, c, ',')) r.back().push_back(std::stof(c)); }
  return r;
}

const float Z = 1.35f;
V corner(int k) { float a = (-90 + 120 * k) * 3.14159265f / 180; return {std::cos(a), std::sin(a), 0}; }
V place(float a, float b, float c) { V p = corner(0) * a + corner(1) * b + corner(2) * c; p.z = Z * (1 - a * a - b * b - c * c); return p; }

void vault(const char *name) {
  auto W = csv(std::string("w_") + name + ".csv");
  Scene s(47, 43, -90, 42); s.floor_z = -0.08f; s.frame_box({-1.0f, -1.08f, 0}, {1.0f, 0.55f, 0.98f});
  auto f = [](float u, float v) { return place(1 - u, u * (1 - v), u * v); };
  std::vector<std::array<float, 2>> tri; for (int k = 0; k < 3; k++) tri.push_back({1.12f * corner(k).x, 1.12f * corner(k).y});
  s.add(extrude(tri, -0.07f, -0.02f), {.color = QUIET, .outline = 0.12f, .gloss = 0});
  Paint paint = [](V p) { return lerp(ROSE, WHITE, std::min(1.f, p.z / Z / 0.5f)); };
  paint = isolines(paint, [](V p) { return p.z / Z; }, {0.2f, 0.4f, 0.6f}, 0.012f, hex(0x7f98c8));
  s.add(surface(f, 90, 90, 0.02f), {.paint = paint, .outline = 0.2f, .gloss = 0});
  // Ten or more queries within 0.06 of each other become one ball, volume = number of queries. Colour is the key that leads.
  struct Ball { std::vector<float> w; int n; std::array<int, 3> lead; }; std::vector<Ball> B;
  for (auto &w : W) { int l = int(std::max_element(w.begin(), w.end()) - w.begin()); bool ok = false;
    for (auto &b : B) { float d = 0; for (int i = 0; i < 3; i++) d += (b.w[i] - w[i]) * (b.w[i] - w[i]); if (d < 0.0036f) { b.n++; b.lead[l]++; ok = true; break; } }
    if (!ok) { B.push_back({w, 1, {0, 0, 0}}); B.back().lead[l]++; } }
  std::vector<Ball> all; for (auto &b : B) if (b.n >= 10) all.push_back(b);
  for (auto &w : W) { bool in = false; for (auto &b : all) { float d = 0; for (int i = 0; i < 3; i++) d += (b.w[i] - w[i]) * (b.w[i] - w[i]); in |= d < 0.0036f; }
    if (!in) { all.push_back({w, 1, {0, 0, 0}}); all.back().lead[int(std::max_element(w.begin(), w.end()) - w.begin())]++; } }
  for (auto &b : all) {
    float r = 0.036f * std::cbrt(float(b.n)); V p = place(b.w[0], b.w[1], b.w[2]);
    int l = int(std::max_element(b.lead.begin(), b.lead.end()) - b.lead.begin());
    if (b.n > 150) { V c = p; s.add(sphere(p, r), {.paint = [c](V q) { int m = 0; for (int k = 1; k < 3; k++) if (dot(q - c, corner(k)) > dot(q - c, corner(m))) m = k; return KEY[m]; }}); s.mark("all", p); }
    else s.add(sphere(p, r), {.color = KEY[l], .outline = b.n > 9 ? 0.2f : 0.1f});
    if (b.n > 9) printf("%s ball of %d at %.2f %.2f %.2f\n", name, b.n, b.w[0], b.w[1], b.w[2]);
  }
  for (int k = 0; k < 3; k++) s.mark("c" + std::to_string(k), corner(k)); s.mark("peak", place(1 / 3.f, 1 / 3.f, 1 / 3.f));
  s.render(name);
}
int main() { vault("none"); vault("sqrt"); vault("full"); }
