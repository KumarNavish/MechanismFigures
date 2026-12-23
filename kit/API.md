# The kit in one page

`sim.cpp` runs the real thing, `figure.py` draws it, `scene.cpp` builds what is in space. Most figures need the first two.

```bash
python3 figure.py          # figure.pdf (vector text), figure.png, figure-review.png (the figure, without words, in greyscale)
python3 figure.py --draft  # the same with fast 3D
python3 <repo>/kit/mf.py sketch ideas.cpp    # draft of every 3D scene in the file, side by side
python3 <repo>/kit/mf.py turn scene.cpp name # one scene from nine directions, to find the camera that hides nothing
```

## sim.cpp

```cpp
#include "run.hpp"
int main() {
  save("map", grid(600, 400, {1e-3, 10}, {0, 1}, [](double x, double y) { return my_run(x, y); }, "logx"));  // each pixel is one run, on all cores; NAN if it blew up
  std::vector<double> out(2 * n); parallel(n, [&](int i) { Rng rng(i); ... rng.uniform() rng.normal() rng.below(k) ... out[2 * i] = ...; });
  save("runs", out, 2);                                                                                    // 2 columns
}
```

`d = mf.run("sim.cpp")` compiles, runs and keeps the result: `d["map"]`, `d["runs"].T`. For matrices and eigenvalues, numpy inside `figure.py` is enough.

## figure.py

The usual page: `fig = mf.Paper(171, 60)`, the image as two or three scenes in the left two thirds, each with its verdict below in 9.5 pt, `ax = fig.panel(134, 4, 35, 40, ...)` for the proof. See `examples/marbles/figure.py`.

```python
import sys; sys.path.insert(0, "<repo>/kit"); import mf, numpy as np
d = mf.run("sim.cpp"); mf.ideas(first_picture, second_picture, ...)            # functions that draw on the axes they get: ideas.png, to choose from
fig = mf.Paper(171, 56)                                                        # mm: 171 for two ICML columns, 82 for one, 140 for NeurIPS
ax = fig.panel(12, 3, 60, 38, "step size $\\eta$", "loss", "(a) What it is", xscale="log", xlim=(1e-3, 1))   # plot area at x, y, w, h; leave 12 left, 14 below. Set the limits here.
```

| On a panel | |
|---|---|
| `mf.landscape(ax, f, levels=9, vmax=)` | f(x, y) as pale levels; paths stay in front |
| `mf.heat(ax, d["map"], vmin=, vmax=, log=True, bad="#fbe3df")` `mf.scale(ax, im, "steps", (1, 10, 100))` | one value for each run, and its colour scale at the right (leave 13 mm) |
| `mf.path(ax, x, y, mf.RED, arrows=2)` | a run: open circle at the start, a dot for each step, full circle at the end |
| `mf.theory(ax, x, y, "2/η", at=0.6, off=3)` | the prediction, dashed, with its name along it; off in points |
| `mf.forbid(ax, x, y, up=True)` | tints the side where theory says that nothing can be; same tint in all panels |
| `mf.along(ax, x, y, "words", at=0.6, color=mf.RED, off=4)` | words that follow a curve; off in points, negative for below |
| `mf.say(ax, x, y, "words", mf.RED, to=(x1, y1), halo=False)` | words at a data point, `to=` for a thin line; no halo on a coloured map |
| `fig.moment((top, low), x)` | one line through several panels at the instant when it happens |
| `ax.plot(x, y, "o", ms=5, color=mf.BLUE, mec="white", mew=0.6, zorder=7)` | measured dots, over the dashed theory |

Everything of matplotlib works on `ax`. Colours: `mf.BLUE RED GREEN ORANGE VIOLET GOLD INK`; maps `mf.LAND mf.HEAT mf.ramp("#ffffff", mf.BLUE)`.

`s = fig.scene("scene.cpp", "name", x, y, data=d)` places a 3D scene; in C++ `Table m = load("map")` reads an array of `d`: `m(row, column)`, or `m.at(u, v)` between the samples. `s.label("mark", "words", dx=6, dy=-6, color=mf.BLUE, leader=False)` writes at a named 3D point, dx and dy in mm, dy down. `fig.text(x, y, "(a) What it is", 8.5, ha="center")` writes at a place on the page. `s.at((x, y, z))` gives the page position of any 3D point.

`fig.save()` prints possible layout faults. Look at each: words on a coloured face can be right, words on an edge are not.

## scene.cpp

`Scene s(width_mm, height_mm, azim, elev)`: orthographic camera, z up. At azim -90, +x points right and +y away. It fits the scene to the panel by itself. In panels that the reader compares, call `s.frame_box(lo, hi)` with the same box: then size and view are the same. `s.camera(centre, mm_per_unit)` sets it by hand. `s.ground = false` removes the shadow on the floor, `s.floor_z` moves it.

`int id = s.add(mesh, {.color = BLUE, .opacity = 0.2f, ...})`

| Mesh | |
|---|---|
| `box(centre, size)` `sphere(c, r)` `cyl(a, b, r, r2)` | r2 = 0 makes a cone |
| `arrow(a, b, r, head)` `arrow(path, r, head)` `tube(path, r)` | the head is `5 * r` long by default; `smooth_path(points)` rounds a path |
| `wedge(centre, from, to, r)` | the angle between two directions, as a flat sector |
| `surface(f(u,v), nu, nv, thick)` | any parametric surface; `thick` makes it a closed shell |
| `solid_under(h(x,y), lo, hi, base)` | a landscape as a solid block |
| `revolve(profile)` `extrude(polygon, z0, z1)` | `std::vector<std::array<float, 2>>` of `{radius, height}` and `{x, y}` |
| `sdf(d(p), lo, hi, n)` | any implicit solid: `min` joins, `max` intersects, `max(a, -b)` cuts out |

Meshes have `.move(v)`, `.rotate(axis, degrees, about)`, `.scale(s, about)`, `.map(f(p))` for any deformation, and `a += b`. Vectors are `V{x, y, z}` with `+ - *`, `dot`, `cross`, `len`, `norm`, `lerp(a, b, t)` and `rot(v, axis, degrees)`.

| Look (write the fields in this order) | |
|---|---|
| `.color` | `BLUE ORANGE GREEN RED VIOLET GOLD INK`, light tints for regions and floors `SKY PEACH MINT ROSE LILAC SAND CONTEXT QUIET`, `WHITE`, or `hex(0x...)`. A colour is a `V`. |
| `.opacity` | below 1: glass, 0.1 to 0.3 |
| `.paint` | colour from position, `[](V p) { return ramp(VIRIDIS, f(p)); }`. Wrap it in `isolines(paint, g, {0.2, 0.4}, width, colour)` or `gridlines(paint, step, width, colour)`, widths in scene units. `surface_and_wall(h, top, wall)` paints a landscape and its sides differently. A flat picture is a `box` with a paint. Ramps: `VIRIDIS MAGMA BLUES DIVERGING` |
| `.unlit = true` | exact colour, for values read from colour |
| `.outline` | contour width in mm, 0 for none. Use 0 on thin lines and arrows. |
| `.gloss = 0` | for white sheets and painted surfaces |
| `.shadow` `.flip` `.cap` | `.cap` paints the cut face |

`s.cut(id, {{point, normal}})` removes the side to which the normal points and closes the section. Two planes remove a quarter.
`s.mark("name", point)` names a point for a label. `s.eye()`, `s.right()`, `s.up()` are the view directions: add `s.eye() * r` to put a mark on the visible side of a sphere or tube.
`s.render("name")` comes last. Several scenes can be in one file. Data: `load("name")`, see above, or read `"../data.csv"`.

## A figure without axes

`mf.Figure(180, 66)` is the same page in a sans-serif style for devices and objects, as in `examples/pin-lock`: `fig.text(5, 7, "Right key", 11, mf.INK, "bold")`, `a.axis((0, 0, 0), (4, 0, 0), ["0", "1", "2"], "steps", dy=3.5)` for numbers along a 3D line, `fig.link(p, q, bend=0.2)` for an arrow that means then or becomes, `fig.plot(x, y, w, h)` for plain axes.

Write √, ≤, ÷ and Greek letters as plain characters; use `$...$` for italics and indices. Words may contain `\n`. In C++, `y0 y1 j0 j1` are taken by the maths library.
