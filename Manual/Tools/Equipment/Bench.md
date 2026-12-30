# Tools · Equipment and software · On the bench
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [**Equipment and software**](README.md) · [Risercard](../Risercard/README.md) · [Reed relay](../ReedRelay/README.md) · [DSView decoders](../DSView/README.md)<br>
**Equipment and software:** [Overview](README.md) · **On the bench** · [Ghidra](Ghidra.md) · [Assembler and editor](Assembler.md) · [One ROM](OneRom.md) · [KiCad](KiCad.md)
<!-- /menu -->

The equipment for reading the EPROMs and for measuring on the meter.

## XGecu T48
A universal USB programmer for EPROMs, flash memory and microcontrollers, with the Windows program Xgpro. It was used to read the two 2716 EPROMs of the PM2528: the dumps of 2514.5 and 2515.6 are in `Firmware/Philips`.
- Website: [XGecu programmers](http://www.xgecu.com/EN/TL866_main.html)

## DSLogic Plus and DSView
The DSLogic Plus is a 16-channel USB logic analyser from DreamSourceLab; DSView is its open-source program, with protocol decoders from the sigrok project. It is used to watch the CPU bus and the ports, for example during start-up, and as a signature analyser for the dIAG28 Testrom.
- Version used: [DSView 1.6.2 by mrehkopf](https://github.com/mrehkopf/DSView), a further development of the original program
- In this repository: captures, configurations and five decoders in `Data/DSView`, for signature analysis and for the option boards N30, N31, N32 and N34. See [DSView decoders](../DSView/README.md)
- Website: [DSLogic Plus](https://www.dreamsourcelab.com/shop/logic-analyzer/dslogic-plus/) · [original DSView](https://github.com/DreamSourceLab/DSView) · [sigrok decoders](https://sigrok.org/wiki/Libsigrokdecode)

## Siglent SDS2000X Plus
A mixed-signal oscilloscope: analog and digital channels on one screen. That's just what the ADC needs, where the ramp of the integrator and the logic that controls it belong together.
- Results: the traces of [ADC Control N20](../../Hardware/N20/Operation.md#scope-traces), [ADC Analog N21](../../Hardware/N21/Operation.md#scope-traces) and the [ADC overview](../../Instrument/ADC.md)
- Website: [Siglent SDS2000X Plus](https://www.siglenteu.com/digital-oscilloscopes/sds2000xp/)

## Risercard
A riser card developed for this project. It lifts an expansion board out of the meter and brings all 19 signals to test pins, with a jumper in every line. See the [Risercard](../Risercard/README.md) page.

---
<!-- menu: made by a script, do not edit -->
**Equipment and software:** [Overview](README.md) · **On the bench** · [Ghidra](Ghidra.md) · [Assembler and editor](Assembler.md) · [One ROM](OneRom.md) · [KiCad](KiCad.md)
<!-- /menu -->
