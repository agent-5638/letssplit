# SPDX-License-Identifier: GPL-3.0-only
"""Generate the U4 package approximation in millimetres using CadQuery.
Dimensions from TI RWB0012A, https://www.ti.com/lit/ds/symlink/tusb320lai.pdf
"""
import cadquery as c
from pathlib import Path
w = lambda: c.Workplane('XY')
a = c.Assembly(name='TI_RWB0012A')
body = w().box(1.6, 1.6, 0.375, centered=(True, True, False)).translate((0, 0, 0.025)).edges('>Z').fillet(0.018)
mark = w().center(-0.524, 0.51).circle(0.095).extrude(0.012).translate((0, 0, 0.388))
body = body.cut(mark)
for i, (x, y) in enumerate([(-0.55, 0.2), (-0.55, -0.2)] + [(x, -0.65) for x in [-0.6, -0.2, 0.2, 0.6]] + [(0.55, -0.2), (0.55, 0.2)] + [(x, 0.65) for x in [0.6, 0.2, -0.2, -0.6]], 1):
    p = w().center(x, y).box(*((0.5, 0.2) if abs(x) == 0.55 else (0.2, 0.3)), 0.13, centered=(True, True, False))
    if i == 1:
        p = w().polyline([(-0.8, 0.1), (-0.3, 0.1), (-0.3, 0.2), (-0.45, 0.3), (-0.8, 0.3)]).close().extrude(0.13)
    body = body.cut(p)
    a.add(p, name=f'Pin_{i}', color=c.Color(0.76, 0.76, 0.74))
a.add(body, name='Mold', color=c.Color(0.145, 0.15, 0.16))
a.add(mark.intersect(w().box(3, 3, 0.397, centered=(True, True, False))), name='Pin_one_marker', color=c.Color(0.78, 0.765, 0.69))

if __name__ == "__main__":
    a.save(str(Path(__file__).with_suffix(".step")))
