# Electrokit USB-C PD-triggermodul (EKM047) - Fritzing parts

https://www.electrokit.com/stromforsorjningskort-pd-trigger-mini-usb-c-5-20v
Fritzing parts for the Electrokit **EKM047** PD-Trigger Mini USB-C 5-20V (art. no. 41038328).
One part per output voltage, so the breadboard/schematic/PCB views match how the
solder bridges are set: **5 V, 9 V, 12 V, 20 V**.

![Fritzing preview](docs/images/EKM047-fritzing.png)

## About the board

A small power board that negotiates a voltage from a USB Power Delivery (PD) charger.
Use it to power a project from USB-C, to convert a battery/DC-jack device to USB-C,
or as a USB-C breakout for a breadboard.

| Spec | Value |
|------|-------|
| Selectable output | 5 V (default), 9 V, 12 V, 20 V |
| PD power | 15 W - 60 W |
| Size | 15 x 10 x 4.9 mm |

The USB-C connector goes to a PD charger with an ordinary USB-C cable. The output is at
the other end of the board: large solder pads on the back, with 2.54 mm holes that fit pin/socket headers.

### Choosing the voltage

Close the solder bridges marked 1, 2 and 3 on the back of the board:

| Output | Bridge 1 | Bridge 2 | Bridge 3 |
|--------|----------|----------|----------|
| 5 V (default) | open   | open   | open   |
| 9 V           | closed | closed | closed |
| 12 V          | closed | closed | open   |
| 20 V          | closed | open   | open   |

Bridge 1 open always gives 5 V; every higher voltage needs bridge 1 closed.

**Charger caveat:** the charger must support the chosen voltage/current combination. If it
doesn't, it falls back to the nearest lower voltage it offers (a board set to 20 V can end up at 12 V or 15 V).
Most chargers do 9 V and 12 V; 20 V is less common. **Always measure the output with a multimeter
before connecting your device.**

## Install

1. Download [`fritzing/electrokit-usb-c-pd-triggermodul.fzpz`](fritzing/electrokit-usb-c-pd-triggermodul.fzpz).
2. In Fritzing: *File > Open* the `.fzpz` (or drag it into the Parts bin) and import all four parts.
3. Search for `EKM047` or `PD-Trigger`.

## Parts

| Part | Bridges closed | moduleId |
|------|----------------|----------|
| PD-Trigger Mini USB-C (EKM047) 5V  | none  | `EKM047_PD_Trigger_5V_r8_ModuleID`  |
| PD-Trigger Mini USB-C (EKM047) 9V  | 1+2+3 | `EKM047_PD_Trigger_9V_r8_ModuleID`  |
| PD-Trigger Mini USB-C (EKM047) 12V | 1+2   | `EKM047_PD_Trigger_12V_r8_ModuleID` |
| PD-Trigger Mini USB-C (EKM047) 20V | 1     | `EKM047_PD_Trigger_20V_r8_ModuleID` |

## Connectors

| ID | Name | Description |
|----|------|-------------|
| connector0 | GND    | Output minus |
| connector1 | GND 2  | Output minus (same net) |
| connector2 | VOUT   | Output plus |
| connector3 | VOUT 2 | Output plus (same net) |

See [`docs/pinout.md`](docs/pinout.md) for details and photos.

## Layout

- `fritzing/` - the importable `.fzpz`
- `src/` - the four `.fzp` files plus SVGs per view (`breadboard/`, `schematic/`, `pcb/`, `icon/`)
- `scripts/` - `validate_part.py` and `build_fzpz.py`
- `docs/` - pinout, photos (`images/`) and design sources (`source/`)

## Edit and rebuild

```bash
python3 scripts/validate_part.py src
python3 scripts/build_fzpz.py
python3 scripts/validate_part.py fritzing/electrokit-usb-c-pd-triggermodul.fzpz
```

The build is reproducible; CI fails if the committed `.fzpz` doesn't match `src/`.

## Notes

- Custom part by Markus Hedenborn, not an official Fritzing or Electrokit part.
- Specifications and the bridge table are from the Electrokit product documentation.
- The pad positions and PCB footprint are as drawn in the part, not measured on a real board.

## License

[Beerware](LICENSE) (revision 42): do whatever you want with it, and if we meet some day and you think it's worth it, buy me a beer.
