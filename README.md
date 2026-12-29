# Snowflake Rev B1 — Wearable PCB Pendant

Compact **26.15 × 31.78 mm** 2-layer FR-4 snowflake LED pendant driven by an **ATtiny406** (VQFN-20) and powered by a **CR1220** 3 V coin cell. **30 yellow SMD LEDs** (five per arm, tapered `1206` → `0805` → `0603`) are Charlieplexed across 6 GPIO pins, with a front tactile push-button for mode switching and deep sleep.

> **Status:** Engineering sample / pilot release (KiCad 10.0.6, 27 December 2026). KiCad ERC, DRC, and CAM checks passed; physical assembly, `main.c` compilation, optical brightness, battery life, and wearer safety testing are pending.

---

## Visual Overview & PCB Renders

| Front 3D Render (Blue Mask + White Silk) | Rear 3D Render (CR1220 Clip) |
| :---: | :---: |
| ![Snowflake Rev B1 Front 3D Render](docs/Snowflake-top.png) | ![Snowflake Rev B1 Rear 3D Render](docs/Snowflake-bottom.png) |

---

## Schematic Screenshot

![Snowflake Rev B1 Schematic](docs/Snowflake-schematic.png)

*(Full vector PDF: [`docs/Snowflake-Schematic.pdf`](docs/Snowflake-Schematic.pdf).)*

---

## Placement, Polarity & Wiring Diagram

![Snowflake Rev B1 Placement and Wiring Map](docs/Snowflake-placement-map.png)

### Pin Map & Wiring Table (ATtiny406)

All 30 LEDs are Charlieplexed across 6 pins (`L0`–`L5`) with six `100 Ω` (`0402`) current-limiting resistors (`R1`–`R6`), so every active LED path passes through two `100 Ω` resistors (`200 Ω` total). Only one LED is driven at a time.

| Net | ATtiny406 Pin | Series Resistor | Function |
| --- | --- | --- | --- |
| `L0` | `PC3` | `R1` (100 Ω) | Charlieplex line 0 (Arm 1 / `D1–D5` anode) |
| `L1` | `PC0` | `R2` (100 Ω) | Charlieplex line 1 (Arm 2 / `D6–D10` anode) |
| `L2` | `PB3` | `R3` (100 Ω) | Charlieplex line 2 (Arm 3 / `D11–D15` anode) |
| `L3` | `PA7` | `R4` (100 Ω) | Charlieplex line 3 (Arm 4 / `D16–D20` anode) |
| `L4` | `PA4` | `R5` (100 Ω) | Charlieplex line 4 (Arm 5 / `D21–D25` anode) |
| `L5` | `PA2` | `R6` (100 Ω) | Charlieplex line 5 (Arm 6 / `D26–D30` anode) |
| `BUTTON` | `PB1` | — | `SW1` momentary push-button to GND (internal pull-up) |
| `UPDI` | `PA0` | — | `TP1` programming pad |
| `VCC` / `GND` | Power rails | — | `TP2` (VCC), `TP3` (GND), `C1` (4.7 µF decoupling), `BT1` (CR1220 clip) |

Full per-LED coordinates, anode/cathode nets, and pad locations are in [`assembly/LED-map.csv`](assembly/LED-map.csv).

---

## Specifications

| Parameter | Value |
| --- | --- |
| Dimensions (incl. hanging eye) | `26.153 × 31.784 mm` (area `462.45 mm²`) |
| Stackup | 2-layer FR-4, `0.8 mm` nominal (`0.82 mm` incl. mask), `1 oz` copper |
| Finish / Colours | ENIG, blue solder mask, white silkscreen |
| Min Track Width / Clearance | `0.1200 mm` / `0.1201 mm` |
| Drills | `57 × 0.20 mm` plated vias (tented both sides) + `1 × 1.20 mm` plated hanging eye |
| Placements | `40` SMD parts (`39` Top / `1` Bottom `BT1`) + off-board `CR1220` cell |
| LEDs | `30 ×` yellow SMD (`6 × 1206`, `6 × 0805`, `18 × 0603`), cathodes facing outward |
| MCU | Microchip `ATTINY406-MNR` (VQFN-20-EP, `3 × 3 mm`, `0.4 mm` pitch) |

---

## 3D Assembly & Source CAD Note

This is a **PCB-only wearable pendant with no separate plastic enclosure or case**—the routed `0.8 mm` FR-4 board outline *is* the mechanical body.

- **Full electronics 3D assembly STEP:** [`docs/Snowflake-Assembly.step`](docs/Snowflake-Assembly.step) (contains PCB + SMD component models; coin cell and hanging jump ring omitted).
- **Source mechanical outline & PCB CAD:** [`hardware/Snowflake-compact.kicad_pcb`](hardware/Snowflake-compact.kicad_pcb) (`Edge.Cuts` layer, KiCad 10.0.6), with local footprints (`hardware/Snowflake.pretty/`) and component STEP models (`hardware/3dmodels/`). There is no separate Fusion 360 / FreeCAD / Onshape enclosure file.

---

## Repository Structure

```text
snowflake_pcb/
├── hardware/           # KiCad 10 project, schematic, PCB, DRU, footprints & 3D STEP models
├── manufacturing/      # Ready-to-upload Gerber ZIP and unpacked X2 Gerber/Excellon files
├── assembly/           # JLCPCB BOM/CPL CSVs (single- & double-sided), Parts.csv & LED-map.csv
├── firmware/           # ATtiny406 AVR C app (main.c), build scripts & LED-walk.hex fixture test
├── checks/             # KiCad ERC/DRC reports, board stats, drill report, CAM audit & netlists
├── docs/               # Renders, schematic PNG/PDF, placement map, Build-guide.pdf & full STEP
├── BOM.csv             # Priced 5-board prototype BOM with links (USD & INR)
├── JOURNAL.md          # Build log with screenshots
├── README.md
├── .gitignore
└── SHA256SUMS.txt
```

*Note: `docs/Build-guide.pdf` is the combined Rev B1 guide (Snowflake is on pages 1, 2, and 4).*

---

## Bill of Materials (5-Board Prototype Lot)

Full spreadsheet with notes and URLs: [`BOM.csv`](BOM.csv) (5-board minimum PCB fab lot).

| Part | Designator | Qty | Unit (USD) | Total (USD) | Total (INR) | Link |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| ATtiny406 (`ATTINY406-MNR`) | `U1` | 5 | $0.72 | $3.60 | ₹339.15 | [LCSC C617919](https://www.lcsc.com/product-detail/C617919.html) |
| 100 Ω 1% 0402 (`0402WGF1000TCE`) | `R1–R6` | 30 | $0.002 | $0.06 | ₹4.80 | [LCSC C25076](https://www.lcsc.com/product-detail/C25076.html) |
| 4.7 µF 16 V 0603 (`CL10A475KO8NNNC`) | `C1` | 5 | $0.018 | $0.09 | ₹8.40 | [LCSC C19666](https://www.lcsc.com/product-detail/C19666.html) |
| Tactile switch (`SKRKAHE020`) | `SW1` | 5 | $0.56 | $2.80 | ₹261.30 | [LCSC C202388](https://www.lcsc.com/product-detail/C202388.html) |
| CR1220 SMT clip (Keystone `3000`) | `BT1` | 5 | $0.43 | $2.15 | ₹200.10 | [Keystone 3000](https://www.keyelco.com/product.cfm/product_id/777) |
| Yellow 0603 LED (`XL-1608UYC-06FJ`) | `D3–D30` (18/bd) | 90 | $0.011 | $0.99 | ₹90.00 | [LCSC C7371901](https://www.lcsc.com/product-detail/C7371901.html) |
| Yellow 0805 LED (`XL-2012UYC`) | `D2–D27` (6/bd) | 30 | $0.012 | $0.36 | ₹33.00 | [LCSC C965814](https://www.lcsc.com/product-detail/C965814.html) |
| Yellow 1206 LED (`XL-3216UYC`) | `D1–D26` (6/bd) | 30 | $0.013 | $0.39 | ₹36.00 | [LCSC C965824](https://www.lcsc.com/product-detail/C965824.html) |
| CR1220 3 V coin cell (off-board) | `CELL` | 5 | $0.75 | $3.75 | ₹349.95 | [Panasonic CR1220](https://energy.panasonic.com/dam/master/pdf/en/datasheet/lithium/CR1220_Datasheet_EN.pdf) |
| 2-Layer PCB fab (`0.8 mm`, Blue, ENIG, 5 pcs)* | `PCB-FAB` | 1 lot | $19.00 | $19.00 | ₹1,779.59 | [JLCPCB PCB](https://jlcpcb.com/capabilities/pcb-capabilities) |
| Single-sided SMT assembly (Top 39 parts)* | `PCBA-SERVICE` | 1 lot | $27.46 | $27.46 | ₹2,571.97 | [JLCPCB PCBA](https://jlcpcb.com/capabilities/pcb-assembly-capabilities) |
| Courier shipping (excl. customs/GST)* | `SHIPPING` | 1 | $20.00 | $20.00 | ₹1,873.25 | [JLCPCB](https://jlcpcb.com/) |
| **Total (5-Board Prototype Lot)** | — | — | — | **$80.65** | **₹7,547.51** | — |

*\*Estimated PCB/PCBA/shipping lines — replace with live JLCPCB or LionCircuits checkout screenshots before final grant payout. Component prices reflect India catalog lookups (`ATTINY406-MNR` excl. Mouser ₹1,200 shipping; LEDs priced using generic equivalents); USD conversions use `₹93.66/USD` reference rate.*

---

## Manufacturing & Assembly Notes

1. **Gerbers:** Upload [`manufacturing/Snowflake_B1_Gerbers.zip`](manufacturing/Snowflake_B1_Gerbers.zip). Request **2-layer FR-4, 0.8 mm, 1 oz copper, ENIG, blue solder mask, white silkscreen**, tented `0.20 mm` vias, and a plated `1.20 mm` hanging eye. Confirm router clearance on the narrow inner snowflake roots.
2. **Cheaper Single-Sided PCBA (Recommended):** Upload [`assembly/Snowflake_B1_BOM_JLCPCB_SingleSided.csv`](assembly/Snowflake_B1_BOM_JLCPCB_SingleSided.csv) with [`assembly/Snowflake_B1_CPL_JLCPCB_SingleSided.csv`](assembly/Snowflake_B1_CPL_JLCPCB_SingleSided.csv) (39 Top parts) and hand-solder `BT1` on the back. (For full double-sided factory assembly, use `assembly/JLCPCB-BOM.csv` and `assembly/JLCPCB-CPL.csv`.)
3. **Orientation & Paste Checks:** Verify `U1` pin 1, `SW1`, `BT1` clip opening, and all 30 LED cathodes (outward) in the fab preview. Leave the central `4.50 mm` square negative pad on `BT1` free of solder paste. Verify live `C238097` listing against Keystone `3000`.

---

## Firmware & Bring-Up

- **Bench Test (`firmware/LED-walk.hex`):** Remove the coin cell, supply current-limited **3.0 V (15 mA max)** at `TP2`/`TP3`, and flash over `TP1` (UPDI). Steps `D1–D30` at ~6 steps/s; hold `SW1` to pause/blank.
- **6-Mode App (`firmware/main.c`):** Bare-metal AVR C at 1.25 MHz (Twinkle, Radial Bloom, Comet Spin, Spiral, Dual-Helix, Avalanche), short press to cycle, ~0.75 s hold for deep sleep. Build via `sh build.sh` (Linux/macOS) or `.\build.ps1` (Windows PowerShell). *Syntax-checked only; not yet compiled or hardware-tested.*

---

## Verification Summary (`checks/`)

- **KiCad DRC:** `0` violations, `0` unconnected pads, `0` footprint errors (`checks/DRC.rpt`)
- **KiCad ERC:** `0` errors, `0` warnings under project rules (`checks/ERC.rpt`)
- **CAM Audit:** `102` symbol pins, `30` directed LED pairs, `40` SMD placements, `57` vias, and `1` hanging eye verified across schematic, PCB, Gerbers, BOM, and CPL (`checks/CAM-audit.txt`)

---

## Safety Notice

Keep loose `CR1220` coin cells and unfinished prototypes away from children. Swallowing a coin cell is a medical emergency. Never apply external VCC while the coin cell is installed; insulate exposed contacts and secure the cell before wear.
