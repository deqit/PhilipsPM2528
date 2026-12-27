# Philips firmware
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · **Philips firmware** · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** [Program flow](../../Deepdive/Firmware/README.md) · [Boot](../../Deepdive/Firmware/Boot.md) · [Interrupts](../../Deepdive/Firmware/Interrupts.md) · [Reconfigure](../../Deepdive/Firmware/Reconfigure.md) · [Measure](../../Deepdive/Firmware/Measure.md) · [Compute](../../Deepdive/Firmware/Compute.md) · [Display](../../Deepdive/Firmware/Display.md) · [IEC](../../Deepdive/Firmware/IEC.md) · [Memory](../../Deepdive/Firmware/Memory.md) · [Ports](../../Deepdive/Firmware/Ports.md)
<!-- /menu -->

This part explains the original firmware: two EPROMs of 2 KB each, 2514.5 in socket D1810 and 2515.6 in D1813, for the Intel 8035 on the motherboard. It shows what the meter does between switching on and showing a reading, and how the program sees the hardware.

## Contents
| Chapter | What you find there |
| - | - |
| [Program flow](../../Deepdive/Firmware/README.md) | The main loop and the tasks: start here |
| [Boot](../../Deepdive/Firmware/Boot.md) | From reset to the main loop, and the watchdog restart |
| [Interrupts](../../Deepdive/Firmware/Interrupts.md) | Keys, external start, IEC board and watchdog |
| [Reconfigure](../../Deepdive/Firmware/Reconfigure.md) | From function and range to relays and multiplexers |
| [Measure](../../Deepdive/Firmware/Measure.md) | Settling, mains sync, conversion and range check |
| [Compute](../../Deepdive/Firmware/Compute.md) | From the conversion result to the reading |
| [Display](../../Deepdive/Firmware/Display.md) | The reading on N2 and to the option boards |
| [IEC](../../Deepdive/Firmware/IEC.md) | Commands and readings over the IEC bus |
| [Memory](../../Deepdive/Firmware/Memory.md) | Internal memory and I/O addresses, bit by bit |
| [Ports](../../Deepdive/Firmware/Ports.md) | The ports of the CPU and the expanders |

If you follow a signal from a schematic, start with Memory or Ports: they list the address and the bit of each line.

## Files
| What | Where |
| - | - |
| The EPROM dumps | [`Firmware/Philips`](../../Firmware/Philips) |
| The disassembly, with all functions, labels and addresses named | The Ghidra project in [`Firmware/Philips/Ghidra`](../../Firmware/Philips/Ghidra) |

## Status
The chapters cover the whole program flow. They are based on the disassembled firmware, not on a description by Philips.

---
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · **Philips firmware** · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** [Program flow](../../Deepdive/Firmware/README.md) · [Boot](../../Deepdive/Firmware/Boot.md) · [Interrupts](../../Deepdive/Firmware/Interrupts.md) · [Reconfigure](../../Deepdive/Firmware/Reconfigure.md) · [Measure](../../Deepdive/Firmware/Measure.md) · [Compute](../../Deepdive/Firmware/Compute.md) · [Display](../../Deepdive/Firmware/Display.md) · [IEC](../../Deepdive/Firmware/IEC.md) · [Memory](../../Deepdive/Firmware/Memory.md) · [Ports](../../Deepdive/Firmware/Ports.md)
<!-- /menu -->
