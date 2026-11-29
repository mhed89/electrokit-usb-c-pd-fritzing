# Pinout and voltage selection

Connector order follows the Fritzing parts (`connector0` to `connector3`), 2.54 mm pitch.

| Connector  | Name   | Position on board | Description                   |
|------------|--------|-------------------|-------------------------------|
| connector0 | GND    | top               | Output minus                  |
| connector1 | GND 2  | top               | Output minus, same net as GND |
| connector2 | VOUT   | bottom            | Output plus (5/9/12/20 V)     |
| connector3 | VOUT 2 | bottom            | Output plus, same net as VOUT |

## Solder bridges (back of the board)

| Output        | Bridges closed |
|---------------|----------------|
| 5 V (default) | none           |
| 9 V           | 1 + 2 + 3      |
| 12 V          | 1 + 2          |
| 20 V          | 1 only (2 and 3 open) |

PD power range 15-60 W. Always measure the output before connecting a load.

Source: Electrokit product documentation for EKM047 (art. no. 41038328). If the charger can't supply the chosen voltage it falls back to the nearest lower one, so measure the output first.

## Photos

![Top](images/EKM047-top.jpg)
![Bottom](images/EKM047-bottom.jpg)
![Schematic](images/EKM047-schematic.jpg)
