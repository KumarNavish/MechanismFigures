// Run the real thing, many times, in seconds. One header, C++20, no dependencies. Read from Python with mf.run("sim.cpp").
//   #include "run.hpp"
//   int main() {
//     auto z = grid(600, 400, {0.01, 10}, {0, 1}, [](double x, double y) { return my_run(x, y); }, "logx");   // each pixel is one run, on all cores
//     save("map", z);                                            // d["map"] is a 400 x 600 array, row 0 at the lowest y
//     std::vector<double> path; ... save("path", path, 2);       // d["path"] has 2 columns
//   }
#pragma once
#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <functional>
#include <numbers>
#include <random>
#include <string>
#include <thread>
#include <vector>

struct Range { double lo, hi; };
struct Grid { int nx, ny; std::vector<double> z; };

// f(i) for i in 0..n-1, on all cores. Give each i its own random stream: Rng rng(seed + i).
template <class F> void parallel(int n, F f) {
  std::atomic<int> next{0}; std::vector<std::thread> pool;
  for (unsigned t = 0; t < std::max(1u, std::thread::hardware_concurrency()); ++t) pool.emplace_back([&] { for (int i; (i = next++) < n;) f(i); });
  for (auto& t : pool) t.join();
}

struct Rng {                                                   // small and fast; normal() has mean 0 and variance 1
  uint64_t s; explicit Rng(uint64_t seed) : s(seed) { s = bits() ^ (seed << 32 | seed >> 32); s = bits(); }
  uint64_t bits() { uint64_t z = (s += 0x9E3779B97F4A7C15ull); z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull; z = (z ^ (z >> 27)) * 0x94D049BB133111EBull; return z ^ (z >> 31); }
  double uniform() { return (bits() >> 11) * 0x1.0p-53; }
  int below(int n) { return int(uniform() * n); }
  double normal() { return std::sqrt(-2 * std::log(1 - uniform())) * std::cos(2 * std::numbers::pi * uniform()); }
};

inline double at(Range r, double t, bool log) { return log ? r.lo * std::pow(r.hi / r.lo, t) : r.lo + (r.hi - r.lo) * t; }

// One value for each pixel. axes: "", "logx", "logy" or "logx logy". f may return NAN for "it blew up".
template <class F> Grid grid(int nx, int ny, Range x, Range y, F f, const std::string& axes = "") {
  Grid g{nx, ny, std::vector<double>(size_t(nx) * ny)}; bool lx = axes.find("logx") != std::string::npos, ly = axes.find("logy") != std::string::npos;
  parallel(ny, [&](int j) { for (int i = 0; i < nx; ++i) g.z[size_t(j) * nx + i] = f(at(x, (i + 0.5) / nx, lx), at(y, (j + 0.5) / ny, ly)); });
  return g;
}

inline void save(const std::string& name, const std::vector<double>& v, int cols = 1) {
  std::string shape = cols > 1 ? std::to_string(v.size() / cols) + ", " + std::to_string(cols) : std::to_string(v.size()) + ",";
  std::string h = "{'descr': '<f8', 'fortran_order': False, 'shape': (" + shape + "), }"; h += std::string(63 - (10 + h.size()) % 64, ' ') + "\n";
  FILE* f = std::fopen((name + ".npy").c_str(), "wb"); uint16_t n = uint16_t(h.size());
  std::fwrite("\x93NUMPY\x01\x00", 1, 8, f); std::fwrite(&n, 2, 1, f); std::fwrite(h.data(), 1, h.size(), f); std::fwrite(v.data(), 8, v.size(), f); std::fclose(f);
}
inline void save(const std::string& name, const Grid& g) { save(name, g.z, g.nx); }
