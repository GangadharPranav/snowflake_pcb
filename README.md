# Snowflake Rev B1 — Wearable PCB Pendant

Compact **26.15 × 31.78 mm** 2-layer FR-4 snowflake LED pendant driven by an **ATtiny406** (VQFN-20) and powered by a **CR1220** 3 V coin cell. **30 yellow SMD LEDs** (five per arm, tapered from `1206` → `0805` → `0603`) are Charlieplexed across 6 GPIO pins, with a front tactile push-button for mode switching and sleep.

> **Status:** Engineering sample / pilot release (KiCad 10.0.6, 27 Dec 2026). KiCad ERC, DRC, and CAM checks passed; physical assembly, firmware compilation of `main.c`, optical brightness, battery life, and wearer safety testing are still pending.

| Front View (Blue Mask + White Silk) | Rear View (CR1220 Clip) |
| :---: | :---: |
| ![Snowflake Front](docs/Snowflake-top.png) | ![Snowflake Rear](docs/Snowflake-bottom.png) |

---

## Specifications

| Parameter | Value |
| --- | --- |
| Dimensions (incl. hanging eye) | `26.153 × 31.784 mm` (board area `462.45 mm²`) |
| Stackup | 2-layer FR-4, `0.8 mm` nominal (`0.82 mm` incl. mask), `1 oz` copper |
| Finish / Colours | ENIG, blue solder mask, white silkscreen |
| Min Track Width / Clearance | `0.1200 mm` / `0.1201 mm` |
| Drills | `57 × 0.20 mm` plated vias (tented both sides) + `1 × 1.20 mm` plated hanging eye |
| Components | `40` SMD placements (`39` Top / `1` Bottom `BT1`) + off-board `CR1220` cell |
| LEDs | `30 ×` yellow SMD (`6 × 1206`, `6 × 0805`, `18 × 0603`), cathodes outward |
| MCU | Microchip `ATTINY406-MNR` (VQFN-20-EP, `3 × 3 mm`, `0.4 mm` pitch) |
| Power | `CR1220` 3 V coin cell in Keystone `3000` SMT retainer (`BT1`) |
| Programming / Bench Pads | `TP1` = UPDI, `TP2` = VCC, `TP3` = GND |

---

## Repository Structure

```text
Snowflake-B1-PCB/
├── hardware/           # KiCad 10 project, schematic, PCB, local footprints & 3D STEP models
├── manufacturing/      # Ready-to-upload Gerber ZIP and individual X2 Gerber/Excellon files
├── assembly/           # BOM & CPL CSVs (double-sided, single-sided hack, full parts list, LED map)
├── firmware/           # ATtiny406 AVR C app (main.c), build scripts & LED-walk.hex fixture test
├── checks/             # KiCad ERC/DRC reports, board stats, drill report, CAM audit & netlists
├── docs/               # Build-guide.pdf (Rev B1), schematic PDF, renders & full STEP assembly
├── .gitignore
├── README.md
└── SHA256SUMS.txt
```

*Note: `docs/Build-guide.pdf` is the combined Rev B1 guide (Snowflake is on pages 1, 2, and 4).*

---

## Pin Map (ATtiny406)

All 30 LEDs are Charlieplexed on 6 pins with six `100 Ω` (`0402`) current-limiting resistors (two resistors in every active LED path). Only one LED is driven at a time.

| Net | ATtiny406 Pin | Function |
| --- | --- | --- |
| `L0` | `PC3` | Charlieplex line 0 (Arm 1 / D1–D5 anode) |
| `L1` | `PC0` | Charlieplex line 1 (Arm 2 / D6–D10 anode) |
| `L2` | `PB3` | Charlieplex line 2 (Arm 3 / D11–D15 anode) |
| `L3` | `PA7` | Charlieplex line 3 (Arm 4 / D16–D20 anode) |
| `L4` | `PA4` | Charlieplex line 4 (Arm 5 / D21–D25 anode) |
| `L5` | `PA2` | Charlieplex line 5 (Arm 6 / D26–D30 anode) |
| `SW1` | `PB1` | Momentary push-button to GND (internal pull-up) |
| `TP1` | UPDI | Programming interface |

Full per-LED coordinates, anode/cathode nets, and pad coordinates are in [`assembly/LED-map.csv`](assembly/LED-map.csv).

---

## Bill of Materials

See [`assembly/Snowflake_B1_BOM_Full.csv`](assembly/Snowflake_B1_BOM_Full.csv) for manufacturer details, URLs, and assembly notes.

| Designator | Qty | MPN | Package | Description | LCSC # | Side |
| --- | :---: | --- | --- | --- | --- | --- |
| `U1` | 1 | `ATTINY406-MNR` | VQFN-20-EP `3×3 mm` | ATtiny406 MCU | `C617919` | Top |
| `R1–R6` | 6 | `0402WGF1000TCE` | `0402` | `100 Ω` 1% resistor | `C25076` | Top |
| `C1` | 1 | `CL10A475KO8NNNC` | `0603` | `4.7 µF` 16 V X5R capacitor | `C19666` | Top |
| `SW1` | 1 | `SKRKAHE020` | SKRK `3.9×2.9 mm` | Momentary NO tactile switch | `C202388` | Top |
| `BT1` | 1 | `3000` (Keystone) | 12 mm SMT retainer | CR1220 coin cell clip | `C238097` | Bottom |
| `D3–D5, D8–D10, D13–D15, D18–D20, D23–D25, D28–D30` | 18 | `XL-1608UYC-06FJ` | `0603` | Yellow LED 590 nm | `C7371901` | Top |
| `D2, D7, D12, D17, D22, D27` | 6 | `XL-2012UYC` | `0805` | Yellow LED 590 nm | `C965814` | Top |
| `D1, D6, D11, D16, D21, D26` | 6 | `XL-3216UYC` | `1206` | Yellow LED | `C965824` | Top |
| `CELL` *(off-board)* | 1 | `CR1220` | 12 mm coin cell | 3 V Lithium cell (not soldered) | — | Off-board |

*(Warm-white candidate LEDs are listed for evaluation only in [`assembly/Warm-white-evaluation-only.csv`](assembly/Warm-white-evaluation-only.csv).)*

---

## Manufacturing & Assembly Notes

1. **Gerbers:** Upload [`manufacturing/Snowflake_B1_Gerbers.zip`](manufacturing/Snowflake_B1_Gerbers.zip). Request **2-layer FR-4, 0.8 mm, 1 oz copper, ENIG, blue solder mask, white silkscreen**, tented `0.20 mm` vias, and a plated `1.20 mm` hanging eye. Confirm router clearance on the narrow inner snowflake roots before fabrication.
2. **Cheaper Single-Sided PCBA Option (Recommended):** `BT1` is the only part on the bottom side. Upload [`assembly/Snowflake_B1_BOM_JLCPCB_SingleSided.csv`](assembly/Snowflake_B1_BOM_JLCPCB_SingleSided.csv) with [`assembly/Snowflake_B1_CPL_JLCPCB_SingleSided.csv`](assembly/Snowflake_B1_CPL_JLCPCB_SingleSided.csv) to keep factory SMT assembly single-sided (39 Top parts), then hand-solder `BT1` on the back.
   - For double-sided factory assembly (all 40 parts), use `assembly/JLCPCB-BOM.csv` and `assembly/JLCPCB-CPL.csv` instead.
3. **Orientation & Paste Checks:** Verify `U1` pin 1, `SW1`, `BT1` clip opening, and all 30 LED cathodes (pad 1 faces outward) in the assembler's 3D/placement preview before confirming. Leave the central `4.50 mm` square negative battery pad on `BT1` free of solder paste. Verify the live supplier listing for `C238097` matches Keystone `3000`.

---

## Firmware & Bring-Up

See [`firmware/README.md`](firmware/README.md) for the full bench procedure.

- **Bench Fixture Test (`firmware/LED-walk.hex`):** Remove the coin cell, supply current-limited **3.0 V (15 mA limit)** at `TP2` (VCC) and `TP3` (GND), and flash `LED-walk.hex` via `TP1` (UPDI). Steps through `D1–D30` at ~6 steps/s; hold `SW1` to blank/pause.
- **6-Mode Application (`firmware/main.c`):** Bare-metal AVR C running at 1.25 MHz (20 MHz / 16) with 6 modes (**Twinkle, Radial Bloom, Comet Spin, Spiral, Dual-Helix, Avalanche**), short press to cycle, ~0.75 s hold for deep sleep.
  - Linux / macOS: `cd firmware && sh build.sh`
  - Windows (PowerShell): `cd firmware && .\build.ps1` (pass `-ToolBin <path>` if `avr-gcc.exe` is not on `PATH`)
  - *Note:* `main.c` has been syntax-checked only and has not yet been compiled with AVR-GCC or verified on physical hardware.

---

## Verification Summary (`checks/`)

- **KiCad DRC:** `0` violations, `0` unconnected pads, `0` footprint errors (`checks/DRC.rpt`)
- **KiCad ERC:** `0` errors, `0` warnings under project rules (`checks/ERC.rpt`)
- **CAM Audit:** All `102` symbol pins, `30` directed LED pairs, `40` SMD placements, `57` vias, and `1` hanging eye matched across schematic, PCB, Gerbers, BOM, and CPL (`checks/CAM-audit.txt`)

---

## Safety & Asset Notice

- **Coin cell hazard:** Keep loose CR1220 cells and unfinished prototypes away from children. Swallowing a coin cell is a medical emergency. Never apply external VCC while the coin cell is installed; insulate exposed contacts and secure the cell before wear.
- **Licensing / Source assets:** Verify redistribution and commercial rights for the original base project footprints, models, and firmware before choosing a license or releasing commercially.
