// Gradient descent on the smallest network, L(u, v) = (uv - 1)^2 / 2. Every minimum lies on uv = 1, with sharpness u^2 + v^2.
#include "run.hpp"
static bool step(double& u, double& v, double eta) { double r = u * v - 1, a = u; u -= eta * v * r; v -= eta * a * r; return std::abs(u) + std::abs(v) < 1e3; }
int main() {
  for (auto [name, eta] : {std::pair{"small", 0.2}, std::pair{"large", 0.4}}) {                      // one start, two step sizes
    double u = 0.75, v = 2.6; std::vector<double> p{u, v};
    for (int t = 0; t < 300; ++t) { step(u, v, eta); p.push_back(u); p.push_back(v); }
    save(name, p, 2);
  }
  const int n = 6000; std::vector<double> out(2 * n);                                               // many starts, all step sizes
  parallel(n, [&](int i) {
    Rng rng(i); double eta = 0.08 + 0.82 * rng.uniform(), u = 4 * rng.uniform(), v = 4 * rng.uniform(), a = u, b = v; bool ok = true;
    for (int t = 0; ok && t < 20000; ++t) ok = step(a, b, eta);
    out[2 * i] = eta; out[2 * i + 1] = ok && std::abs(a * b - 1) < 1e-6 ? a * a + b * b : NAN;
  });
  save("runs", out, 2);
}
