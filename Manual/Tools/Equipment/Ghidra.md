# Tools · Equipment and software · Ghidra
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [**Equipment and software**](README.md) · [Risercard](../Risercard/README.md) · [Reed relay](../ReedRelay/README.md) · [DSView decoders](../DSView/README.md)<br>
**Equipment and software:** [Overview](README.md) · [On the bench](Bench.md) · **Ghidra** · [Assembler and editor](Assembler.md) · [One ROM](OneRom.md) · [KiCad](KiCad.md)
<!-- /menu -->

A free, open-source reverse-engineering suite from the NSA. It turns the EPROM dumps back into readable code, and it knows the MCS-48 family of the 8035. All functions, labels, memory addresses and ports are annotated in the project; the [Philips firmware](../../PhilipsFirmware/README.md) pages are based on it.

![The PM2528 firmware in Ghidra](assets/GhidraDisassembly.png "The PM2528 firmware in Ghidra: the routine that writes the digits to the display")

The example shows `Update7SegmentDisplay` (0x02d6), the routine that writes the six digits to the display unit N2:
- **Above the code:** what the routine does, which registers it uses as input, and which ones it changes.
- **XREF:** the places that call the routine, here `ShowAllDashes`, `ShowReadingDigits` and `TaskDisplay`.
- **Right of the code:** what an instruction does in the hardware, such as selecting a digit through port 2.
- **Symbol Tree, bottom left:** all routines by name. The Philips firmware pages use the same names.

## Links
- In this repository: the project in `Firmware/Philips/Ghidra`
- Website: [Ghidra on GitHub](https://github.com/NationalSecurityAgency/ghidra)

---
<!-- menu: made by a script, do not edit -->
**Equipment and software:** [Overview](README.md) · [On the bench](Bench.md) · **Ghidra** · [Assembler and editor](Assembler.md) · [One ROM](OneRom.md) · [KiCad](KiCad.md)
<!-- /menu -->
