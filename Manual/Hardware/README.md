# Hardware
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · **Hardware** · [Philips firmware](../PhilipsFirmware/README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Hardware:** [N1](../../Deepdive/N1/README.md) · [N2](../../Deepdive/N2/README.md) · [ADC](../../Deepdive/ADC/README.md) · [N20](../../Deepdive/N20/README.md) · [N21](../../Deepdive/N21/README.md) · [N22](../../Deepdive/N22/README.md) · [N23](../../Deepdive/N23/README.md) · [N24](../../Deepdive/N24/README.md) · [N25](../../Deepdive/N25/README.md) · [N26](../../Deepdive/N26/README.md) · [N27](../../Deepdive/N27/README.md) · [N30](../../Deepdive/N30/README.md) · [N31](../../Deepdive/N31/README.md) · [N32](../../Deepdive/N32/README.md) · [N34](../../Deepdive/N34/README.md)
<!-- /menu -->

This part describes the electronics, board by board. Every board has the same set of pages, so you know where to look.

## Contents
| Board | Function |
| - | - |
| **Basis** | |
| [N1](../../Deepdive/N1/README.md) | Motherboard: power supply, CPU, input relays and the sockets for all boards |
| [N2](../../Deepdive/N2/README.md) | Display unit: digits, lamps and keys |
| **ADC** | |
| [ADC](../../Deepdive/ADC/README.md) | How the dual-slope converter works, over N20 and N21 together |
| [N20](../../Deepdive/N20/README.md) | ADC Control: the digital half |
| [N21](../../Deepdive/N21/README.md) | ADC Analog: integrator, comparator and voltage reference |
| **DC and resistance** | |
| [N22](../../Deepdive/N22/README.md) | DC Amplifier: high-impedance input amplifier |
| [N23](../../Deepdive/N23/README.md) | Current Source: measuring current for resistance and temperature |
| **AC** | |
| [N24](../../Deepdive/N24/README.md) | AC Amplifier: wideband amplifier |
| [N25](../../Deepdive/N25/README.md) | RMS Converter: from AC to a DC voltage equal to the true RMS value |
| [N26](../../Deepdive/N26/README.md) | HF Unit: high-frequency voltage with the probe PM9211 (option) |
| [N27](../../Deepdive/N27/README.md) | Peak Detector: highest and lowest value (option) |
| **Outguard** | |
| [N30](../../Deepdive/N30/README.md) | Galvanic Separation: between the CPU and the option boards below |
| [N31](../../Deepdive/N31/README.md) | Analog Output: the reading as a DC voltage |
| [N32](../../Deepdive/N32/README.md) | IEC-Bus Interface: remote control (IEC 625 / GPIB) |
| [N34](../../Deepdive/N34/README.md) | BCD Output: the reading in parallel BCD |

## Pages per board
| Page | What you find there |
| - | - |
| Overview | The functions, the signal flow, the edge connector with every pin, and the tests for the board |
| Operation | How the board works, with a block diagram and often scope traces |
| Schematics | The full schematic, and an explanation per section |
| PCB | The layout and 3D views, to find a component |
| Switching | Boards with relays: which relay is on in which function and range |

The motherboard has more schematic sheets, so its pages are divided by sheet. The ADC chapter is a single page.

The KiCad files are in [`Schematics`](../../Schematics), with one folder per board. `PM2528_System.kicad_pro` joins all boards.

## Status
| Board | Based on | Still open |
| - | - | - |
| N1 | Philips documentation and the reference unit | [Filtering in the DC current function](../../Deepdive/N1/Analog.md); some derived values in [Switching](../../Deepdive/N1/Switching.md); the point where measuring zero and supply zero meet isn't drawn |
| N2, N20, N22, N24, N25 | Philips documentation and the reference unit | - |
| N21 | Philips documentation and the reference card | The meaning of ["DBZ"](../../Deepdive/N21/Schematics.md) on the Philips drawing |
| N23 | Philips documentation and the reference card | The [filter link](../../Deepdive/N23/Schematics.md) to N22 on the motherboard |
| N26 | Philips documentation only | The function of [R2631](../../Deepdive/N26/Schematics.md) |
| N27 | Philips documentation only | - |
| N30 | Philips documentation only | [Pin 2](../../Deepdive/N30/README.md) of the connector |
| N31 | Philips documentation only | The [switch positions](../../Deepdive/N31/PCB.md) of S3101 on the PCB |
| N32 | Philips documentation only | R3208 and R3209 are missing on the [PCB](../../Deepdive/N32/PCB.md) |
| N34 | Philips documentation only | The [pin of one line](../../Deepdive/N34/README.md) on X1901 |

"Philips documentation only" means that the reference unit doesn't have the board, so nothing was measured on it.

---
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · **Hardware** · [Philips firmware](../PhilipsFirmware/README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Hardware:** [N1](../../Deepdive/N1/README.md) · [N2](../../Deepdive/N2/README.md) · [ADC](../../Deepdive/ADC/README.md) · [N20](../../Deepdive/N20/README.md) · [N21](../../Deepdive/N21/README.md) · [N22](../../Deepdive/N22/README.md) · [N23](../../Deepdive/N23/README.md) · [N24](../../Deepdive/N24/README.md) · [N25](../../Deepdive/N25/README.md) · [N26](../../Deepdive/N26/README.md) · [N27](../../Deepdive/N27/README.md) · [N30](../../Deepdive/N30/README.md) · [N31](../../Deepdive/N31/README.md) · [N32](../../Deepdive/N32/README.md) · [N34](../../Deepdive/N34/README.md)
<!-- /menu -->
