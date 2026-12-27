# SPDX-License-Identifier: GPL-3.0-only
"""Rebuild the U2 STEP approximation with CadQuery 2.7.0.

Reconstructed from the project's W25Q16JVUXIQ.step. See the Winbond UX
drawing linked in README.md. Dimensions are in mm, with the PCB at Z=0.
"""
from pathlib import Path

import cadquery as cq

WIDTH, DEPTH, HEIGHT = 3.0, 2.0, 0.55
STANDOFF = 0.05
LEAD_LENGTH, LEAD_WIDTH, LEAD_HEIGHT = 0.45, 0.25, 0.10
PITCH = 0.50
DOT_DIAMETER, DOT_DEPTH = 0.24, 0.06


def build():
    package = cq.Assembly(name="W25Q16JVUXIQ")
    body = (
        cq.Workplane("XY", origin=(0, 0, STANDOFF))
        .box(WIDTH, DEPTH, HEIGHT - STANDOFF, centered=(True, True, False))
        .faces(">Z").workplane()
        .center(-WIDTH / 2 + 0.32, DEPTH / 2 - 0.28)
        .hole(DOT_DIAMETER, DOT_DEPTH)
    )
    package.add(body, name="Mold", color=cq.Color(0.105, 0.110, 0.130))

    # From above, pin 1 is at the upper left and pin 5 at the lower right.
    for side in (-1, 1):
        x = side * (WIDTH - LEAD_LENGTH) / 2
        for row in range(4):
            y = (row - 1.5) * PITCH
            pin = 4 - row if side == -1 else 5 + row
            contact = cq.Workplane("XY", origin=(x, y, 0)).box(
                LEAD_LENGTH, LEAD_WIDTH, LEAD_HEIGHT, centered=(True, True, False)
            )
            package.add(contact, name=f"Pin_{pin}", color=cq.Color(0.75, 0.74, 0.72))
    return package


if __name__ == "__main__":
    build().export(str(Path(__file__).with_suffix(".step")))
