// Heavy ball on one direction of curvature: x' = x - a x + b (x - x_before), where a = step size times curvature and b = momentum. Each pixel is one run.
#include "run.hpp"
static double steps(double a, double b) {                                       // steps that divide the error by 10, measured from the run; NAN if it blows up
  double x = 1, y = 1, log_shrink = 0; const int warm = 300, T = 3000;
  for (int t = 0; t < warm + T; ++t) {
    double z = x - a * x + b * (x - y); y = x; x = z; double s = std::hypot(x, y);
    if (s < 1e-200) return 0.5; if (t >= warm) log_shrink -= std::log(s); x /= s; y /= s;
  }
  return log_shrink > 0 ? std::log(10) * T / log_shrink : NAN;
}
int main() {
  save("map", grid(900, 500, {1e-3, 10}, {0, 1}, steps, "logx"));
  std::vector<double> t;                                                        // valleys of growing length k, best constants, the slower of the two ends
  for (double k = 3; k < 2e4; k *= 2.2) {
    double b = std::pow((std::sqrt(k) - 1) / (std::sqrt(k) + 1), 2), lo = std::pow(1 - std::sqrt(b), 2), g = 2 / (1 + k);
    for (double v : {k, std::max(steps(g, 0), steps(g * k, 0)), std::max(steps(lo * 1.0001, b), steps(lo * k * 0.9999, b))}) t.push_back(v);
  }
  save("valleys", t, 3);
}
