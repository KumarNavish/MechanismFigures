// All solutions of one equation in three unknowns form a plane. Blow up a ball around zero until it touches the plane: round, or with corners on the axes.
#include "mf.hpp"
using namespace mf;
int main() {
    const V a = norm({.42f, .30f, 1.0f}); const float b = .95f;
    for (int q : {2, 1}) {
        Scene s(56, 54, -58, 16); s.ground = false; s.frame_box({-1.15f, -1.15f, -1.1f}, {1.25f, 1.25f, 1.3f}); const float r = q == 1 ? b / a.z : b; Mesh m;
        if (q == 1) { const V X{r, 0, 0}, Y{0, r, 0}, Z{0, 0, r}; for (int i : {1, -1}) for (int j : {1, -1}) for (int k : {1, -1}) m.tri(X * float(i), Y * float(j), Z * float(k)); } else m = sphere({}, r, 96);
        s.add(m, {.color = hex(0x5f93e0), .gloss = .05f});
        const V e = norm(cross(a, {1, 0, 0})), g = cross(e, a), c = a * (b + .012f) + V{.12f, .1f, 0} * 0; const float S = 1.05f; Mesh w; w.quad(c - e * S - g * S, c + e * S - g * S, c + e * S + g * S, c - e * S + g * S);
        s.add(w, {.color = ORANGE, .opacity = .28f}); const V t = q == 1 ? V{0, 0, r} : a * b; s.add(sphere(t + a * .02f, .075f), {.color = RED});
        for (V d : {V{1, 0, 0}, V{0, 1, 0}, V{0, 0, 1}}) for (float k : {-1.f, 1.f}) if (d.z * k <= 0 || q == 2) s.add(cyl(d * k * (d.z > 0 ? b : r), d * k * 1.38f, .011f), {.color = INK, .outline = 0});
        s.mark("touch", t); s.mark("wall", c + e * S * .62f + g * S * .55f); s.mark("one", {1.38f, 0, 0}); s.mark("two", {0, 1.38f, 0}); s.mark("three", {0, 0, -1.38f}); s.render(q == 1 ? "l1" : "l2");
    }
}
