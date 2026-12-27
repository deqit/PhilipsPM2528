# Philips PM2528: service manual and reverse engineering
<!-- menu: made by a script, do not edit -->
**Manual:** **Preface** · [Instrument](Manual/Instrument/README.md) · [Hardware](Manual/Hardware/README.md) · [Philips firmware](Manual/PhilipsFirmware/README.md) · [Custom firmware](Manual/CustomFirmware/README.md) · [Tools](Manual/Tools/README.md)
<!-- /menu -->

This is an independent service manual for the Philips PM2528, a digital multimeter built around an Intel 8035 microcontroller and a stack of analog boards. It explains how the meter works, down to every board, signal and firmware routine, so that you can understand yours and repair it.

It began with a half-working meter that I picked up without any manuals. There wasn't a complete service manual anywhere, so I started drawing, measuring and disassembling, and wrote down everything I found. Fixing the meter was the goal; the road towards it turned out to be the interesting part.

> [!WARNING]
> **Mains voltage and dangerous measuring voltages.** Switch the meter off and pull the mains plug before you open it or take out a board. The measuring circuit floats with the input terminals: the ground clip of an oscilloscope or logic analyser connects it to earth. Never have a high voltage on the inputs while the meter is open. You work on it at your own risk.

## Where to start
- **My meter is broken.** Read the [Introduction](Deepdive/Overview/README.md), then see [which test firmware to use](Manual/CustomFirmware/README.md#which-one-to-use). The dIAG28 Testrom leads you to a faulty board, chip or line; the [Hardware](Manual/Hardware/README.md) part explains the board you end up at. There is no fault-finding guide by symptom yet.
- **I want to know how it works.** Read the parts below in order.
- **I want to build or change something.** See [Custom firmware](Manual/CustomFirmware/README.md) and [Tools](Manual/Tools/README.md).

## The parts
| Part | What you find there |
| - | - |
| [Instrument](Manual/Instrument/README.md) | What the meter does, how it is built up, and the original Philips manuals |
| [Hardware](Manual/Hardware/README.md) | Every board: operation, schematics and PCB |
| [Philips firmware](Manual/PhilipsFirmware/README.md) | The original program, from switching on to showing a reading |
| [Custom firmware](Manual/CustomFirmware/README.md) | The dIAG28 and cAL28 Testroms, for finding faults and for adjusting the meter |
| [Tools](Manual/Tools/README.md) | The risercard, the decoders for a logic analyser, and the equipment used |

Every page has the same menu, at the top and at the bottom: the first line has the parts, the second the chapters of the part, and the third the pages of the chapter.

## Status
The manual is work in progress. It may be incomplete, and some parts may not be fully accurate yet. The start page of a part shows what is still open.

It's also moving to a new layout. The parts Hardware, Philips firmware and Custom firmware are complete in their new place. The chapters of the other parts are still in the [Deepdive](Deepdive/README.md), with the old menu, and move to `Manual` one by one.

## What's in the repository
| Folder | Contents |
| - | - |
| `Manual` | This manual |
| `Deepdive` | The chapters that haven't moved to the manual yet |
| [`Schematics`](Schematics) | KiCad files of every board, the risercard and a system sheet that joins the boards, with libraries for the Philips parts |
| [`Firmware`](Firmware) | The Philips EPROM dumps with the Ghidra project, and the custom firmware |
| [`Data`](Data) | The Philips manuals, data sheets, photos of the boards, and logic analyser captures and decoders |

If you spot something interesting or catch an error, please let me know: see [Contact](#contact).

## License
Everything I made myself is free to use: copy it, change it, build on it and enjoy it as much as you like. I'd appreciate a reference to the [GitHub page of this project](https://github.com/deqit/PhilipsPM2528); if you copy my work, please put a link to it next to the copy.

- **Documentation (the manual and the Deepdive pages), images, captures, schematics and PCB layouts:** [Creative Commons Attribution 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), full text in [LICENSE](LICENSE). You may share and adapt them for any purpose, also commercially, as long as you give credit (© Dethmer, DEQIT), link to this project and say if you made changes.
- **Code (the dIAG28 Testrom in `Firmware/Custom/dIAG28`, the cAL28 Testrom in `Firmware/Custom/cAL28`, and their shared code in `Firmware/Custom/_common`):** [MIT License](https://opensource.org/licenses/MIT), see [Firmware/Custom/dIAG28/LICENSE](Firmware/Custom/dIAG28/LICENSE) and [Firmware/Custom/cAL28/LICENSE](Firmware/Custom/cAL28/LICENSE).
- **DSView decoder PM2528 SA (`Data/DSView/Decoders/pm2528-sa`):** [GNU General Public License, version 2 or later (GPL-2.0-or-later)](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html), as stated in the header of `pd.py`. It's based on the libsigrokdecode 'Signature' decoder (© 2019 Shirow Miura), so it keeps that decoder's license.
- **DSView decoders PM2528 N30, N31, N32 and N34 (`Data/DSView/Decoders/pm2528-N30`, `pm2528-N31`, `pm2528-N32` and `pm2528-N34`):** also GPL-2.0-or-later, as stated in the headers of their `pd.py`.

This covers my own work only. The third-party material listed under [Legal notice](#legal-notice) keeps its own copyright. The Ghidra project holds the Philips firmware: my annotations are covered by CC BY 4.0, the firmware itself isn't.

## Legal notice
This is a private, non-commercial hobby project. I'm not affiliated with Philips, Fluke or any other company mentioned here. Philips and all other product and company names are trademarks of their respective owners; I use them only to identify the equipment.

I respect copyright. Some material in this repository is not mine: the original Philips documentation and the firmware dumps of the EPROMs (© Philips), the component data sheets (© their manufacturers) and photos made by others (credited where they're stored). I include them only to preserve this instrument and to explain how it works, because they're hard to find and the instrument is no longer made or supported.

If you own the rights to any of this material and want it removed, please let me know (see [Contact](#contact)). I'll remove it as soon as possible, no questions asked.

Everything here is provided as is, without any warranty. This instrument works with mains voltage and can measure dangerous voltages: if you work on one, you do so at your own risk.

## Contact
Found an error, have a question, or own a PM2528 yourself? I'd like to hear from you:
- Open an issue on [GitHub](https://github.com/deqit/PhilipsPM2528/issues) (preferred)
- Leave a comment on the [Hackaday project page](https://hackaday.io/project/203720-reviving-a-philips-pm2528-digital-multimeter)

---
<!-- menu: made by a script, do not edit -->
**Manual:** **Preface** · [Instrument](Manual/Instrument/README.md) · [Hardware](Manual/Hardware/README.md) · [Philips firmware](Manual/PhilipsFirmware/README.md) · [Custom firmware](Manual/CustomFirmware/README.md) · [Tools](Manual/Tools/README.md)
<!-- /menu -->
