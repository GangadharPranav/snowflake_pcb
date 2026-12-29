# Snowflake Rev B1 — Build Journal

Project log documenting design, verification, firmware, and manufacturing preparation for the **Snowflake Rev B1** wearable LED pendant.

---

## Entry 1 — Schematic Design & Charlieplexing Architecture (27 Dec 2026)

Designed the Rev B1 schematic in KiCad 10.0.6 around the Microchip **ATtiny406-MNR** (`VQFN-20-EP`, 3×3 mm) so all **30 yellow SMD LEDs** run off just 6 GPIOs (`PC3`, `PC0`, `PB3`, `PA7`, `PA4`, `PA2`) using Charlieplexing. Placed six `100 Ω` (`0402`) current-limiting resistors (`R1–R6`) so every active LED path sees `200 Ω` series resistance, added a `4.7 µF` decoupling capacitor (`C1`), front tactile button (`SW1` on `PB1`), Keystone `3000` CR1220 battery retainer (`BT1`), and three `0.75 mm` test/programming pads (`TP1` UPDI, `TP2` VCC, `TP3` GND).

Verified the schematic with **0 ERC errors and 0 warnings** (`checks/ERC.rpt`).

![Snowflake Rev B1 Schematic](docs/Snowflake-schematic.png)

---

## Entry 2 — PCB Outline, Tapered LED Layout & Routing (27 Dec 2026)

Repaired footprint links from the earlier compact Snowflake baseline and routed the 2-layer `0.8 mm` FR-4 board (`26.153 × 31.784 mm`, blue solder mask, white silkscreen, ENIG finish) with a `1.20 mm` plated hanging eye. Tapered the five LEDs per arm outward from the center using **6× 1206**, **6× 0805**, and **18× 0603** packages with all cathodes facing outward, keeping 39 SMD parts on the top side and only `BT1` on the back.

Ran full checks: **0 DRC violations, 0 unconnected pads, 0 footprint errors** (`checks/DRC.rpt`), `57` tented `0.20 mm` plated vias, and confirmed the `4.50 mm` central negative contact under `BT1` has no paste aperture.

![Snowflake Rev B1 Front 3D Render](docs/Snowflake-top.png)

---

## Entry 3 — Placement Map, Rear Assembly & Safety Review (27 Dec 2026)

Generated the Rev B1 assembly guide (`docs/Build-guide.pdf`) and placement map verifying all `D1–D30` arm numbering (starting with `D1–D5` on the top arm, clockwise in groups of five), `U1` pin 1 orientation, `SW1` position, `TP1–TP3` bench hookup pads, and `BT1` clip orientation on the rear side.

Kept only `BT1` on the bottom layer so factory SMT assembly can run single-sided on the top face (cutting setup costs significantly compared to double-sided assembly), with `BT1` hand-soldered afterward.

![Snowflake Rev B1 Placement and Wiring Map](docs/Snowflake-placement-map.png)

---

## Entry 4 — Firmware, Gerber Audit & Single-Sided BOM Optimization (28–29 Dec 2026)

Prepared the ATtiny406 firmware package in `firmware/`: a standalone `LED-walk.hex` diagnostic program to step `D1–D30` sequentially at ~6 steps/s over a current-limited 3.0 V bench supply (cell removed), plus `main.c` implementing 6 animated modes (Twinkle, Radial Bloom, Comet Spin, Spiral, Dual-Helix, Avalanche) at 1.25 MHz with ~0.75 s hold for deep sleep. Note: `main.c` has been syntax-checked only and still needs compilation and hardware testing once prototypes arrive.

Reconciled all 40 SMD placements 1:1 across `Schematic-netlist.xml`, `KiCad-positions.csv`, `LED-map.csv`, `Parts.csv`, and the Gerber/Excellon package (`checks/CAM-audit.txt`), generated single-sided JLCPCB upload CSVs (`BT1` removed), and compiled a priced 5-board prototype `BOM.csv` using verified India component listings alongside clearly flagged PCB/PCBA/shipping estimates pending live checkout quotes.

![Snowflake Rev B1 Rear 3D Render](docs/Snowflake-bottom.png)
