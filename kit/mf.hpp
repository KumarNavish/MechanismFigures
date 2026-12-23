// mf.hpp: a ray-traced studio for mechanism figures. One header, no dependencies.
//   g++ -std=c++20 -O3 -march=native -pthread scene.cpp -o scene && ./scene        (kit/mf.py does this for you)
// z is up. Lengths are your own units; the camera is orthographic and fits the scene to a panel given in mm.
// Everything is a triangle Mesh made by a builder (box, sphere, cyl, tube, arrow, surface, solid_under, revolve,
// extrude, sdf) and placed with Scene::add(mesh, Look). See examples/ for complete figures.
#pragma once
#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <map>
#include <string>
#include <thread>
#include <vector>

namespace mf {
constexpr float PI = 3.14159265358979f;
struct V { float x = 0, y = 0, z = 0; };
inline V operator+(V a, V b) { return {a.x + b.x, a.y + b.y, a.z + b.z}; }
inline V operator-(V a, V b) { return {a.x - b.x, a.y - b.y, a.z - b.z}; }
inline V operator-(V a) { return {-a.x, -a.y, -a.z}; }
inline V operator*(V a, float s) { return {a.x * s, a.y * s, a.z * s}; }
inline V operator*(float s, V a) { return a * s; }
inline V operator*(V a, V b) { return {a.x * b.x, a.y * b.y, a.z * b.z}; }
inline V operator/(V a, float s) { return a * (1 / s); }
inline float dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
inline V cross(V a, V b) { return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
inline float len(V a) { return std::sqrt(dot(a, a)); }
inline V norm(V a) { float l = len(a); return l > 0 ? a / l : V{0, 0, 1}; }
inline V lerp(V a, V b, float t) { return a + (b - a) * t; }
inline float clamp01(float t) { return t < 0 ? 0 : t > 1 ? 1 : t; }
inline float smoothstep(float a, float b, float x) { float t = clamp01((x - a) / (b - a)); return t * t * (3 - 2 * t); }
inline V rot(V p, V axis, float deg) { // about an axis through the origin
  V k = norm(axis); float a = deg * PI / 180, c = std::cos(a), s = std::sin(a);
  return p * c + cross(k, p) * s + k * (dot(k, p) * (1 - c));
}

// ---------- colour (linear light inside, sRGB hex outside) ----------
inline float to_lin(float c) { return c <= 0.04045f ? c / 12.92f : std::pow((c + 0.055f) / 1.055f, 2.4f); }
inline float to_srgb(float c) { c = clamp01(c); return c <= 0.0031308f ? 12.92f * c : 1.055f * std::pow(c, 1 / 2.4f) - 0.055f; }
inline V hex(uint32_t h) { return {to_lin((h >> 16 & 255) / 255.f), to_lin((h >> 8 & 255) / 255.f), to_lin((h & 255) / 255.f)}; }
// The same names and values are in kit/mf.py. Context is pale and cool, never grey.
inline const V INK = hex(0x16263f), CONTEXT = hex(0xcfe1f5), QUIET = hex(0xe8f1fb), BLUE = hex(0x2b6fdb), ORANGE = hex(0xee7b1f),
               GREEN = hex(0x1f9d72), RED = hex(0xd03a2f), VIOLET = hex(0x5f3dba), GOLD = hex(0xe0ac1b), WHITE = hex(0xffffff),
               SKY = hex(0xa9cdf7), PEACH = hex(0xffd0a6), MINT = hex(0xa8e6cf), ROSE = hex(0xf9bcb4), LILAC = hex(0xcdbcf2), SAND = hex(0xfbe6a6); // light tints for regions
using Ramp = std::vector<V>;
inline const Ramp VIRIDIS = {hex(0x440154), hex(0x414487), hex(0x2a788e), hex(0x22a884), hex(0x7ad151), hex(0xfde725)},
                  MAGMA = {hex(0x0b0724), hex(0x3b0f70), hex(0x8c2981), hex(0xde4968), hex(0xfe9f6d), hex(0xfcfdbf)},
                  BLUES = {hex(0xe8f1fb), hex(0xa9cdf0), hex(0x5a9bdf), hex(0x2b6fdb), hex(0x173f86)},
                  DIVERGING = {hex(0x2b6fdb), hex(0xa9c4ee), hex(0xf3f6fd), hex(0xf9c49a), hex(0xd9541e)}; // zero in the middle
inline V ramp(const Ramp &r, float t) { t = clamp01(t) * (r.size() - 1); int i = std::min((int)t, (int)r.size() - 2); return lerp(r[i], r[i + 1], t - i); }

// ---------- meshes ----------
struct Mesh {
  std::vector<V> p, n;                     // position and normal of each vertex
  std::vector<std::array<int, 3>> f;
  Mesh &move(V d) { for (V &q : p) q = q + d; return *this; }
  Mesh &rotate(V axis, float deg, V about = {}) { for (V &q : p) q = rot(q - about, axis, deg) + about; for (V &q : n) q = rot(q, axis, deg); return *this; }
  Mesh &scale(float s, V about = {}) { for (V &q : p) q = (q - about) * s + about; return *this; }
  Mesh &map(const std::function<V(V)> &g) { for (V &q : p) q = g(q); smooth(); return *this; } // any deformation
  Mesh &smooth() { // recompute vertex normals from the faces
    n.assign(p.size(), {});
    for (auto &t : f) { V g = cross(p[t[1]] - p[t[0]], p[t[2]] - p[t[0]]); for (int i : t) n[i] = n[i] + g; }
    for (V &q : n) q = norm(q);
    return *this;
  }
  Mesh &operator+=(const Mesh &o) { int k = p.size(); p.insert(p.end(), o.p.begin(), o.p.end()); n.insert(n.end(), o.n.begin(), o.n.end());
    for (auto t : o.f) f.push_back({t[0] + k, t[1] + k, t[2] + k}); return *this; }
  void quad(V a, V b, V c, V d) { int k = p.size(); V m = norm(cross(b - a, c - a)); for (V q : {a, b, c, d}) { p.push_back(q); n.push_back(m); } f.push_back({k, k + 1, k + 2}); f.push_back({k, k + 2, k + 3}); }
  void tri(V a, V b, V c) { int k = p.size(); V m = norm(cross(b - a, c - a)); for (V q : {a, b, c}) { p.push_back(q); n.push_back(m); } f.push_back({k, k + 1, k + 2}); }
};
inline Mesh box(V centre, V size) {
  Mesh m; V h = size * 0.5f; auto P = [&](int i) { return centre + V{i & 1 ? h.x : -h.x, i & 2 ? h.y : -h.y, i & 4 ? h.z : -h.z}; };
  int q[6][4] = {{0, 2, 3, 1}, {4, 5, 7, 6}, {0, 1, 5, 4}, {2, 6, 7, 3}, {0, 4, 6, 2}, {1, 3, 7, 5}};
  for (auto &s : q) m.quad(P(s[0]), P(s[1]), P(s[2]), P(s[3]));
  return m;
}
/// Parametric surface f(u,v), u and v in [0,1]. thick > 0 makes a closed shell, so that a cut shows a solid section.
inline Mesh surface(const std::function<V(float, float)> &g, int nu = 160, int nv = 160, float thick = 0) {
  Mesh m; for (int j = 0; j <= nv; j++) for (int i = 0; i <= nu; i++) m.p.push_back(g(float(i) / nu, float(j) / nv));
  for (int j = 0; j < nv; j++) for (int i = 0; i < nu; i++) { int k = j * (nu + 1) + i; m.f.push_back({k, k + 1, k + nu + 2}); m.f.push_back({k, k + nu + 2, k + nu + 1}); }
  m.smooth();
  auto weld = [&](int a, int b) { if (len(m.p[a] - m.p[b]) < 1e-5f) m.n[a] = m.n[b] = norm(m.n[a] + m.n[b]); };
  for (int j = 0; j <= nv; j++) weld(j * (nu + 1), j * (nu + 1) + nu);
  for (int i = 0; i <= nu; i++) weld(i, nv * (nu + 1) + i);
  if (thick > 0) {
    int N = m.p.size(); auto top = m.f;
    for (int i = 0; i < N; i++) { m.p.push_back(m.p[i] - m.n[i] * thick); m.n.push_back(-m.n[i]); }
    for (auto t : top) m.f.push_back({t[0] + N, t[2] + N, t[1] + N});
    auto side = [&](int a, int b) { V A = m.p[a], B = m.p[b], C = m.p[b + N], D = m.p[a + N]; m.quad(B, A, D, C); };
    bool cu = true, cv = true; for (int j = 0; j <= nv; j++) cu &= len(m.p[j * (nu + 1)] - m.p[j * (nu + 1) + nu]) < 1e-4f; for (int i = 0; i <= nu; i++) cv &= len(m.p[i] - m.p[nv * (nu + 1) + i]) < 1e-4f;
    if (!cv) for (int i = 0; i < nu; i++) { side(i, i + 1); side(nv * (nu + 1) + i + 1, nv * (nu + 1) + i); }
    if (!cu) for (int j = 0; j < nv; j++) { side((j + 1) * (nu + 1), j * (nu + 1)); side(j * (nu + 1) + nu, (j + 1) * (nu + 1) + nu); }
  }
  return m;
}
/// The solid block under a height field z = h(x,y), down to z = base. Cut it to see the profile.
inline Mesh solid_under(const std::function<float(float, float)> &h, V lo, V hi, float base, int n = 220) {
  auto P = [&](float u, float v) { float x = lo.x + (hi.x - lo.x) * u, y = lo.y + (hi.y - lo.y) * v; return V{x, y, h(x, y)}; };
  Mesh m = surface(P, n, n); auto D = [&](V q) { return V{q.x, q.y, base}; };
  for (int i = 0; i < n; i++) { float a = float(i) / n, b = float(i + 1) / n;
    V s[4][2] = {{P(a, 0), P(b, 0)}, {P(b, 1), P(a, 1)}, {P(0, b), P(0, a)}, {P(1, a), P(1, b)}};
    for (auto &e : s) m.quad(D(e[0]), D(e[1]), e[1], e[0]); }
  m.quad({lo.x, lo.y, base}, {lo.x, hi.y, base}, {hi.x, hi.y, base}, {hi.x, lo.y, base});
  return m;
}
inline Mesh sphere(V c, float r, int n = 40) {
  Mesh m = surface([&](float u, float v) { float a = 2 * PI * u, b = PI * v; return V{r * std::sin(b) * std::cos(a), r * std::sin(b) * std::sin(a), -r * std::cos(b)}; }, n, n / 2);
  for (size_t i = 0; i < m.p.size(); i++) m.n[i] = norm(m.p[i]);
  return m.move(c);
}
inline void frame(V d, V &a, V &b) { a = norm(cross(std::fabs(d.z) < 0.9f ? V{0, 0, 1} : V{1, 0, 0}, d)); b = cross(d, a); }
/// Cylinder from a to b. r2 >= 0 sets another radius at b (0 makes a cone).
inline Mesh cyl(V a, V b, float r, float r2 = -1, int n = 48) {
  if (r2 < 0) r2 = r; Mesh m; V d = norm(b - a), e, g; frame(d, e, g); float L = len(b - a);
  auto R = [&](int i) { float t = 2 * PI * i / n; return e * std::cos(t) + g * std::sin(t); };
  for (int i = 0; i <= n; i++) { V q = R(i), nn = norm(q * L + d * (r - r2)); m.p.push_back(a + q * r); m.p.push_back(b + q * r2); m.n.push_back(nn); m.n.push_back(nn); }
  for (int i = 0; i < n; i++) { int k = 2 * i; m.f.push_back({k, k + 2, k + 3}); m.f.push_back({k, k + 3, k + 1}); }
  for (int i = 0; i < n; i++) { m.tri(a, a + R(i + 1) * r, a + R(i) * r); if (r2 > 0) m.tri(b, b + R(i) * r2, b + R(i + 1) * r2); }
  return m;
}
/// Catmull-Rom points through c, k per segment. Use it to smooth a path before tube().
inline std::vector<V> smooth_path(const std::vector<V> &c, int k = 12) {
  std::vector<V> o; int N = c.size();
  for (int i = 0; i + 1 < N; i++) for (int j = 0; j < k; j++) { V a = c[std::max(0, i - 1)], b = c[i], d = c[i + 1], e = c[std::min(N - 1, i + 2)]; float t = float(j) / k;
    o.push_back((b * 2 + (d - a) * t + (a * 2 - b * 5 + d * 4 - e) * (t * t) + (b * 3 - a - d * 3 + e) * (t * t * t)) * 0.5f); }
  o.push_back(c.back()); return o;
}
/// Round tube through points (straight between them). radius can vary: rad(s), s in [0,1].
inline Mesh tube(const std::vector<V> &c, float r, std::function<float(float)> rad = nullptr, int n = 20) {
  Mesh m; int N = c.size(); if (N < 2) return m; V e, g; frame(norm(c[1] - c[0]), e, g);
  for (int i = 0; i < N; i++) { V d = norm(norm(c[std::min(i + 1, N - 1)] - c[std::min(i, N - 2)]) + norm(c[std::max(i, 1)] - c[std::max(i - 1, 0)]));
    e = norm(e - d * dot(e, d)); g = cross(d, e); float q = rad ? rad(float(i) / (N - 1)) : r;
    for (int j = 0; j <= n; j++) { float t = 2 * PI * j / n; V k = e * std::cos(t) + g * std::sin(t); m.p.push_back(c[i] + k * q); m.n.push_back(k); } }
  for (int i = 0; i + 1 < N; i++) for (int j = 0; j < n; j++) { int k = i * (n + 1) + j; m.f.push_back({k, k + 1, k + n + 2}); m.f.push_back({k, k + n + 2, k + n + 1}); }
  for (int j = 0; j < n; j++) { m.tri(c[0], m.p[j + 1], m.p[j]); int k = (N - 1) * (n + 1) + j; m.tri(c[N - 1], m.p[k], m.p[k + 1]); }
  return m;
}
/// Solid arrow: a force, flow, step or direction. head = length of the head (default 5 r).
inline Mesh arrow(V a, V b, float r, float head = 0) {
  float L = len(b - a), h = std::min(head > 0 ? head : 5 * r, 0.7f * L); V k = b - norm(b - a) * h;
  Mesh m = cyl(a, k, r); m += cyl(k, b, 2.4f * r, 0); return m;
}
/// Curved arrow along a path.
inline Mesh arrow(std::vector<V> c, float r, float head = 0) {
  if (c.size() == 2) return arrow(c[0], c[1], r, head);
  float h = head > 0 ? head : 5 * r; V tip = c.back(); while (c.size() > 2 && len(c.back() - tip) < h) c.pop_back();
  Mesh m = tube(c, r); V d = norm(tip - c.back()); m += cyl(c.back(), c.back() + d * std::max(h, len(tip - c.back())), 2.4f * r, 0); return m;
}
/// Turn a profile (radius, height) about the z axis.
inline Mesh revolve(const std::vector<std::array<float, 2>> &c, int n = 96) {
  int N = c.size(); return surface([&](float u, float v) { float s = v * (N - 1); int i = std::min((int)s, N - 2); float t = s - i, r = c[i][0] * (1 - t) + c[i + 1][0] * t, z = c[i][1] * (1 - t) + c[i + 1][1] * t;
    return V{r * std::cos(2 * PI * u), r * std::sin(2 * PI * u), z}; }, n, N - 1);
}
/// Raise any simple polygon in xy from z0 to z1.
inline Mesh extrude(std::vector<std::array<float, 2>> c, float z0, float z1) {
  Mesh m; int N = c.size(); auto area = [](auto &a, auto &b, auto &d) { return (b[0] - a[0]) * (d[1] - a[1]) - (b[1] - a[1]) * (d[0] - a[0]); };
  float A = 0; for (int i = 0; i < N; i++) A += c[i][0] * c[(i + 1) % N][1] - c[(i + 1) % N][0] * c[i][1];
  if (A < 0) std::reverse(c.begin(), c.end());
  auto P = [&](int i, float z) { return V{c[i][0], c[i][1], z}; };
  for (int i = 0; i < N; i++) { int k = (i + 1) % N; m.quad(P(i, z0), P(k, z0), P(k, z1), P(i, z1)); }
  std::vector<int> id(N); for (int i = 0; i < N; i++) id[i] = i;
  while (id.size() > 2) { // cut off one ear at a time
    int n = id.size(), ear = -1;
    for (int i = 0; i < n && ear < 0; i++) { auto &a = c[id[(i + n - 1) % n]], &b = c[id[i]], &d = c[id[(i + 1) % n]]; if (area(a, b, d) <= 0) continue;
      bool ok = true; for (int q : id) { auto &p = c[q]; if (&p != &a && &p != &b && &p != &d && area(a, b, p) >= 0 && area(b, d, p) >= 0 && area(d, a, p) >= 0) { ok = false; break; } } if (ok) ear = i; }
    if (ear < 0) ear = 0;
    int a = id[(ear + n - 1) % n], b = id[ear], d = id[(ear + 1) % n]; m.tri(P(a, z1), P(b, z1), P(d, z1)); m.tri(P(a, z0), P(d, z0), P(b, z0)); id.erase(id.begin() + ear);
  }
  return m;
}
/// The flat wedge between two directions at c: an angle that the reader can see. It takes the short way round.
inline Mesh wedge(V c, V from, V to, float r, float thick = 0.02f) {
  V a = norm(from), b = norm(to), n = norm(cross(a, b)); float t = std::acos(std::clamp(dot(a, b), -1.f, 1.f)); int N = 48; Mesh m; V h = n * (thick / 2);
  for (int i = 0; i < N; i++) { V p = rot(a, n, t * i / N * 180 / PI) * r, q = rot(a, n, t * (i + 1) / N * 180 / PI) * r; m.tri(c + h, c + p + h, c + q + h); m.tri(c - h, c + q - h, c + p - h); m.quad(c + p - h, c + q - h, c + q + h, c + p + h); }
  m.quad(c - h, c + a * r - h, c + a * r + h, c + h); m.quad(c + b * r - h, c - h, c + h, c + b * r + h);
  return m;
}
/// Any implicit solid: d(p) < 0 is inside. Union = min, intersection = max, difference = max(a, -b). n = cells on the long side.
inline Mesh sdf(const std::function<float(V)> &d, V lo, V hi, int n = 120) {
  V s = hi - lo; float h = std::max({s.x, s.y, s.z}) / n; int X = std::ceil(s.x / h) + 1, Y = std::ceil(s.y / h) + 1, Z = std::ceil(s.z / h) + 1;
  std::vector<float> g(size_t(X) * Y * Z); auto P = [&](int i, int j, int k) { return lo + V{i * h, j * h, k * h}; }; auto I = [&](int i, int j, int k) { return (size_t(k) * Y + j) * X + i; };
  for (int k = 0; k < Z; k++) for (int j = 0; j < Y; j++) for (int i = 0; i < X; i++) g[I(i, j, k)] = (i && j && k && i < X - 1 && j < Y - 1 && k < Z - 1) ? d(P(i, j, k)) : std::max(d(P(i, j, k)), 1e-4f * h);
  Mesh m; std::map<std::pair<size_t, size_t>, int> E;
  auto grad = [&](V q) { float e = 0.3f * h; return norm({d(q + V{e, 0, 0}) - d(q - V{e, 0, 0}), d(q + V{0, e, 0}) - d(q - V{0, e, 0}), d(q + V{0, 0, e}) - d(q - V{0, 0, e})}); };
  int C[8][3] = {{0, 0, 0}, {1, 0, 0}, {0, 1, 0}, {1, 1, 0}, {0, 0, 1}, {1, 0, 1}, {1, 1, 1}, {0, 1, 1}};
  int TT[6][4] = {{0, 1, 3, 6}, {0, 3, 2, 6}, {0, 2, 7, 6}, {0, 7, 4, 6}, {0, 4, 5, 6}, {0, 5, 1, 6}}; // six tetrahedra round the diagonal 0-6
  for (int k = 0; k + 1 < Z; k++) for (int j = 0; j + 1 < Y; j++) for (int i = 0; i + 1 < X; i++) {
    size_t id[8]; float v[8]; V q[8]; int neg = 0; for (int c = 0; c < 8; c++) { id[c] = I(i + C[c][0], j + C[c][1], k + C[c][2]); v[c] = g[id[c]]; neg += v[c] < 0; }
    if (!neg || neg == 8) continue;
    for (int c = 0; c < 8; c++) q[c] = P(i + C[c][0], j + C[c][1], k + C[c][2]);
    auto edge = [&](int a, int b) { auto key = std::minmax(id[a], id[b]); auto it = E.find(key); if (it != E.end()) return it->second; float t = v[a] / (v[a] - v[b]); V r = lerp(q[a], q[b], t);
      m.p.push_back(r); m.n.push_back(grad(r)); return E[key] = int(m.p.size()) - 1; };
    auto put = [&](int a, int b, int c) { V w = cross(m.p[b] - m.p[a], m.p[c] - m.p[a]); if (dot(w, m.n[a] + m.n[b] + m.n[c]) < 0) std::swap(b, c); m.f.push_back({a, b, c}); };
    for (auto &t : TT) { int in[4], out[4], a = 0, b = 0; for (int c : t) (v[c] < 0 ? in[a++] : out[b++]) = c;
      if (a == 1) put(edge(in[0], out[0]), edge(in[0], out[1]), edge(in[0], out[2]));
      if (a == 3) put(edge(out[0], in[0]), edge(out[0], in[1]), edge(out[0], in[2]));
      if (a == 2) { int A = edge(in[0], out[0]), B = edge(in[0], out[1]), D = edge(in[1], out[0]), F = edge(in[1], out[1]); put(A, B, F); put(A, F, D); } } }
  return m;
}

// ---------- data ----------
/// An array that figure.py gave to fig.scene(..., data=...): load("map")(row, column), or .at(u, v) between the samples, u along a row and v along the rows, both 0 to 1.
struct Table {
  int rows = 0, cols = 0; std::vector<float> z;
  float operator()(int r, int c = 0) const { return z[size_t(r) * cols + c]; }
  float at(float u, float v) const {
    float x = clamp01(u) * (cols - 1), y = clamp01(v) * (rows - 1); int i = std::min((int)x, cols - 2), j = std::min((int)y, rows - 2); float a = x - i, b = y - j;
    return ((*this)(j, i) * (1 - a) + (*this)(j, i + 1) * a) * (1 - b) + ((*this)(j + 1, i) * (1 - a) + (*this)(j + 1, i + 1) * a) * b; }
};
inline Table load(const std::string &name) {
  Table t; FILE *f = std::fopen((name + ".table").c_str(), "rb"); int32_t n[2];
  if (!f || std::fread(n, 4, 2, f) != 2) { std::fprintf(stderr, "no table %s: pass data={\"%s\": array} to fig.scene\n", name.c_str(), name.c_str()); std::exit(1); }
  t.rows = n[0]; t.cols = n[1]; t.z.resize(size_t(t.rows) * t.cols); size_t got = std::fread(t.z.data(), 4, t.z.size(), f); std::fclose(f); if (got != t.z.size()) std::exit(1); return t;
}

// ---------- looks ----------
using Paint = std::function<V(V)>;         // position -> colour
struct Look {
  V color = CONTEXT;
  float opacity = 1;                       // below 1: a glass-like ghost. Use 0.1 to 0.3.
  Paint paint = nullptr;                   // colour from position: a data field, contour lines, a grid
  bool unlit = false;                      // exact colour, no light: use when the reader reads a value from the colour
  float outline = 0.2f;                    // width of the dark contour in mm, 0 for none
  float gloss = 0.10f;
  bool shadow = true;                      // casts shadow and occlusion on other parts
  bool flip = true;                        // turn inside-out closed meshes, so that a cut closes correctly
  Paint cap = nullptr;                     // colour of a cut face, default a deeper tone of color
};
/// Paint helper: contour lines of g on top of a base paint. The width is in scene units, the same on steep and flat parts:
/// for a height field write g as a function of x and y only, [](V p) { return h(p.x, p.y); }.
inline Paint isolines(Paint base, std::function<float(V)> g, std::vector<float> levels, float width, V line = INK) {
  return [=](V p) { float v = g(p), e = 0.2f * width, a = 1e30f; for (float l : levels) a = std::min(a, std::fabs(v - l));
    float s = len({g(p + V{e, 0, 0}) - g(p - V{e, 0, 0}), g(p + V{0, e, 0}) - g(p - V{0, e, 0}), g(p + V{0, 0, e}) - g(p - V{0, 0, e})}) / (2 * e);
    return a < 0.5f * width * std::max(s, 1e-6f) ? line : base(p); };
}
/// Paint helper for solid_under: one paint on the surface, another on the walls below it.
inline Paint surface_and_wall(std::function<float(float, float)> h, Paint top, V wall = CONTEXT) { return [=](V p) { return p.z > h(p.x, p.y) - 1e-3f * (1 + std::fabs(p.z)) ? top(p) : wall; }; }
/// Paint helper: grid lines at multiples of step in x and y.
inline Paint gridlines(Paint base, float step, float width, V line) {
  return [=](V p) { auto near = [&](float a) { return std::fabs(a - step * std::round(a / step)) < width / 2; }; return near(p.x) || near(p.y) ? line : base(p); };
}

// ---------- scene ----------
struct Plane { V point, normal; };         // the normal points to the side that a cut removes
struct Hit { float t = 1e30f; int obj = -1; V n; bool cap = false; bool back = false; };

struct Bvh {
  struct Node { V lo, hi; int a, b; };     // leaf: b < 0, triangles [a, a - b)
  struct Tri { V p, e1, e2; int i, obj; };
  std::vector<Node> nodes; std::vector<Tri> tris;
  void build() { nodes.clear(); if (tris.empty()) return; nodes.reserve(tris.size()); split(0, tris.size()); }
  int split(int a, int b) {
    V lo{1e30f, 1e30f, 1e30f}, hi = -lo, cl = lo, ch = hi; auto mn = [](V &a, V b) { a = {std::min(a.x, b.x), std::min(a.y, b.y), std::min(a.z, b.z)}; }; auto mx = [](V &a, V b) { a = {std::max(a.x, b.x), std::max(a.y, b.y), std::max(a.z, b.z)}; };
    for (int i = a; i < b; i++) { V p = tris[i].p, q = p + tris[i].e1, r = p + tris[i].e2; for (V w : {p, q, r}) { mn(lo, w); mx(hi, w); } V c = (p + q + r) / 3; mn(cl, c); mx(ch, c); }
    int id = nodes.size(); nodes.push_back({lo, hi, a, a - b}); if (b - a <= 4) return id;
    V s = ch - cl; int ax = s.x > s.y ? (s.x > s.z ? 0 : 2) : (s.y > s.z ? 1 : 2); auto key = [&](const Tri &t) { V c = t.p * 3 + t.e1 + t.e2; return ax == 0 ? c.x : ax == 1 ? c.y : c.z; };
    float c0 = 3 * (ax == 0 ? cl.x : ax == 1 ? cl.y : cl.z), c1 = 3 * (ax == 0 ? ch.x : ax == 1 ? ch.y : ch.z); const int B = 12; int m = (a + b) / 2, cnt[B] = {}; V bl[B], bh[B]; // binned surface-area split
    for (int i = 0; i < B; i++) { bl[i] = {1e30f, 1e30f, 1e30f}; bh[i] = -bl[i]; } auto bin = [&](const Tri &t) { return std::min(B - 1, std::max(0, int((key(t) - c0) / (c1 - c0 + 1e-30f) * B))); };
    for (int i = a; i < b; i++) { int q = bin(tris[i]); cnt[q]++; V p = tris[i].p; for (V w : {p, p + tris[i].e1, p + tris[i].e2}) { mn(bl[q], w); mx(bh[q], w); } }
    float best = 1e30f; int cut = -1; for (int k = 1; k < B; k++) { float cost = 0; for (int side = 0; side < 2; side++) { V l{1e30f, 1e30f, 1e30f}, h = -l; int n = 0; for (int i = side ? k : 0; i < (side ? B : k); i++) if (cnt[i]) { n += cnt[i]; mn(l, bl[i]); mx(h, bh[i]); } if (!n) { cost = 1e30f; break; } V e = h - l; cost += n * (e.x * e.y + e.y * e.z + e.z * e.x); } if (cost < best) { best = cost; cut = k; } }
    if (cut > 0) m = std::partition(tris.begin() + a, tris.begin() + b, [&](const Tri &t) { return bin(t) < cut; }) - tris.begin();
    if (cut < 0 || m == a || m == b) { m = (a + b) / 2; std::nth_element(tris.begin() + a, tris.begin() + m, tris.begin() + b, [&](const Tri &x, const Tri &y) { return key(x) < key(y); }); }
    split(a, m); int r = split(m, b); nodes[id].b = r; nodes[id].a = -1; return id;
  }
  bool reached(V o, V d, float tm) const { if (nodes.empty()) return false; const Node &k = nodes[0]; float x0 = (k.lo.x - o.x) / d.x, x1 = (k.hi.x - o.x) / d.x, y0 = (k.lo.y - o.y) / d.y, y1 = (k.hi.y - o.y) / d.y, z0 = (k.lo.z - o.z) / d.z, z1 = (k.hi.z - o.z) / d.z;
    return std::max({std::min(x0, x1), std::min(y0, y1), std::min(z0, z1), 0.f}) <= std::min({std::max(x0, x1), std::max(y0, y1), std::max(z0, z1), tm}) * 1.00001f; }
  template <class F> void trace(V o, V d, float &tmax, F &&hit) const {
    if (nodes.empty()) return; V inv{1 / d.x, 1 / d.y, 1 / d.z}; int st[64], n = 0; st[n++] = 0;
    auto slab = [&](const Node &k) { float x0 = (k.lo.x - o.x) * inv.x, x1 = (k.hi.x - o.x) * inv.x, y0 = (k.lo.y - o.y) * inv.y, y1 = (k.hi.y - o.y) * inv.y, z0 = (k.lo.z - o.z) * inv.z, z1 = (k.hi.z - o.z) * inv.z;
      float a = std::max({std::min(x0, x1), std::min(y0, y1), std::min(z0, z1), 0.f}), b = std::min({std::max(x0, x1), std::max(y0, y1), std::max(z0, z1), tmax}); return a <= b * 1.000001f ? a : 1e30f; };
    while (n) { const Node &k = nodes[st[--n]]; if (slab(k) > tmax) continue;
      if (k.a >= 0) { for (int i = k.a; i < k.a - k.b; i++) { const Tri &t = tris[i]; V h = cross(d, t.e2); float det = dot(t.e1, h); if (std::fabs(det) < 1e-24f) continue; float f = 1 / det; V s = o - t.p; float u = f * dot(s, h); if (u < -1e-4f || u > 1.0001f) continue;
          V q = cross(s, t.e1); float v = f * dot(d, q); if (v < -1e-4f || u + v > 1.0002f) continue; float tt = f * dot(t.e2, q); if (tt > 0 && tt < tmax) hit(tt, t, u, v); } }
      else { int l = &k - &nodes[0] + 1, r = k.b; float a = slab(nodes[l]), b = slab(nodes[r]); if (a < b) { if (b < 1e30f) st[n++] = r; st[n++] = l; } else { if (a < 1e30f) st[n++] = l; if (b < 1e30f) st[n++] = r; } } }
  }
};

class Scene {
 public:
  struct Obj { Mesh m; Look l; std::vector<Plane> cut; Bvh own; };
  std::vector<Obj> objs; std::vector<std::pair<std::string, V>> marks;
  float W = 90, H = 70, azim = -50, elev = 28, margin = 3, mm_per_unit = 0, floor_z = 1e30f; bool ground = true, centred = false, framed = false; V centre, flo, fhi;

  /// Panel size in mm, camera azimuth and elevation in degrees. azim -90 looks along +y, with +x to the right.
  Scene(float w_mm, float h_mm, float azim_ = -50, float elev_ = 28) : W(w_mm), H(h_mm), azim(azim_), elev(elev_) {}
  int add(Mesh m, Look l = {}) {
    double vol = 0; for (auto &t : m.f) vol += dot(m.p[t[0]], cross(m.p[t[1]], m.p[t[2]]));
    if (vol < 0 && l.flip) for (auto &t : m.f) std::swap(t[1], t[2]);
    objs.push_back({std::move(m), std::move(l), {}, {}}); return objs.size() - 1;
  }
  /// Remove the region that is on the normal side of ALL planes, and close the section. One plane: half. Two planes: a quarter.
  void cut(int id, std::vector<Plane> p) { for (auto &q : p) q.normal = norm(q.normal); objs[id].cut = p; }
  /// Name a 3D point, so that kit/mf.py can put a label on it. The renderer reports whether it is visible.
  void mark(const std::string &name, V p) { marks.push_back({name, p}); }
  /// Fix the camera: this world point is at the panel centre, at this scale. Use the same values in panels to compare.
  void camera(V c, float mm_per_unit_) { centre = c; centred = true; mm_per_unit = mm_per_unit_; }
  /// Fix the camera so that this box fills the panel. Panels with the same box, size and angles have the same view.
  void frame_box(V lo, V hi) { flo = lo; fhi = hi; framed = true; }
  V right() const { float a = azim * PI / 180; return {-std::sin(a), std::cos(a), 0}; }
  V eye() const { float a = azim * PI / 180, e = elev * PI / 180; return {std::cos(e) * std::cos(a), std::cos(e) * std::sin(a), std::sin(e)}; }
  V up() const { return cross(eye(), right()); }

  /// Write <name>.png and <name>.json. Environment: MF_DRAFT=1 for a fast preview, MF_DPI (default 400).
  void render(const std::string &name) {
    if (const char *only = std::getenv("MF_ONLY")) if (name != only) return;
    if (const char *t = std::getenv("MF_TURN")) { float a = 0, b = 0; std::sscanf(t, "%f,%f", &a, &b); azim += a; elev = std::clamp(elev + b, 5.f, 89.f); }
    const bool draft = std::getenv("MF_DRAFT") && std::atoi(std::getenv("MF_DRAFT")); const float dpi = draft ? 150 : std::getenv("MF_DPI") ? std::atof(std::getenv("MF_DPI")) : 400;
    const int SS = 2, w = std::lround(W / 25.4f * dpi), h = std::lround(H / 25.4f * dpi), X = w * SS, Y = h * SS, spp = 2;
    V r = right(), e = eye(), u = up(), lo{1e30f, 1e30f, 1e30f}, hi = -lo; float zmin = 1e30f;
    auto grow = [&](V p) { V q{dot(p, r), dot(p, u), dot(p, e)}; lo = {std::min(lo.x, q.x), std::min(lo.y, q.y), std::min(lo.z, q.z)}; hi = {std::max(hi.x, q.x), std::max(hi.y, q.y), std::max(hi.z, q.z)}; zmin = std::min(zmin, p.z); };
    for (auto &o : objs) if (o.cut.empty()) for (V p : o.m.p) grow(p); else // only what the cut leaves counts for the size
      for (auto &t : o.m.f) for (int c = 0; c < 3; c++) for (int n = 0; n < 16; n++) { V p = lerp(o.m.p[t[c]], o.m.p[t[(c + 1) % 3]], n / 16.f); bool gone = true; for (auto &c : o.cut) gone = gone && dot(p - c.point, c.normal) > 0; if (!gone) grow(p); }
    if (framed) { V a = lo, b = hi; lo = {1e30f, 1e30f, 1e30f}; hi = -lo; float z = zmin; for (int c = 0; c < 8; c++) grow({c & 1 ? fhi.x : flo.x, c & 2 ? fhi.y : flo.y, c & 4 ? fhi.z : flo.z}); zmin = z;
      if (!centred) centre = r * ((lo.x + hi.x) / 2) + u * ((lo.y + hi.y) / 2) + e * ((lo.z + hi.z) / 2); centred = true; if (mm_per_unit <= 0) mm_per_unit = std::min((W - 2 * margin) / (hi.x - lo.x), (H - 2 * margin) / (hi.y - lo.y)); lo = a; hi = b; }
    float R = len(hi - lo) / 2; if (!centred) centre = r * ((lo.x + hi.x) / 2) + u * ((lo.y + hi.y) / 2) + e * ((lo.z + hi.z) / 2);
    float k = mm_per_unit > 0 ? mm_per_unit : std::min((W - 2 * margin) / (hi.x - lo.x), (H - 2 * margin) / (hi.y - lo.y)); if (floor_z < 1e29f) zmin = floor_z;
    const float px = 25.4f / dpi / SS / k, far = hi.z - dot(centre, e) + 0.05f * R, eps = 2e-4f * R; build();
    const V L = norm(r * -0.62f + u * 0.45f + V{0, 0, 1.0f} + e * 0.75f); V la, lb; frame(L, la, lb);
    struct G { float d = 1e30f, gd = 1e30f; int8_t n[3] = {0, 0, 0}, gn[3] = {0, 0, 0}; int16_t id = -1, gid = -1; };
    std::vector<G> gb(size_t(X) * Y); std::vector<V> over(gb.size()), alb(gb.size()); std::vector<float> E(gb.size()), sheen(gb.size());
    auto org = [&](float i, float j) { return centre + r * ((i + 0.5f - X / 2.f) * px) - u * ((j + 0.5f - Y / 2.f) * px) + e * far; };
    parallel(Y, [&](int j) { uint32_t s = 7919u * j + 17; auto rnd = [&] { s ^= s << 13; s ^= s >> 17; s ^= s << 5; return (s >> 8) * (1.f / 16777216.f); };
      for (int i = 0; i < X; i++) { size_t q = size_t(j) * X + i; V o = org(i, j), d = -e, acc; float T = 1, t0 = 0; G &g = gb[q]; Hit b; V p, n;
        for (int layer = 0; layer < 12; layer++) { b = nearest(o + d * t0, d); if (b.obj < 0) break; const Look &l = objs[b.obj].l; p = o + d * (t0 + b.t); n = dot(b.n, e) < 0 ? -b.n : b.n;
          if (l.opacity >= 1) break; float rim = 1 - std::fabs(dot(n, e)), a = clamp01(l.opacity * (0.5f + 2.2f * rim * rim * rim)); V c = l.paint ? l.paint(p) : l.color;
          if (!l.unlit) c = tone(c, 0.72f + 0.28f * clamp01(dot(n, L))); acc = acc + c * (a * T); T *= 1 - a; if (g.gid < 0) { g.gid = b.obj; g.gd = t0 + b.t; pack(n, g.gn); } t0 += b.t + eps; }
        bool gr = false; if (b.obj < 0 || objs[b.obj].l.opacity < 1) { b.obj = -1; if (ground && e.z > 0.02f) { float t = (o.z - zmin + eps) / e.z; p = o + d * t; n = {0, 0, 1}; gr = true; g.d = t; g.id = -2; pack(n, g.n); } }
        else { g.d = t0 + b.t; g.id = b.obj; pack(n, g.n); }
        over[q] = acc; if (b.obj < 0 && !gr) { alb[q] = WHITE * T; E[q] = 1; continue; }
        if (gr) alb[q] = {T, T, T}; else { const Look &l = objs[b.obj].l; V c = b.cap ? (l.cap ? l.cap(p) : tone(l.color, 0.45f)) : l.paint ? l.paint(p) : l.color; alb[q] = c * T;
          if (l.unlit) { E[q] = 1; continue; } V hv = norm(L + e); sheen[q] = l.gloss * std::pow(std::max(0.f, dot(n, hv)), 40.f) * T; }
        V a, c; frame(n, a, c); float amb = 0, key = 0, nl = std::max(0.f, dot(n, L)), reach = 0.55f * R; V po = p + n * (2 * eps);
        for (int m = 0; m < spp; m++) { float v1 = (m + rnd()) / spp, v2 = rnd(), sr = std::sqrt(v1), ph = 2 * PI * v2; V dd = norm(a * (sr * std::cos(ph)) + c * (sr * std::sin(ph)) + n * std::sqrt(1 - v1));
          amb += 1 - occlusion(po, dd, reach, true);
          if (nl > 0) { float x = std::sqrt(rnd()) * 0.13f, y = 2 * PI * rnd(); key += 1 - occlusion(po, norm(L + la * (x * std::cos(y)) + lb * (x * std::sin(y))), 4 * R, false); } }
        amb /= spp; key = key / spp;
        if (gr) E[q] = 1 - 0.55f * (1 - amb) - 0.25f * (1 - key); else E[q] = 0.66f * amb * (0.88f + 0.12f * n.z) + 0.46f * nl * key; } });
    denoise(gb, E, X, Y, draft ? 3 : 4);
    std::vector<uint8_t> out(size_t(w) * h * 3); const float lw = 1 / 25.4f * dpi * SS; // pixels per mm
    const auto k1 = contours(gb, X, Y, lw, px, false), k2 = contours(gb, X, Y, lw, px, true);
    parallel(h, [&](int y) { for (int x = 0; x < w; x++) { V c; for (int s = 0; s < SS * SS; s++) { int i = x * SS + s % SS, j = y * SS + s / SS; size_t q = size_t(j) * X + i; V a = alb[q]; float ee = E[q];
          if (gb[q].id == -2) { float b = std::min({i, X - 1 - i, j, Y - 1 - j}) / (0.06f * std::min(X, Y)); ee = 1 - (1 - std::min(1.f, ee * 1.03f)) * smoothstep(0, 1, b); float T = a.x; a = lerp(hex(0x4a7fd0), WHITE, clamp01(ee)) * T; }
          else if (gb[q].id >= 0 && !objs[gb[q].id].l.unlit) { float T = 1; a = tone(a, ee) + V{1, 1, 1} * (sheen[q] * smoothstep(0.5f, 0.9f, ee) * T); }
          a = a + over[q]; V ink = INK; if (k2[q]) a = lerp(a, k2[q] < 255 && k2[q] <= objs.size() ? tone(objs[k2[q] - 1].l.color, 0.25f) : ink, 0.6f); a = lerp(a, ink, k1[q] ? 0.88f : 0.f); c = c + a; }
        c = c / (SS * SS); uint8_t *z = &out[(size_t(y) * w + x) * 3]; z[0] = to_srgb(c.x) * 255 + 0.5f; z[1] = to_srgb(c.y) * 255 + 0.5f; z[2] = to_srgb(c.z) * 255 + 0.5f; } });
    const std::string file = (std::getenv("MF_OUT") ? std::getenv("MF_OUT") : "") + name; png(file + ".png", out, w, h);
    FILE *f = std::fopen((file + ".json").c_str(), "w"); if (!f) { std::fprintf(stderr, "cannot write %s.json\n", name.c_str()); std::exit(1); }
    std::fprintf(f, "{\"width\":%g,\"height\":%g,\"mm_per_unit\":%g,\"centre\":[%g,%g,%g],\"right\":[%g,%g,%g],\"up\":[%g,%g,%g],\"marks\":{", W, H, k, centre.x, centre.y, centre.z, r.x, r.y, r.z, u.x, u.y, u.z);
    for (size_t i = 0; i < marks.size(); i++) { V p = marks[i].second, q = p - centre; std::string by; V o = p + e * (0.012f * R); for (int n = 0; n < 12; n++) { Hit b = nearest(o, e); if (b.obj < 0) break; if (objs[b.obj].l.opacity >= 1) { by = "object " + std::to_string(b.obj); break; } o = o + e * (b.t + eps); }
      std::fprintf(f, "%s\"%s\":[%g,%g,\"%s\"]", i ? "," : "", marks[i].first.c_str(), W / 2 + dot(q, r) * k, H / 2 - dot(q, u) * k, by.c_str()); }
    std::fprintf(f, "}}\n"); std::fclose(f); if ((hi.x - lo.x) * k > W + 0.5f || (hi.y - lo.y) * k > H + 0.5f) std::printf("note: %s: the fixed camera shows %.0f x %.0f mm of a scene that is %.0f x %.0f mm\n", name.c_str(), W, H, (hi.x - lo.x) * k, (hi.y - lo.y) * k);
    std::printf("%s.png  %d x %d px, %.4g mm per unit, %zu objects\n", name.c_str(), w, h, k, objs.size());
  }

 private:
  Bvh all;
  static void pack(V n, int8_t *o) { o[0] = n.x * 127; o[1] = n.y * 127; o[2] = n.z * 127; }
  /// Light e in 0..1 on colour c. Shade is a deeper, cooler tone of the same colour, so that nothing turns grey.
  static V tone(V c, float e) { V d{std::pow(std::max(c.x, 0.f), 1.3f) * 0.22f, std::pow(std::max(c.y, 0.f), 1.3f) * 0.34f, std::pow(std::max(c.z, 0.f), 1.3f) * 0.66f}; return e <= 1 ? lerp(d, c, std::max(0.f, e)) : lerp(c, WHITE * std::max({c.x, c.y, c.z}), (e - 1) * 0.6f); }
  static void parallel(int n, const std::function<void(int)> &f) { std::atomic<int> k{0}; std::vector<std::thread> t; int c = std::max(1u, std::thread::hardware_concurrency()); for (int i = 0; i < c; i++) t.emplace_back([&] { for (int j; (j = k++) < n;) f(j); }); for (auto &x : t) x.join(); }
  void build() { all.tris.clear(); for (size_t o = 0; o < objs.size(); o++) { Obj &b = objs[o]; Bvh &h = b.cut.empty() ? all : b.own; b.own.tris.clear(); for (size_t i = 0; i < b.m.f.size(); i++) { auto t = b.m.f[i]; V p = b.m.p[t[0]]; h.tris.push_back({p, b.m.p[t[1]] - p, b.m.p[t[2]] - p, (int)i, (int)o}); } if (!b.cut.empty()) b.own.build(); } all.build(); }
  static void region(const std::vector<Plane> &c, V o, V d, float &a, float &b, V &exit) { a = -1e30f; b = 1e30f; for (auto &q : c) { float s = dot(o - q.point, q.normal), v = dot(d, q.normal); if (std::fabs(v) < 1e-9f) { if (s <= 0) { a = 1; b = 0; return; } continue; } float t = -s / v; if (v > 0) a = std::max(a, t); else if (t < b) { b = t; exit = q.normal; } } }
  V shade_n(const Bvh::Tri &t, float u, float v) const { const Mesh &m = objs[t.obj].m; auto f = m.f[t.i]; return norm(m.n[f[0]] * (1 - u - v) + m.n[f[1]] * u + m.n[f[2]] * v); }
  Hit nearest(V o, V d, float tm = 1e30f) const {
    Hit h; const Bvh::Tri *best = nullptr; float bu = 0, bv = 0; all.trace(o, d, tm, [&](float t, const Bvh::Tri &x, float u, float v) { tm = t; best = &x; bu = u; bv = v; });
    bool cap = false; V cn; int co = -1;
    for (size_t i = 0; i < objs.size(); i++) if (!objs[i].cut.empty()) { if (!objs[i].own.reached(o, d, tm)) continue; float a, b; V en; region(objs[i].cut, o, d, a, b, en); float t2 = tm; const Bvh::Tri *bt = nullptr; float u2 = 0, v2 = 0;
        auto outside = [&](float t, const Bvh::Tri &x, float u, float v) { if (a < b && t > a && t < b) return; t2 = t; bt = &x; u2 = u; v2 = v; }; objs[i].own.trace(o, d, t2, outside);
        if (a < b && b > 0 && b < t2 && b < tm) { float t3 = 1e30f; bool in = false; objs[i].own.trace(o + d * b, d, t3, [&](float t, const Bvh::Tri &x, float, float) { t3 = t; in = dot(cross(x.e1, x.e2), d) > 0; }); if (in) { tm = b; cap = true; cn = en; co = i; best = nullptr; continue; } }
        if (bt && t2 < tm) { tm = t2; best = bt; bu = u2; bv = v2; cap = false; } }
    if (cap) { h.t = tm; h.obj = co; h.n = cn; h.cap = true; } else if (best) { h.t = tm; h.obj = best->obj; h.n = shade_n(*best, bu, bv); }
    return h;
  }
  /// Weighted blocking of a ray: near blockers count more when fade is set.
  float occlusion(V o, V d, float reach, bool fade) const {
    float T = 1; for (int n = 0; n < 6; n++) { Hit h = nearest(o, d, reach); if (h.obj < 0) break; const Look &l = objs[h.obj].l; if (l.shadow) { float a = l.opacity >= 1 ? 1 : 0.5f * l.opacity; T *= 1 - a * (fade ? 1 - h.t / reach : 1); if (l.opacity >= 1) break; } o = o + d * (h.t * 1.0001f + 1e-5f * reach); if (fade) reach -= h.t; if (reach <= 0) break; }
    return 1 - T;
  }
  template <class GB> static void denoise(const GB &g, std::vector<float> &E, int X, int Y, int passes) {
    std::vector<float> o(E.size()); const float k[3] = {0.375f, 0.25f, 0.0625f}; float span = 0; { float a = 1e30f, b = 0; for (auto &q : g) if (q.id >= 0) { a = std::min(a, q.d); b = std::max(b, q.d); } span = std::max(b - a, 1e-6f); }
    for (int p = 0; p < passes; p++) { int s = 1 << p; parallel(Y, [&](int j) { for (int i = 0; i < X; i++) { size_t c = size_t(j) * X + i; const auto &a = g[c]; if (a.id == -1) { o[c] = E[c]; continue; } float sum = 0, w = 0;
        for (int v = -2; v <= 2; v++) for (int u = -2; u <= 2; u++) { int x = i + u * s, y = j + v * s; if (x < 0 || y < 0 || x >= X || y >= Y) continue; size_t q = size_t(y) * X + x; const auto &b = g[q]; if (b.id != a.id) continue;
          int dn = a.n[0] * b.n[0] + a.n[1] * b.n[1] + a.n[2] * b.n[2]; if (dn < 15000) continue; float dd = (b.d - a.d) / span * 40; float ww = k[std::abs(u)] * k[std::abs(v)] * (a.id == -2 ? 1 : std::exp(-dd * dd)); float de = (E[q] - E[c]) * 2 * p; ww *= std::exp(-de * de); sum += ww * E[q]; w += ww; }
        o[c] = sum / w; } }); E.swap(o); }
  }
  /// Dark contours. Where two neighbour pixels differ in object, depth or surface direction, a disc is drawn on the far side.
  template <class GB> std::vector<uint8_t> contours(const GB &g, int X, int Y, float lw, float px, bool ghost) const {
    std::vector<uint8_t> k(g.size(), 0); const V ev = eye(); auto D = [&](size_t q) { return ghost ? g[q].gd : g[q].d; }; auto I = [&](size_t q) { return int(ghost ? g[q].gid : g[q].id); };
    auto bend = [&](size_t a, size_t b) { const int8_t *m = ghost ? g[a].gn : g[a].n, *n = ghost ? g[b].gn : g[b].n; return I(a) == I(b) ? m[0] * n[0] + m[1] * n[1] + m[2] * n[2] : 0; };
    auto test = [&](size_t a, size_t b, int i, int j, size_t before, size_t after) { int A = I(a), B = I(b); if (A < 0 && B < 0) return; if (B >= 0 && (A < 0 || (A != B && std::fabs(D(b) - D(a)) < 10 * px ? B > A : D(b) < D(a)))) { std::swap(a, b); std::swap(A, B); } // a is in front
      float w = objs[A].l.outline * lw, jump = D(b) - D(a); const int8_t *bn = ghost ? g[b].gn : g[b].n; float cs = std::fabs(bn[0] * ev.x + bn[1] * ev.y + bn[2] * ev.z) / 127; bool far = A != B || jump > px * (24 + 8 / std::max(cs, 0.02f));
      if (A == B) for (int c = 0; c < 4; c++) { int x = i + (c == 0 ? 4 : c == 1 ? -4 : 0), y = j + (c == 2 ? 4 : c == 3 ? -4 : 0); if (x >= 0 && y >= 0 && x < X && y < Y && I(size_t(y) * X + x) != A) return; } // the silhouette is there
      if (!far) { if (bend(a, b) > 11400 || (bend(before, std::min(a, b)) < 15200 && bend(std::max(a, b), after) < 15200)) return; w *= 0.55f; }
      if (w <= 0 || (ghost && g[a].id >= 0 && g[a].d < D(a))) return; int R = std::ceil(w); float front = D(a) + 12 * px;
      for (int v = -R; v <= R; v++) for (int u = -R; u <= R; u++) { int x = i + u, y = j + v; if (x < 0 || y < 0 || x >= X || y >= Y || u * u + v * v > w * w) continue; size_t q = size_t(y) * X + x; if (A != B ? I(q) != A : far ? I(q) != A || D(q) > front : I(q) == A) if (I(q) < 0 || D(q) > front - 40 * px) k[q] = std::min(A + 1, 255); } };
    for (int j = 0; j < Y; j++) for (int i = 0; i < X; i++) { size_t q = size_t(j) * X + i; if (i + 1 < X) test(q, q + 1, i, j, i ? q - 1 : q, i + 2 < X ? q + 2 : q + 1); if (j + 1 < Y) test(q, q + X, i, j, j ? q - X : q, j + 2 < Y ? q + 2 * X : q + X); }
    return k;
  }
  static void png(const std::string &fn, const std::vector<uint8_t> &rgb, int w, int h) {
    static uint32_t T[256]; if (!T[1]) for (uint32_t i = 0; i < 256; i++) { uint32_t c = i; for (int k = 0; k < 8; k++) c = c & 1 ? 0xedb88320u ^ (c >> 1) : c >> 1; T[i] = c; }
    FILE *f = std::fopen(fn.c_str(), "wb"); if (!f) { std::fprintf(stderr, "cannot write %s\n", fn.c_str()); std::exit(1); } auto be = [](std::vector<uint8_t> &o, uint32_t v) { for (int s = 24; s >= 0; s -= 8) o.push_back(v >> s); };
    auto chunk = [&](const char *n, const std::vector<uint8_t> &d) { std::vector<uint8_t> o; be(o, d.size()); for (int i = 0; i < 4; i++) o.push_back(n[i]); o.insert(o.end(), d.begin(), d.end()); uint32_t c = ~0u; for (size_t i = 4; i < o.size(); i++) c = T[(c ^ o[i]) & 255] ^ (c >> 8); be(o, ~c); std::fwrite(o.data(), 1, o.size(), f); };
    std::vector<uint8_t> raw; raw.reserve(size_t(h) * (w * 3 + 1)); for (int y = 0; y < h; y++) { raw.push_back(0); raw.insert(raw.end(), rgb.begin() + size_t(y) * w * 3, rgb.begin() + size_t(y + 1) * w * 3); }
    std::vector<uint8_t> z{0x78, 1}; for (size_t i = 0; i < raw.size(); i += 65535) { size_t n = std::min<size_t>(65535, raw.size() - i); z.push_back(i + n == raw.size()); z.push_back(n); z.push_back(n >> 8); z.push_back(~n); z.push_back(~n >> 8); z.insert(z.end(), raw.begin() + i, raw.begin() + i + n); }
    uint32_t a = 1, b = 0; for (uint8_t c : raw) { a = (a + c) % 65521; b = (b + a) % 65521; } be(z, b << 16 | a);
    std::vector<uint8_t> hd; be(hd, w); be(hd, h); for (uint8_t c : {8, 2, 0, 0, 0}) hd.push_back(c); std::fwrite("\x89PNG\r\n\x1a\n", 1, 8, f); chunk("IHDR", hd); chunk("IDAT", z); chunk("IEND", {}); std::fclose(f);
  }
};
} // namespace mf
