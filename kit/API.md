# The kit in one page

Two files: `scene.cpp` builds the 3D scenes with `mf.hpp`, `figure.py` lays them out with `mf.py`.

```bash
python3 <repo>/kit/mf.py sketch ideas.cpp    # draft of every scene in the file, side by side, a few seconds
python3 <repo>/kit/mf.py turn scene.cpp name # one scene from nine directions, to find the camera that hides nothing
python3 figure.py --draft                    # the whole figure, fast
python3 figure.py                            # final, 10 to 30 s for each scene: figure.pdf (vector text), figure.png, figure-review.png
```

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
`s.render("name")` comes last. Several scenes can be in one file. Data files: read `"../data.csv"`.

## figure.py

```python
import sys; sys.path.insert(0, "<repo>/kit"); import mf
fig = mf.Figure(180, 90)                                   # mm
a = fig.scene("scene.cpp", "name", x, y)                   # x, y in mm from the top left
fig.text(5, 7, "The state", 11, mf.INK, "bold"); fig.text(5, 13, "What happens in it", 8.5)
a.label("mark", "words", dx=6, dy=-6, color=mf.BLUE)       # dx, dy in mm, dy down; leader=False for no line; ha, va, size, weight
a.at((x, y, z))                                            # page position of any 3D point; label() takes points too
a.axis((0, 0, 0), (4, 0, 0), ["0", "1", "2"], "steps", dy=3.5)   # numbers along a 3D line
fig.text(x, y, "$\\eta S$", color=mf.INK, ha="left", size=7.5, weight="bold")
fig.link(p, q, bend=0.2)                                   # flat arrow: then, becomes
ax = fig.plot(x, y, w, h)                                  # matplotlib axes, styled
fig.save()
```

Write √, ≤, ÷ and Greek letters as plain characters; use `$...$` for italics and indices. Words may contain `\n`. In C++, `y0 y1 j0 j1` are taken by the maths library.

The last lines printed are possible layout faults. Look at each: words on a coloured face can be right, words on an edge are not. `figure-review.png` shows the figure, the figure without words, and greyscale.
