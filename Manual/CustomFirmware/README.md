# Custom firmware
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [Philips firmware](../PhilipsFirmware/README.md) · **Custom firmware** · [Tools](../Tools/README.md)<br>
**Custom firmware:** [dIAG28 Testrom](../../Deepdive/dIAG28/README.md) · [cAL28 Testrom](../../Deepdive/cAL28/README.md)
<!-- /menu -->

This part covers the firmware that was developed for this project. It doesn't replace the original firmware in daily use: it turns the meter into its own test set. You put it in the sockets of the Philips EPROMs, run the tests, and put the originals back.

## Contents
| Chapter | What you find there |
| - | - |
| [dIAG28 Testrom](../../Deepdive/dIAG28/README.md) | Tests for the digital part: CPU, display, keys, relay drivers, interrupts and option boards |
| [cAL28 Testrom](../../Deepdive/cAL28/README.md) | Tests for checking and adjusting the analog part: N20 to N25 and the motherboard |

## Which one to use
For a repair, start with the dIAG28 Testrom: the cAL28 Testrom only works when the digital part is good. For the adjustments, go on with the cAL28 Testrom.

There are three firmwares for the PM2528. Each one is a pair of 2 KB EPROMs for the sockets D1810 and D1813, so you use one at a time. The cAL28 Testrom comes in two versions, because its tests don't fit in one pair. One [One ROM](../../Deepdive/Tools/README.md#one-rom) can hold them all.

| | [Philips](../PhilipsFirmware/README.md) | [dIAG28 Testrom](../../Deepdive/dIAG28/README.md) | [cAL28 Testrom](../../Deepdive/cAL28/README.md) |
| - | - | - | - |
| Purpose | Normal use: the meter as Philips made it | Find a fault in the digital part | Check and adjust the analog part |
| Works on | The whole meter | CPU, display, keys, relay drivers, interrupts, option cards | N20 to N25, and N1 |
| Card N20 | In | Taken out | In |
| Operated with | The front keys, or the IEC bus | A trigger button on **XC20** | The front keys |
| You need | - | For most tests a signature analyser | For test N20 nothing; a reference meter for N21; a scope and a stable voltage for N22; five resistors for N23; a function generator, a scope and a true rms meter for N24 and N25, and a current source up to 1 A for N1 |
| Images in `Firmware` | `Philips` | `Custom/dIAG28` | `Custom/cAL28` |
| Tests | - | 0 to 12, and 99 | cAL28-1: N20 to N23; cAL28-2: N24, N25 and N1 |

## Files
| What | Where |
| - | - |
| Source code and ROM images | [`Firmware/Custom`](../../Firmware/Custom) |
| Configuration for the One ROM, with all firmwares | [`Firmware/OneromSet.json`](../../Firmware/OneromSet.json) |
| Script that programs the One ROM | [`Firmware/FlashFirmware.ps1`](../../Firmware/FlashFirmware.ps1) |

## Status
| Firmware | Status |
| - | - |
| dIAG28 Testrom | Tests 7 to 11 are for option boards that the reference unit doesn't have. They have only run in an emulator |
| cAL28 Testrom | Work in progress: tests N1 and N21 to N25 are new and haven't been verified on a meter yet, and neither has step 4 of test N20 |

---
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [Philips firmware](../PhilipsFirmware/README.md) · **Custom firmware** · [Tools](../Tools/README.md)<br>
**Custom firmware:** [dIAG28 Testrom](../../Deepdive/dIAG28/README.md) · [cAL28 Testrom](../../Deepdive/cAL28/README.md)
<!-- /menu -->
