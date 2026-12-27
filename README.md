# Let’s Split • RP2040 • R0

> [!WARNING]
> **Work in progress. Do not fabricate or power this revision.**
> The new power paths and dual-role link are untested. This revision needs firmware, electrical review and a current-limited bench test before connection to a computer.

KiCad 10 design study, checked with 10.0.8.

Open Left.kicad_pro, Right.kicad_pro, Port.kicad_pro or Plate.kicad_pro. Keep the surrounding directory intact for the local RPI_COMPILED footprint library. Other footprints use the standard KiCad libraries. Schematics use embedded symbols with passive pins. Electrical pin types have yet to be assigned, so ERC cannot validate power or signal direction. The CSV files list pad assignments.

## 3D models

The [U2 generator](Models/W25Q16JVUXIQ.py) was reconstructed from the bundled flash model. Both use GPL-3.0-only. With CadQuery 2.7.0 installed, run `python3 Models/W25Q16JVUXIQ.py` from the project root to replace the adjacent STEP file.

U4 on both halves uses `Models/TUSB320LAIRWBR.step`, a local approximation based on [TI drawing RWB0012A](https://www.ti.com/lit/ds/symlink/tusb320lai.pdf#page=35). The body is 1.6 mm square with 0.4 mm maximum height. The dot marks pin 1. The [CadQuery source](Models/TUSB320LAIRWBR.py) and generated U4 model use the project license (GPL-3.0-only). They use package dimensions only and contain no TI drawing or vendor CAD file. Keep the local model assignment when refreshing footprints.

Install the KiCad 10 3D libraries (Gentoo package `sci-electronics/kicad-packages3d`). Check that `KICAD10_3DMODEL_DIR` points to the directory containing the `.3dshapes` folders. The RP2040 uses the generic QFN-56 package from KiCad. The USB-C and FFC receptacles use their connector-specific models. The 48 plate-mounted switches use the unmodified [KiSwitch Cherry MX Plate STEP model](https://github.com/kiswitch/kiswitch/blob/aefcf65038d48d2666ff14530d482be3c350fa6e/library/3dmodels/3d-library.3dshapes/SW_Cherry_MX_Plate.stp) under its [MIT license](Models/LICENSE-KiSwitch.txt). Keep Models beside the board files. The offset aligns the center post and seats the feet on the PCB. U2 uses a project-local STEP approximation generated from the Winbond UX drawing. Its 3 × 2 mm footprint uses 0.5 mm pitch. Keep the central strip insulated and verify the land pattern, stencil and tenting with the assembler. Keycaps are separate and are not included. Changes to the stock footprint from a library update may reset the model assignment.

## Shared schematics

Open the schematic from either keyboard project. The root sheet holds R8, which pulls HAND high on the left and low on the right. Double-click Common to see all 118 shared components on one A2 sheet. Follow the wires from the two connectors on the left through the RP2040 to the flash and key matrix on the right. HAND runs through the sheet pin to GPIO10.

Edit shared files from one project at a time. Save and close it before opening the other half so an older copy cannot overwrite the changes. After changing shared circuitry, update both layouts separately and check the footprint links before applying changes. Keep Common.kicad_sch alongside both root sheets.

## Fit first
Print Fit.pdf at actual size. Left and Right use the V2 switch grid normalised to exactly 19.05 mm pitch. The case outline, five mounting points, diodes and connectors are new. No stock V2 case fit is assumed. Plate.kicad_pcb is a separate 1.5 mm plate for either half. Check clip fit and inside corner radii with a sample switch before cutting. Verify spacer height, solder tail clearance, cable boots and bottom insulation separately.

Each half measures 114.3 × 89.2 mm including the 13 mm strip. The main PCB is 1.6 mm. Check underside clearance for the new back-mounted parts and insulation from the case. Two separate 23 × 12 mm Port boards occupy the rear corners of each half. Place their component sides up, USB mouths flush with the side edges, each centred 6.5 mm from the rear. Rotate the Port layout clockwise 90° for the left edge and counterclockwise 90° for the right. Two M2 screws per port transfer load to the base. Allow space for screw heads and for milling relief at the inside corners.

## Electrical draft
- U3 RP2040, U2 W25Q16JVUXIQ (2 MiB), X1 12 MHz. GP0–5 columns, GP6–9 rows. SW pin 2 to diode anode, cathode to row. GP10 hand strap high on left, low on right. GP11 reserved for serial. TP1 BOOT and TP2 RUN can be grounded via TP3 for service once completed.
- Both halves use four copper layers with ground pours and stitching vias. The matrix connects to U3. The flash, oscillator, regulator, decoupling, test points, hand strap and host USB signals are routed. Check the RP2040 exposed-pad via treatment with the board house.
- Host D+ and D− stay on the front layer without vias. Each line measures 28.910 mm on Left and 48.393 mm on Right, summing trace centerlines from J1 to the series resistor and from there to U3. These figures exclude the resistor itself, ribbon and Port board. Review impedance, return paths, regulator thermals and decoupling before manufacture.
- J1 is the outer computer port on each main board. J2 faces the other half. Both use a common passive Port board. Its J1 is USB-C and J2 is an FH12. Same-side FFC with opposing bottom-contact sockets is intended to map port pins 1–6 to main 6–1 respectively (VBUS, CC2, D+, D−, CC1, GND). Verify with continuity tests before applying power. Socket centres are only 7.2 mm apart. Select the ribbon and validate insertion depth, stiffeners, latch access and slack before freezing placement. Relocate the main socket if necessary.
- Each Port board carries PESD5V0X1BL clamps on D+ and D−. The two PC CC pull-downs remain on the main board. The link CC pins go to U4. No USB Power Delivery negotiation is implemented.

## Inter-half USB and power

Use a USB 2.0 data-capable C-to-C cable between the two inner sockets. The outer sockets each connect to the local RP2040 native USB controller. The intended operating modes are below. No firmware is included.

| Outer cables | Intended link behavior |
| --- | --- |
| Neither | Both halves are off. |
| Left or right only | The powered side detects the other half’s unpowered sink termination and can supply the link after the upstream power budget is confirmed. |
| Both | Both native USB ports remain available. U4 negotiates the link roles independently of the hand strap. Connecting another PC should leave an existing inner session active. |

The inner cable uses a separate PIO USB full-speed interface. It carries no raw UART signals. The link role does not select which PC receives keystrokes. Keep keystrokes on their assigned host unless explicitly switched. If the sourcing PC disconnects, expect role renegotiation and possible loss of the link during the transition.

F1 is a 1206 resettable fuse on PC_5V. Select a 0.5 A hold part after checking its voltage rating, resistance and trip curve. D25 and D26 Schottky-OR LOCAL_5V and LINK_5V into SYS_5V for the LDL1117S33R. U5 separately switches LOCAL_5V to LINK_5V. R11 sets a nominal limit around 223 mA. The logic permits sourcing only with U4 ID low and GP19 low. R14 pulls GP19 high during reset. This arrangement shares ground and provides no galvanic isolation. The higher rail may power the load even with two PC cables attached.

### Firmware contract

| RP2040 | Function |
| --- | --- |
| GP12, GP13 | PIO D+, D− through R15 and R16 (27 Ω). |
| GP14 | Drive high through R17 (1.5 kΩ) only for device attachment with valid link VBUS. Otherwise use high impedance. |
| GP15, GP18 | Drive both low through R18 and R19 (15 kΩ) for host D− and D+ termination. Otherwise use high impedance. |
| GP16, GP20 | Local and link VBUS presence through 22 kΩ / 27 kΩ dividers. Disable internal pulls. |
| GP17 | U4 ID. Low indicates a source connection. High alone does not establish a sink connection. |
| GP19 | Source inhibit. Keep high until local VBUS, upstream authorization and the link role allow sourcing. |
| GP21 | Active-low U5 fault. Inhibit sourcing on a fault. |

Keep both data pins and unused terminations high impedance with internal pulls disabled until the role is known. Disable the native USB pull-up without local VBUS. Monitor detach, brownout, suspend and fault states. Release the link on fault and re-evaluate power before enabling either role. Verify the peer before accepting input.

### Before release

- Verify startup timing with dead-battery Rd, USB current advertisement versus the actual current budget, inrush, VBUS discharge, voltage drop through the fuse, switch and diodes, reverse leakage, regulator stability and thermals. The present link has a restricted power budget. Do not treat it as a general-purpose Type-C source.
- Test both plug orientations, every connection order, simultaneous PC connections, loss of either supply, a computer on an inner socket, cable shorts and unpowered GPIO injection on isolated current-limited fixtures. Verify the host ports never source into one another. Evaluate added CC and VBUS surge protection. Validate the FFC contact mapping before power.
- Review the four-layer stackup (front, ground, inner routing, back), differential impedance and plane continuity with the fabricator. The link pair changes layers. Check skew including package and via effects. Verify the PIO interface with a USB analyzer. No interoperability or compliance claim is made.

Component references include the [Winbond UX drawing](https://www.mouser.com/datasheet/2/830/w25q16jv_spi_revg_03222018_plus-2487087.pdf#page=67), [TUSB320LAI](https://www.ti.com/lit/ds/symlink/tusb320lai.pdf), [TPS2553D](https://www.ti.com/lit/ds/symlink/tps2552d.pdf), [NOR gate](https://www.ti.com/lit/ds/symlink/sn74lvc1g02.pdf), [LDL1117](https://www.st.com/resource/en/datasheet/ldl1117.pdf), [Schottky diodes](https://assets.nexperia.com/documents/data-sheet/PMEG2010AEB.pdf) and [ESD diodes](https://assets.nexperia.com/documents/data-sheet/PESD5V0X1BL.pdf).

## Checks and sources
Checks/ contains error-level KiCad reports. Port, Left and Right have zero unconnected items. The full main-board checks still flag library lookups, silkscreen clearance, connector mechanical pads and differences between schematic symbols and PCB footprints or fields. Single-ended design stubs that have no counterpart do not appear in that count. No signal-integrity, USB compliance, electrical or physical prototype tests have been performed. Review the project rules including 0.15 mm clearance, 0.18 mm copper-to-hole clearance and 0.25 mm via drills with your fabricator.

Original grid extracted from lets_split/lets_split.kicad_pcb in https://github.com/climbalima/let-s-Split-v2 (License-V2.txt). Switch footprints replaced with standard MX plate-mount parts. Controller footprints and pin assignments adapted from Raspberry Pi Minimal R3 S1 https://datasheets.raspberrypi.com/rp2040/Minimal-KiCAD.zip (License-RPi.txt). The reference layout has been changed. Standard footprints from https://www.kicad.org/libraries/ under KiCad library terms.

## Port routing review

[Original routing study before the ESD additions](Port-compact.svg)

This experimental layout keeps the pair together for 8.390 mm from J2, then splits around the USB-C pads. Both data lines and VBUS stay on the front. A filled GND zone on the back provides a continuous reference under the data pair.

| J1 contacts | D+ from J2.3 | D− from J2.4 |
| --- | ---: | ---: |
| A6 and A7 | 13.399 mm | 13.399 mm |
| B6 and B7 | 11.092 mm | 11.092 mm |

The A6–B6 bridge measures 3.477 mm and A7–B7 measures 2.307 mm. Measurements follow KiCad trace centerlines between pad centers. The unused branches differ in length. The pad shapes, connector contacts, ribbon and stackup affect the actual delays and impedance. No signal integrity simulation or hardware tests have been performed.

KiCad 10.0.8 found no Port errors or unconnected items. The full check flags J2 silkscreen, footprint library lookups, mounting-hole BOM flags and unused pads.

## License

This project is licensed under the [GNU General Public License, version 3 only](LICENSE) (GPL-3.0-only).

Third-party materials retain their original terms. See the MIT notices for [Let’s Split V2](License-V2.txt) and [Raspberry Pi](License-RPi.txt), and the [KiCad library license](https://www.kicad.org/libraries/license/).
