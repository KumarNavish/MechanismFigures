// Two holes of the same depth, the second WIDE times as wide in every direction. Marbles start in the narrow one and are shaken: noisy gradient descent with d weights.
#include "run.hpp"
const double S1 = .4, D = 1.9; double T = .30;
struct Holes { double s2; int d; double cap = 1.9;
  double e(const double* x) const { double p = 0, q = 0; for (int j = 0; j < d; ++j) { double c = x[j] - (j ? 0 : D); p += x[j] * x[j]; q += c * c; } return std::min(cap, std::min(p / (2 * S1 * S1), q / (2 * s2 * s2))); }
};
int main() {
  { Holes h{.66, 2}; const int N = 240; std::vector<double> a(2 * N), b(2 * N);                                   // the tray in the picture, with walls
    parallel(N, [&](int i) { Rng r(i); double x[2] = {.17 * r.normal(), .17 * r.normal()}; a[2 * i] = x[0]; a[2 * i + 1] = x[1]; const double st = .05;
      for (int t = 0; t < 400000; ++t) { double y[2] = {x[0] + st * r.normal(), x[1] + st * r.normal()}; if (y[0] < -.95 || y[0] > 3.35 || std::fabs(y[1]) > 1.45) continue; if (r.uniform() < std::exp((h.e(x) - h.e(y)) / T)) { x[0] = y[0]; x[1] = y[1]; } }
      b[2 * i] = x[0]; b[2 * i + 1] = x[1]; }); save("before", a, 2); save("after", b, 2); }
  const int R = 8, W = 800; std::vector<double> out;                                                             // share of the marbles in the wide hole, for other widths, with 2 and with 10 weights
  for (int d : {2, 10}) for (int k = 0; k < R; ++k) { const double w = 1 + 1.4 * k / (R - 1); Holes h{S1 * w, d, 1e9}; const double st = d == 2 ? .22 : .13; std::atomic<int> in{0};
    parallel(W, [&](int i) { Rng r(1000 * k + i + d); std::vector<double> x(d), y(d); for (double& v : x) v = .2 * r.normal();
      for (int t = 0; t < (d == 10 && w < 1.3 ? 160000 : 30000); ++t) { for (int j = 0; j < d; ++j) y[j] = x[j] + st * r.normal(); if (r.uniform() < std::exp((h.e(x.data()) - h.e(y.data())) / .3)) std::swap(x, y); }
      double p = 0, q = 0; for (int j = 0; j < d; ++j) { p += x[j] * x[j]; q += (x[j] - (j ? 0 : D)) * (x[j] - (j ? 0 : D)); } if (q < p * w * w) ++in; });
    out.insert(out.end(), {double(d), w, double(in) / W, std::pow(w, d) / (1 + std::pow(w, d))}); printf("d %d width %.2f share %.3f theory %.3f\n", d, w, out[out.size() - 2], out.back()); }
  save("share", out, 4);
}
