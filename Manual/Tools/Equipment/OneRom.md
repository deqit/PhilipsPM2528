# Tools · Equipment and software · One ROM
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [**Equipment and software**](README.md) · [Risercard](../Risercard/README.md) · [Reed relay](../ReedRelay/README.md) · [DSView decoders](../DSView/README.md)<br>
**Equipment and software:** [Overview](README.md) · [On the bench](Bench.md) · [Ghidra](Ghidra.md) · [Assembler and editor](Assembler.md) · **One ROM** · [KiCad](KiCad.md)
<!-- /menu -->

One ROM is an open-source ROM replacement: a small board that sits in a ROM socket and behaves like the original chip. It saves erasing and programming EPROMs for every new version of the testrom, and it holds several firmwares at the same time.

## In the PM2528
<img src="assets/OneRom.jpg" width="600" alt="One ROM in the PM2528" title="One ROM in socket D1810, with the flying lead to the empty socket D1813">

One board serves both ROMs of the PM2528:
1. Switch the meter off and pull the mains plug.
2. Take both Philips EPROMs out of their sockets on the motherboard: 2514.5 from **D1810** and 2515.6 from **D1813**. Keep them safe.
3. Put the One ROM in D1810. D1813 stays empty.
4. Run a flying lead from **X1** on the One ROM to pin 18 (/CE) of socket D1813. This line tells the One ROM that the CPU wants the second ROM.

## The firmwares
`Firmware/PM2528OneromConfig.json` describes what goes into the One ROM. In every set, the second file is the one selected through X1.

| Number | Firmware | Files in `Firmware` |
| - | - | - |
| 1 | [Philips firmware](../../PhilipsFirmware/README.md) | `Philips/2514.5.BIN`, `Philips/2515.6.BIN` |
| 2 | [dIAG28 Testrom](../../CustomFirmware/dIAG28/README.md) | `Custom/dIAG28/diag28_lo.bin`, `diag28_hi.bin` |
| 3 | [cAL28-1 Testrom](../../CustomFirmware/cAL28/README.md) (N20 to N23) | `Custom/cAL28/cal28-1_lo.bin`, `cal28-1_hi.bin` |
| 4 | [cAL28-2 Testrom](../../CustomFirmware/cAL28/README.md) (N24, N25 and N1) | `Custom/cAL28/cal28-2_lo.bin`, `cal28-2_hi.bin` |
| 5 | [cAL28-3 Testrom](../../CustomFirmware/cAL28/README.md) (relays) | `Custom/cAL28/cal28-3_lo.bin`, `cal28-3_hi.bin` |

For the dIAG28 Testrom, the card N20 has to come out first: see [Preparing the meter](../../CustomFirmware/dIAG28/Manual.md#preparing-the-meter).

## Programming
> [!WARNING]
> Never connect the USB port of the One ROM while the meter is on. Its ground is the -5 V of the CPU, which floats with the input terminals, and the USB cable connects that to the computer. Pull the mains plug first; the safest way is to take the One ROM out of the meter.

`Firmware/FlashFirmware.ps1` writes all the firmwares to the One ROM, and asks which one it should start. Choice 0 leaves that to the SEL jumpers on the board. To start another firmware, run the script again.

The script needs the command-line tool of One ROM. It looks for it in `D:\tools\onerom.exe`; the option `-OneRom` gives another place.

In Visual Studio Code, the **Flash** button in the status bar does the same, and assembles the testroms first.

## Links
- [One ROM](https://onerom.org/)
- [Command-line tool](https://onerom.org/cli)
- [One ROM on GitHub](https://github.com/piersfinlayson/one-rom)

---
<!-- menu: made by a script, do not edit -->
**Equipment and software:** [Overview](README.md) · [On the bench](Bench.md) · [Ghidra](Ghidra.md) · [Assembler and editor](Assembler.md) · **One ROM** · [KiCad](KiCad.md)
<!-- /menu -->
