# Philips firmware
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · **Philips firmware** · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** **Overview** · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->

This part explains the original firmware: two EPROMs of 2 KB each, 2514.5 in socket D1810 and 2515.6 in D1813, for the Intel 8035 on the motherboard. It shows what the meter does between switching on and showing a reading, and how the program sees the hardware.

## Contents
| Chapter | What you find there |
| - | - |
| [Program flow](ProgramFlow.md) | The CPU, the main loop and its tasks, and the [bugs](ProgramFlow.md#bugs-and-quirks) that were found: start here |
| [Boot](Boot.md) | From reset to the main loop, the ADC test loop and the watchdog restart |
| [Interrupts](Interrupts.md) | Keys, external start, IEC board and watchdog |
| [Reconfigure](Reconfigure.md) | From function and range to relays and multiplexers |
| [Measure](Measure.md) | Settling, mains sync, conversion and range check |
| [Compute](Compute.md) | From the conversion result to the reading |
| [Display](Display.md) | The reading on N2 and to the option boards |
| [IEC](IEC.md) | Commands and readings over the IEC bus |
| [Memory](Memory.md) | Internal memory and I/O addresses, bit by bit |
| [Ports](Ports.md) | The ports of the CPU and the expanders |

If you follow a signal from a schematic, start with Memory or Ports: they list the address and the bit of each line.

The separate firmware for testing and adjusting the meter is in the part [Custom firmware](../CustomFirmware/README.md).

## Files
| What | Where |
| - | - |
| The EPROM dumps | [`Firmware/Philips`](../../Firmware/Philips) |
| The disassembly, with all functions, labels and addresses named | The Ghidra project in [`Firmware/Philips/Ghidra`](../../Firmware/Philips/Ghidra) |

## Status
The chapters cover the whole program flow. They are based on the disassembled firmware, not on a description by Philips. Not everything has been tested on an instrument.

---
<!-- menu: made by a script, do not edit -->
**Philips firmware:** **Overview** · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->
