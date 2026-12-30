# Reed relay · PCB
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [Risercard](../Risercard/README.md) · [**Reed relay**](README.md) · [DSView decoders](../DSView/README.md)<br>
**Reed relay:** [Overview](README.md) · [Schematics](Schematics.md) · **PCB**
<!-- /menu -->

> [!NOTE]
> This board is not a Philips design: it was designed in KiCad for this project. Unlike on the Philips boards, the tracks are drawn. You'll find the KiCad files in other parts of this repo.

## Layout
![Reed relay PCB](assets/ReedRelay_PCB.png "Reed relay PCB")

## 3D view
The front, with an MS05-1A87-75LHR in the **MS** row:

![Reed relay PCB 3D](assets/ReedRelay_PCB-3D.png "Reed relay PCB 3D")

The back, with **R1** and the four pins that go into the meter:

![Reed relay PCB 3D, back](assets/ReedRelay_PCB-3D-Back.png "Reed relay PCB 3D, back")

## Parts
| Part | Quantity | What |
| - | :-: | - |
| K1 | 1 | Reed relay, see [Which relay](README.md#which-relay) |
| D1, D2 | 2 | Red LED, SMD 0805 |
| R1 | 1 | 3.3 kΩ, SMD 0805, on the back. Not everywhere, see [Where it can be used](README.md#where-it-can-be-used) |
| X1 | 4 | Round pin or tinned copper wire, 0.8 mm |

## Assembly
1. Solder **D1** and **D2** on the front, and **R1** on the back. R1 has to come before the pins: it sits between pins 6 and 10.
2. Put the four pins in a piece of 2.54 mm perfboard to keep them straight, and solder them to the board. They stick out at the back.
3. For a relay in the **SIL** row: cut pins 1 and 5 flush with the front, because the relay lies partly over them.
4. Fit the relay on the front, and cut its leads short at the back.
5. Solder the board in the meter with about 2 mm of space under it, so that its solder joints touch nothing.

---
<!-- menu: made by a script, do not edit -->
**Reed relay:** [Overview](README.md) · [Schematics](Schematics.md) · **PCB**
<!-- /menu -->
