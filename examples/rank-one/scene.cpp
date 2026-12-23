// A rank-one update: every row of the matrix is the same profile, scaled by one number.
#include "mf.hpp"
using namespace mf;
int main() {
  Scene s(118, 78, -56, 34); const int I = 7, J = 12;
  float u[I] = {0.25f, 0.55f, 0.95f, 0.70f, 0.30f, 0.80f, 0.45f}, v[J] = {0.2f, 0.45f, 0.9f, 1.25f, 1.0f, 0.55f, 0.3f, 0.35f, 0.7f, 1.05f, 0.75f, 0.3f}, H = 2.4f, g = 0.86f;
  auto bar = [&](float x, float y, float h, V c) { s.add(box({x, y, h / 2}, {g, g, h}), {.color = c, .outline = 0.14f}); };
  for (int i = 0; i < I; i++) for (int j = 0; j < J; j++) bar(j, -i, H * u[i] * v[j] + 0.04f, i == 2 ? ORANGE : i == 4 ? GOLD : CONTEXT);
  for (int j = 0; j < J; j++) bar(j, -I - 1.4f, H * v[j], BLUE);                  // v, in front: the shared profile
  for (int i = 0; i < I; i++) bar(-2.6f, -i, H * u[i], VIOLET);                   // u, at the left: one scale for each row
  s.mark("v", {J - 1.f, -I - 1.4f, H * v[J - 1]}); s.mark("u", {-2.6f + 0.2f, -2, H * u[2]});
  s.mark("tall", {J - 0.57f, -2, 0.4f}); s.mark("low", {J - 0.57f, -4, 0.1f});
  s.render("update");
}
