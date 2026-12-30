# Risercard · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [**Risercard**](README.md) · [Reed relay](../ReedRelay/README.md) · [DSView decoders](../DSView/README.md)<br>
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
- **JP20** and **JP21** are in series with D1 and D2. Remove them with N30 in the riser: pins 1 and 2 are **DA0** and **DA1** there. See [N30 in socket X30](README.md#n30-in-socket-x30).

The LED current is about (5 V - V<sub>LED</sub>) / 470 Ω. Pick other values for R1/R2 to change the brightness.

## Switch connector
**J1** is for the trigger button of the dIAG28 Testrom. **R3** (10 kΩ) goes from supply zero to pin 1, -5V is on pin 2, and edge connector pin 15 on pin 3. R3 is only connected to pin 15 through the link in the plug. See [Switch connector J1](README.md#switch-connector-j1).

---
<!-- menu: made by a script, do not edit -->
**Risercard:** [Overview](README.md) · **Schematics** · [PCB](PCB.md) · [Photo](Photo.md)
<!-- /menu -->
