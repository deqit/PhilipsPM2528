# Risercard · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [**Risercard**](README.md) · [DSView decoders](../DSView/README.md)<br>
**Risercard:** [Overview](README.md) · **Schematics** · [PCB](PCB.md) · [Photo](Photo.md)
<!-- /menu -->

> [!NOTE]
> This card is not a Philips design: it was designed in KiCad for this project. You'll find the KiCad files in other parts of this repo.

## Full schematic
![Risercard Schematics](assets/Risercard_Schematics.png "Risercard Schematics")

## Signals
- **X1** is the edge connector that goes into the motherboard socket. Its 19 pins run straight to the jumpers **JP1**-**JP19**.
- **TPA01**-**TPA19** are pins on the instrument side of the jumpers, **TPB01**-**TPB19** test loops on the card side.
- **X2** is the socket for the expansion board. Signal *n* goes to socket pins 4*n*-1 and 4*n* (pin 1 to pins 1-4); the other socket pins are not connected.

With a jumper removed, the card side can be driven from a pin header or a test loop, while the instrument side can still be measured on its own.

## Power LEDs
- **D1** with **R1** (470 Ω) sits between pin 1 (supply zero) and pin 2 (-5V) on the instrument side: it lights when the PM2528 supplies the slot.
- **D2** with **R2** (470 Ω) does the same on the card side: it lights only when **JP1** and **JP2** are in, so the card under test gets its supply.

The LED current is about (5 V - V<sub>LED</sub>) / 470 Ω. Pick other values for R1/R2 to change the brightness.

---
<!-- menu: made by a script, do not edit -->
**Risercard:** [Overview](README.md) · **Schematics** · [PCB](PCB.md) · [Photo](Photo.md)
<!-- /menu -->
