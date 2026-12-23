// A small network learns 300 handwritten digits (8 x 8 pixels) by plain gradient descent on all of them at once, with many step sizes.
// At the end: the curvature of the loss in its steepest direction, by power iteration.
#include "run.hpp"
const int N = 300, I = 64, H = 24, O = 10, D = (I + 1) * H + (H + 1) * O; double X[N][I + 1], Y[N][O]; using Vec = std::vector<double>;
double loss(const Vec& w, Vec& g) {
  double L = 0; std::fill(g.begin(), g.end(), 0.0); const double *A = w.data(), *B = A + (I + 1) * H; double *gA = g.data(), *gB = gA + (I + 1) * H;
  for (int n = 0; n < N; ++n) {
    double h[H + 1], e[O], b[H] = {}; for (int k = 0; k < H; ++k) { double s = 0; for (int i = 0; i <= I; ++i) s += A[k * (I + 1) + i] * X[n][i]; h[k] = std::tanh(s); } h[H] = 1;
    for (int o = 0; o < O; ++o) { double s = 0; for (int k = 0; k <= H; ++k) s += B[o * (H + 1) + k] * h[k]; e[o] = (s - Y[n][o]) / N; L += .5 * N * e[o] * e[o]; for (int k = 0; k <= H; ++k) gB[o * (H + 1) + k] += e[o] * h[k]; for (int k = 0; k < H; ++k) b[k] += e[o] * B[o * (H + 1) + k]; }
    for (int k = 0; k < H; ++k) { double c = b[k] * (1 - h[k] * h[k]); for (int i = 0; i <= I; ++i) gA[k * (I + 1) + i] += c * X[n][i]; }
  } return L;
}
double sharpness(const Vec& w, Rng& r) {
  Vec v(D), p(D), a(D), b(D); double l = 0; for (double& x : v) x = r.normal();
  for (int t = 0; t < 60; ++t) { double s = 0; for (double x : v) s += x * x; s = std::sqrt(s); const double e = 1e-4; for (int j = 0; j < D; ++j) { v[j] /= s; p[j] = w[j] + e * v[j]; } loss(p, a); for (int j = 0; j < D; ++j) p[j] = w[j] - e * v[j]; loss(p, b); l = 0; for (int j = 0; j < D; ++j) { double hv = (a[j] - b[j]) / (2 * e); l += hv * v[j]; v[j] = hv; } }
  return l;
}
int main() {
  FILE* f = std::fopen("../../digits.bin", "rb"); for (int n = 0; n < N; ++n) { unsigned char c[I + 1]; if (std::fread(c, 1, I + 1, f) != I + 1) return 1; for (int i = 0; i < I; ++i) X[n][i] = c[i + 1] / 16.0; X[n][I] = 1; Y[n][c[0]] = 1; } std::fclose(f);
  const int R = 26; Vec out(4 * R);
  parallel(R, [&](int i) {
    Rng r(i); const double eta = at({.025, .2}, (i + r.uniform()) / R, true); Vec w(D), g(D); for (int j = 0; j < D; ++j) w[j] = r.normal() / std::sqrt(j < (I + 1) * H ? 30.0 : H); double L = 0; const int T = std::min(30000.0, 2500 / eta);
    for (int t = 0; t < T; ++t) { L = loss(w, g); if (!(L < 1e3)) break; for (int j = 0; j < D; ++j) w[j] -= eta * g[j]; }
    out[4 * i] = eta; out[4 * i + 1] = L < 1e3 ? sharpness(w, r) : NAN; out[4 * i + 2] = L; out[4 * i + 3] = T; printf("%.3f sharp %.2f limit %.2f loss %.5f T %d\n", eta, out[4 * i + 1], 2 / eta, L, T);
  }); save("net", out, 4);
}
