# Tools
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; **Tools**

These are the tools I use, or have used, to reverse engineer the PM2528: what each one is, what I used it for, and where to find it. It's not a list of recommendations, just what's on my bench and on my PC.

## Overview
| Job | Tools |
| - | - |
| Reading the EPROMs | [XGecu T48](#xgecu-t48) |
| Understanding the firmware | [Ghidra](#ghidra) |
| Measuring | [DSLogic Plus and DSView](#dslogic-plus-and-dsview), [Siglent SDS2000X Plus](#siglent-sds2000x-plus), [Risercard](#risercard) |
| Drawing schematics and PCBs | [KiCad](#kicad) |
| Developing and running the test firmware | [Visual Studio Code](#visual-studio-code), [SB-Assembler](#sb-assembler), [One ROM](#one-rom) |
| Assistance | [Claude Code](#claude-code) |

## On the bench
### XGecu T48
A universal USB programmer for EPROMs, flash memory and microcontrollers, with the Windows program Xgpro. I use it for the two 2716 EPROMs of the PM2528: the dumps of 2514.5 and 2515.6 are in `Firmware/Philips`.
- Website: [XGecu programmers](http://www.xgecu.com/EN/TL866_main.html)

### DSLogic Plus and DSView
The DSLogic Plus is a 16-channel USB logic analyser from DreamSourceLab; DSView is its open-source program, with protocol decoders from the sigrok project. I use it to watch the CPU bus and the ports, for example during start-up, and as a signature analyser for the testrom. For that I adapted the Signature decoder to the PM2528: see [Logic analyser (DSView)](../dIAG28_Testrom/SignatureAnalysis.md#logic-analyser-dsview).
- In this repository: captures in `Data/SignalCaptures`, the decoder and its configuration in `Firmware/dIAG28_Testrom/DSView`
- Website: [DSLogic Plus](https://www.dreamsourcelab.com/shop/logic-analyzer/dslogic-plus/) · [DSView on GitHub](https://github.com/DreamSourceLab/DSView) · [sigrok decoders](https://sigrok.org/wiki/Libsigrokdecode)

### Siglent SDS2000X Plus
A mixed-signal oscilloscope: analog and digital channels on one screen. That's just what the ADC needs, where the ramp of the integrator and the logic that controls it belong together.
- Results: the traces of [ADC Control N20](../N20/Operation.md#scope-traces), [ADC Analog N21](../N21/Operation.md#scope-traces) and the [ADC overview](../ADC/README.md)
- Website: [Siglent SDS2000X Plus](https://www.siglenteu.com/digital-oscilloscopes/sds2000xp/)

### Risercard
My own riser card. It lifts an expansion board out of the meter and brings all 19 signals to test pins, with a jumper in every line. See the [Risercard](../Risercard/README.md) page.

## Firmware
### Ghidra
A free, open-source reverse-engineering suite from the NSA. It turns the EPROM dumps back into readable code, and it knows the MCS-48 family of the 8035. All functions, labels, memory addresses and ports are annotated in the project; the [Firmware](../Firmware/README.md) pages are based on it.
- In this repository: the project in `Firmware/Philips/Ghidra`
- Website: [Ghidra on GitHub](https://github.com/NationalSecurityAgency/ghidra)

### Visual Studio Code
A free code editor from Microsoft. I use it to develop the assembler code of my test firmware, the [dIAG28 Testrom](../dIAG28_Testrom/README.md); a build task in `Firmware/dIAG28_Testrom/.vscode` starts the assembler.
- Website: [Visual Studio Code](https://code.visualstudio.com/)

### SB-Assembler
A cross assembler by San Bergmans for many small processors, written in Python. I use version 3 with its 8048 overlay to build the testrom: see [Building](../dIAG28_Testrom/Internals.md#building).
- Website: [SB-Assembler](https://www.sbprojects.net/sbasm/)

### One ROM
An open-source ROM replacement: a small board that sits in a ROM socket and behaves like the original chip. It saves erasing and programming EPROMs for every new version of the testrom. One board serves both ROMs of the PM2528, with a flying lead to the second socket: see the [Manual](../dIAG28_Testrom/Manual.md#what-you-need).
- In this repository: the configuration `Firmware/OneromSet.json` and `Firmware/FlashFirmware.bat`, which programs it
- Website: [One ROM](https://onerom.org/) · [command-line tool](https://onerom.org/cli) · [One ROM on GitHub](https://github.com/piersfinlayson/one-rom)

## Schematics and PCBs
### KiCad
A free, open-source program for schematics and PCB layouts. I redrew every board in it, made the symbols, footprints and 3D models for the Philips parts, and designed the riser card. The schematic images, PCB images and 3D views on the Deepdive pages come from KiCad too.
- In this repository: the boards in `Schematics`, the libraries in `Schematics/_KiCad`
- Website: [KiCad](https://www.kicad.org/)

## Assistance
### Claude Code
An AI assistant from Anthropic that works in the terminal, directly on the files of a project. I used it as an assistant for various tasks.
- Website: [Claude Code](https://claude.com/claude-code)

---
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; **Tools**
