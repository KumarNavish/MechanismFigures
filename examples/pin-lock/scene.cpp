#include "mf.hpp"
#include <algorithm>
using namespace mf;
// Section through a 5-pin lock. Plug axis along x, plug top (shear line) at z = R. Lengths in one common unit.
// Joint height of pair i = height of key cut + length of key pin; the plug can turn only if this equals R five times.
const float R = 2.0f, r = .40f, P = 1.3f, X0 = 1.0f, LEN = 7.2f, DRV = 1.5f, TOP = R + 2.75f, WALL = .55f, D = 2.9f, ERR = .62f;
const float KEYPIN[5] = {1.35f, 2.25f, 1.75f, 2.6f, 1.55f};
const int BAD = 2;

void lock(const char* name, float err, float turn) {
    Scene s(59, 52, -108, 14); s.ground = false;
    s.camera({2.35f, .8f, 1.05f}, 5.05f);
    float cut[5]; for (int i = 0; i < 5; i++) cut[i] = R - KEYPIN[i] + (i == BAD ? err : 0);
    auto bores = [](V p) { float d = 1e9f; for (int i = 0; i < 5; i++) d = std::min(d, std::hypot(p.x - X0 - P * i, p.y) - r - .04f); return d; };
    auto body = [&](V p) {
        float b = std::max({-p.x, p.x - LEN, -p.y - .3f, p.y - D, -R - WALL - p.z, p.z - TOP});
        float hole = std::max({bores(p), -p.z, p.z - TOP + .3f});
        return std::max({b, R + .05f - std::hypot(p.y, p.z), -hole});
    };
    int b = s.add(sdf(body, {-.1f, -.4f, -R - WALL - .1f}, {LEN + .1f, D + .1f, TOP + .1f}, 400), {.color = CONTEXT, .gloss = 0, .cap = [](V) { return CONTEXT; }}); s.cut(b, {{{0, 0, 0}, {0, -1, 0}}});
    auto plug = [&](V p) {
        float b = std::max({-p.x - .0f, p.x - LEN, -p.y - .3f, std::hypot(p.y, p.z) - R});
        return std::max(b, -std::max(bores(p), -p.z - .9f));
    };
    auto T = [&](Mesh m) { return m.rotate({1, 0, 0}, -turn, {0, 0, 0}); };
    int g = s.add(T(sdf(plug, {-.1f, -.4f, -R - .1f}, {LEN + .1f, R + .1f, R + .1f}, 400)), {.color = WHITE, .gloss = 0, .cap = [](V) { return WHITE; }}); s.cut(g, {{{0, 0, 0}, rot({0, -1, 0}, {1, 0, 0}, -turn)}});
    // key: a flat blade with five cuts and an oval head
    std::vector<std::array<float, 2>> k = {{LEN - .5f, -1.45f}, {LEN - .1f, -.9f}, {X0 + 4 * P + .3f, cut[4]}};
    for (int i = 4; i >= 0; i--) { k.push_back({X0 + P * i + .2f, cut[i]}); k.push_back({X0 + P * i - .2f, cut[i]}); }
    k.push_back({.1f, .75f});
    for (int q = 0; q <= 60; q++) { float a = (28 + 304 * q / 60.f) * 3.14159265f / 180; k.push_back({-1.75f + 1.2f * std::cos(a), -.25f + 1.75f * std::sin(a)}); }
    Mesh key = extrude(k, -.16f, .16f).rotate({1, 0, 0}, 90, {0, 0, 0});
    s.add(T(key), {.color = SAND, .unlit = true});
    for (int i = 0; i < 5; i++) {
        float x = X0 + P * i, j = cut[i] + KEYPIN[i], g = .025f; bool bad = i == BAD && err != 0;
        float z = cut[i] + .02f, t = j - g; Mesh a = revolve({{0, z}, {.12f, z}, {r, z + .28f}, {r, t}, {0, t}}).move({x, 0, 0});
        s.add(T(a), {.color = bad && err > 0 ? RED : GOLD});
        s.add(cyl({x, 0, j + g}, {x, 0, j + DRV}, r), {.color = bad && err < 0 ? RED : BLUE});
        std::vector<V> h; float z0 = j + DRV + .05f, z1 = TOP - .33f;
        for (int q = 0; q <= 120; q++) { float t = q / 120.f, w = t * 2 * 3.14159265f * 4; h.push_back({x + .27f * std::cos(w), .27f * std::sin(w), z0 + (z1 - z0) * t}); }
        s.add(tube(h, .045f), {.color = hex(0x4c6690), .outline = 0});
    }
    // shear line: the top of the plug, drawn over the section and round the front of each pin
    std::vector<V> line;
    for (int q = 0; q <= 900; q++) { float x = LEN * q / 900, y = 0; for (int i = 0; i < 5; i++) { float dx = x - X0 - P * i; if (std::abs(dx) < r) y = -std::sqrt(r * r - dx * dx); } line.push_back({x, y, R}); }
    s.add(tube(line, .05f), {.color = INK, .unlit = true, .outline = 0});
    s.mark("bad", {X0 + P * BAD, -r, R});
    s.render(name);
}
int main() { lock("right", 0, 38); lock("deep", -ERR, 0); lock("shallow", ERR, 0); }
