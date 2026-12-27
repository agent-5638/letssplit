# Let’s Split • RP2040 • R0

> [!WARNING]
> **Work in progress. Do not fabricate or power this revision.**
> Both halves have routing for the current schematic. The protected power input and inter-half link are still missing.

KiCad 10 design study, checked with 10.0.8.

Open Left.kicad_pro, Right.kicad_pro, Port.kicad_pro or Plate.kicad_pro. Keep the surrounding directory intact for the local RPI_COMPILED footprint library. Other footprints use the standard KiCad libraries. Schematics use embedded, numbered passive pin blocks for connectivity review. Electrical pin types have yet to be assigned, so ERC cannot validate power or signal direction. The CSV files list pad assignments.

## 3D models

Install the KiCad 10 3D libraries (Gentoo package `sci-electronics/kicad-packages3d`). Check that `KICAD10_3DMODEL_DIR` points to the directory containing the `.3dshapes` folders. The RP2040 uses the generic QFN-56 package from KiCad. The USB-C and FFC receptacles use their connector-specific models. The 48 plate-mounted switches use the unmodified [KiSwitch Cherry MX Plate STEP model](https://github.com/kiswitch/kiswitch/blob/aefcf65038d48d2666ff14530d482be3c350fa6e/library/3dmodels/3d-library.3dshapes/SW_Cherry_MX_Plate.stp) under its [MIT license](Models/LICENSE-KiSwitch.txt). Keep Models beside the board files. The offset aligns the center post and seats the feet on the PCB. Keycaps are separate and are not included. Changes to the stock footprint from a library update may reset the model assignment.

## Shared schematics

Open the schematic from either keyboard project. The root sheet holds R8, which pulls HAND high on the left and low on the right. Double-click Common to see the connectors, USB resistors and mounting holes. Open Matrix, Controller or Power from there. All four shared sheets use global labels to connect nets within each project.

Edit shared files from one project at a time. Save and close it before opening the other half so an older copy cannot overwrite the changes. After changing shared circuitry, update both layouts separately and check the footprint links before applying changes. Keep the four shared files alongside both root sheets.

## Fit first
Print Fit.pdf at actual size. Left and Right use the V2 switch grid normalised to exactly 19.05 mm pitch. The case outline, five mounting points, diodes and connectors are new. No stock V2 case fit is assumed. Plate.kicad_pcb is a separate 1.5 mm plate for either half. Check clip fit and inside corner radii with a sample switch before cutting. Verify spacer height, solder tail clearance, cable boots and bottom insulation separately.

Each half measures 114.3 × 89.2 mm including the 13 mm strip. The main PCB is 1.6 mm. Two separate 23 × 12 mm Port boards occupy the rear corners of each half. Place their component sides up, USB mouths flush with the side edges, each centred 6.5 mm from the rear. Rotate the Port layout clockwise 90° for the left edge and counterclockwise 90° for the right. Two M2 screws per port transfer load to the base. Allow space for screw heads and for milling relief at the inside corners.

## Electrical draft
- U3 RP2040, U2 W25Q128, X1 12 MHz. GP0–5 columns, GP6–9 rows. SW pin 2 to diode anode, cathode to row. GP10 hand strap high on left, low on right. GP11 reserved for serial. TP1 BOOT and TP2 RUN can be grounded via TP3 for service once completed.
- Both halves use two copper layers with ground pours and stitching vias. The matrix connects to U3. The flash, oscillator, regulator, decoupling, test points, hand strap and host USB signals are routed. Check the RP2040 exposed-pad via treatment with the board house.
- Host D+ and D− stay on the front layer without vias. Each line measures 28.910 mm on Left and 48.393 mm on Right, summing trace centerlines from J1 to the series resistor and from there to U3. These figures exclude the resistor itself, ribbon and Port board. Review impedance, return paths, regulator thermals and decoupling before manufacture.
- J1 is the outer computer port on each main board. J2 faces the other half. Both use a common passive Port board. Its J1 is USB-C and J2 is an FH12. Same-side FFC with opposing bottom-contact sockets is intended to map port pins 1–6 to main 6–1 respectively (VBUS, CC2, D+, D−, CC1, GND). Verify with continuity tests before applying power. Socket centres are only 7.2 mm apart. Select the ribbon and validate insertion depth, stiffeners, latch access and slack before freezing placement. Relocate the main socket if necessary.
- The Port PCB routes the connector contacts only. The main boards include host CC pull-downs. PC_5V, LINK_5V and SYS_5V are deliberately separate. Add ESD protection, reverse-current isolation and current limiting. The inner USB-C transport and role detection are still undecided. Do not tie VBUS rails together or connect serial GPIO directly to USB data contacts. A computer plugged into either inner socket must be a design test case. Validate every cable combination and both orientations, including two hosts and an unpowered half. No firmware included.

## Checks and sources
Checks/ contains error-level KiCad reports. Port, Left and Right have zero unconnected items. The full main-board checks still flag library lookups, silkscreen clearance, connector mechanical pads and differences between schematic symbols and PCB footprints or fields. Single-ended design stubs that have no counterpart do not appear in that count. No signal-integrity, USB compliance, electrical or physical prototype tests have been performed. Review the project rules including 0.15 mm clearance, 0.18 mm copper-to-hole clearance and 0.25 mm via drills with your fabricator.

Original grid extracted from lets_split/lets_split.kicad_pcb in https://github.com/climbalima/let-s-Split-v2 (License-V2.txt). Switch footprints replaced with standard MX plate-mount parts. Controller footprints and pin assignments adapted from Raspberry Pi Minimal R3 S1 https://datasheets.raspberrypi.com/rp2040/Minimal-KiCAD.zip (License-RPi.txt). The reference layout has been changed. Standard footprints from https://www.kicad.org/libraries/ under KiCad library terms.

## Port routing review

![USB-C data traces](Port-compact.svg)

This experimental layout keeps the pair together for 8.390 mm from J2, then splits around the USB-C pads. Both data lines and VBUS stay on the front. A filled GND zone on the back provides a continuous reference under the data pair.

| J1 contacts | D+ from J2.3 | D− from J2.4 |
| --- | ---: | ---: |
| A6 and A7 | 13.399 mm | 13.399 mm |
| B6 and B7 | 11.092 mm | 11.092 mm |

The A6–B6 bridge measures 3.477 mm and A7–B7 measures 2.307 mm. Measurements follow KiCad trace centerlines between pad centers. The unused branches differ in length. The pad shapes, connector contacts, ribbon and stackup affect the actual delays and impedance. No signal integrity simulation or hardware tests have been performed.

KiCad 10.0.8 found no Port errors or unconnected items. The full check retains the previous warnings about two J2 silkscreen elements, four library lookups, two mounting-hole BOM flags and four unused pads.

## License

This project is licensed under the [GNU General Public License, version 3 only](LICENSE) (GPL-3.0-only).

Third-party materials retain their original terms. See the MIT notices for [Let’s Split V2](License-V2.txt) and [Raspberry Pi](License-RPi.txt), and the [KiCad library license](https://www.kicad.org/libraries/license/).
