# Reed relay · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [Risercard](../Risercard/README.md) · [**Reed relay**](README.md) · [DSView decoders](../DSView/README.md)<br>
**Reed relay:** [Overview](README.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> This board is not a Philips design: it was designed in KiCad for this project. You'll find the KiCad files in other parts of this repo.

## Full schematic
![Reed relay Schematics](assets/ReedRelay_Schematics.png "Reed relay Schematics")

## Circuit
![Reed relay circuit](assets/ReedRelay_Section_Circuit.png "Reed relay circuit")

- **X1** stands for the four pins that go into the motherboard or the expansion board. Its pin numbers are those of the original relay.
- **K1** is the reed relay. In both rows of holes, pins 1 and 7 are the contact and pins 3 and 5 the coil. These are the numbers of the SIL relays; the MS row uses the same ones, in the same order.
- There is no diode across the coil: it is already in the meter.

## LEDs
**D1** and **D2** are connected in opposite directions, with **R1** (3.3 kΩ) in series. One of them lights when there is voltage across the coil:

| LED | Next to | Lights when |
| - | - | - |
| **D1** | Pin 10 | Pin 10 is the high side |
| **D2** | Pin 6 | Pin 6 is the high side |

In the meter pin 6 is at supply zero and pin 10 goes to -5V, so D2 is the one that lights. The LED only shows that the coil gets its voltage, not that the contact closes.

The LED current is about 0.9 mA. Without R1 both LEDs stay dark, and the relay works as usual.

---
<!-- menu: made by a script, do not edit -->
**Reed relay:** [Overview](README.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->
