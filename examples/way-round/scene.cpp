// Loss of the networks in one plane of parameter space, height = log loss, with the straight way and the way round lying on it.
#include "mf.hpp"
#include <algorithm>
using namespace mf;
int main() {
    Table map = load("map"), curve = load("curve"); const float H = 2.4f, top = *std::max_element(map.z.begin(), map.z.end()), x0 = -1.6f, x1 = 1.6f, y0 = -.9f, y1 = 1.6f;
    auto z = [&](float l) { return H * std::log(l / .009f) / std::log(top / .009f); };             // height: logarithm of the loss
    auto h = [&](float x, float y) { return z(map.at((x - x0) / (x1 - x0), (y - y0) / (y1 - y0))); };
    Scene s(114, 67, 58, 38); s.ground = false; std::vector<float> lev; for (int i = 1; i < 16; ++i) lev.push_back(H * i / 16);
    const Ramp land = {hex(0xffffff), hex(0xd6e6f8), hex(0x9cc0ea), hex(0x5f93d6)}; auto col = [=](V p) { return ramp(land, p.z / H); };
    s.add(solid_under(h, {x0, y0}, {x1, y1}, -.12f, 240), {.paint = surface_and_wall(h, isolines(col, [=](V p) { return h(p.x, p.y); }, lev, .008f, WHITE)), .gloss = .03f});
    auto on = [&](float x, float y) { return V{x, y, h(x, y) + .02f}; }; std::vector<V> a, b;
    for (int i = 0; i < curve.rows; ++i) { a.push_back(on(curve(i, 0), curve(i, 1))); b.push_back(on(-1 + 2.f * i / (curve.rows - 1), 0)); }
    s.add(tube(b, .025f), {.color = RED}); s.add(tube(a, .025f), {.color = GREEN});
    for (V p : {a.front(), a.back()}) s.add(sphere(p, .075f), {.color = GOLD});
    s.mark("one", a.front()); s.mark("two", a.back()); s.mark("over", b[b.size() / 2]); s.mark("round", a[a.size() / 2]); s.render("scene");
}
