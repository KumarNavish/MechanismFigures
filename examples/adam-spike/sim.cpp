// Adam on the simplest loss, x^2 / 2 (curvature 1). While v changes slowly, theory says it is stable while its effective step eta / sqrt(v) stays below 2 (1 + b1) / (1 - b1).
#include "run.hpp"
struct Out { std::vector<double> path; double at_spike; };
static Out adam(double eta, double b1, double b2, int T, int every) {
  double x = 1, m = 0, v = 0, low = 1; Out o{{}, NAN}; std::vector<double> size, eff;
  for (int t = 1; t <= T; ++t) {
    double g = x; m = b1 * m + (1 - b1) * g; v = b2 * v + (1 - b2) * g * g;
    double e = eta / std::sqrt(v / (1 - std::pow(b2, t))); x -= e * m / (1 - std::pow(b1, t)); size.push_back(std::hypot(x, m)); eff.push_back(e);
    if (t % every == 0) for (double w : {double(t), x * x / 2, e}) o.path.push_back(w);
  }
  int k = 0; for (int t = 0; t < T; ++t) { if (size[t] < low) { low = size[t]; k = t; } if (size[t] > 1e3 * low) { o.at_spike = eff[k]; break; } }   // where the error was smallest before it first grew a thousand times
  return o;
}
int main() {
  save("run", adam(0.1, 0.9, 0.97, 1500, 1).path, 3);
  std::vector<double> t;
  for (double b1 : {0.0, 0.3, 0.5, 0.7, 0.8, 0.9}) for (double eta : {1e-3, 1e-2, 1e-1}) for (double b2 : {0.99, 0.997, 0.999})
    for (double w : {2 * (1 + b1) / (1 - b1), adam(eta, b1, b2, 60000, 1 << 30).at_spike, eta}) t.push_back(w);
  save("sweep", t, 3);
}
