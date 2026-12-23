// Two small networks trained from different starts, then a bend b so that the curve (1-t)^2 w1 + 2t(1-t) b + t^2 w2 stays low. All three lie in one plane: the map is that plane.
#include "run.hpp"
const int W = 24, D = 4 * W + 1, N = 240; double X[N][2], Y[N]; using Vec = std::vector<double>;
double loss(const Vec& w, Vec* g = nullptr) {                                   // cross-entropy of a network with W tanh units on two interleaved spirals
  double L = 0; if (g) g->assign(D, 0);
  for (int i = 0; i < N; ++i) {
    double h[W], f = w[4 * W]; for (int k = 0; k < W; ++k) { h[k] = std::tanh(w[4 * k] * X[i][0] + w[4 * k + 1] * X[i][1] + w[4 * k + 2]); f += w[4 * k + 3] * h[k]; }
    double m = Y[i] * f; L += m > 0 ? std::log1p(std::exp(-m)) : -m + std::log1p(std::exp(m)); if (!g) continue;
    double r = -Y[i] / (1 + std::exp(m)) / N; (*g)[4 * W] += r;
    for (int k = 0; k < W; ++k) { double b = r * w[4 * k + 3] * (1 - h[k] * h[k]); (*g)[4 * k] += b * X[i][0]; (*g)[4 * k + 1] += b * X[i][1]; (*g)[4 * k + 2] += b; (*g)[4 * k + 3] += r * h[k]; }
  }
  L /= N; const double wd = 2e-4; for (int j = 0; j < D; ++j) { L += wd / 2 * w[j] * w[j]; if (g) (*g)[j] += wd * w[j]; } return L;
}
template <class F> void adam(Vec& w, int T, double eta, F grad) { Vec m(D), v(D), g(D); for (int t = 1; t <= T; ++t) { grad(w, g); double e = eta * std::min(1.0, 2.0 * (T - t) / T); for (int j = 0; j < D; ++j) { m[j] = .9 * m[j] + .1 * g[j]; v[j] = .999 * v[j] + .001 * g[j] * g[j]; w[j] -= e * (m[j] / (1 - std::pow(.9, t))) / (std::sqrt(v[j] / (1 - std::pow(.999, t))) + 1e-8); } } }
int main() {
  Rng r(3); for (int i = 0; i < N; ++i) { Y[i] = i % 2 ? 1 : -1; double s = 0.25 + 0.75 * r.uniform(), a = 4.2 * s + (i % 2) * M_PI; X[i][0] = 2 * s * std::cos(a) + .06 * r.normal(); X[i][1] = 2 * s * std::sin(a) + .06 * r.normal(); }
  const int K = 8, M = 200, P = 4; Vec along(size_t(K) * 2 * (M + 1)), curve; Vec w1[K], w2[K], bend[K];
  parallel(K, [&](int k) {                                                      // K pairs of networks
    Rng q(11 + 100 * k); Vec w[2]; for (Vec& a : w) { a.resize(D); for (double& x : a) x = q.normal(); adam(a, 6000, .02, [](const Vec& a, Vec& g) { loss(a, &g); }); }
    auto at = [&](const Vec& b, double t) { Vec p(D); for (int j = 0; j < D; ++j) p[j] = (1 - t) * (1 - t) * w[0][j] + 2 * t * (1 - t) * b[j] + t * t * w[1][j]; return p; };
    Vec b(D), mid(D); for (int j = 0; j < D; ++j) b[j] = mid[j] = (w[0][j] + w[1][j]) / 2;
    adam(b, 9000, .02, [&](const Vec& b, Vec& g) { g.assign(D, 0); Vec s; for (int c = 0; c < 6; ++c) { double t = (c + q.uniform()) / 6; loss(at(b, t), &s); for (int j = 0; j < D; ++j) g[j] += 2 * t * (1 - t) * s[j] / 6; } });
    for (int i = 0; i <= M; ++i) { double t = double(i) / M; Vec p(D); for (int j = 0; j < D; ++j) p[j] = (1 - t) * w[0][j] + t * w[1][j]; along[(2 * k) * (M + 1) + i] = loss(p); along[(2 * k + 1) * (M + 1) + i] = loss(at(b, t)); }
    w1[k] = w[0]; w2[k] = w[1]; bend[k] = b;
  });
  save("along", along, M + 1);
  Vec u(D), v(D), c(D); double uu = 0, vu = 0, vv = 0;                          // the plane of pair P and its bend, with distance 1 between the middle and each network
  for (int j = 0; j < D; ++j) { c[j] = (w1[P][j] + w2[P][j]) / 2; u[j] = w2[P][j] - c[j]; v[j] = bend[P][j] - c[j]; uu += u[j] * u[j]; vu += v[j] * u[j]; }
  for (int j = 0; j < D; ++j) { v[j] -= vu / uu * u[j]; vv += v[j] * v[j]; } const double sv = std::sqrt(uu / vv);
  save("map", grid(240, 188, {-1.6, 1.6}, {-.9, 1.6}, [&](double x, double y) { Vec p(D); for (int j = 0; j < D; ++j) p[j] = c[j] + x * u[j] + y * sv * v[j]; return loss(p); }));
  for (int i = 0; i <= M; ++i) { double t = double(i) / M; curve.push_back(2 * t - 1 + 2 * t * (1 - t) * vu / uu); curve.push_back(2 * t * (1 - t) / sv); } save("curve", curve, 2);
}
