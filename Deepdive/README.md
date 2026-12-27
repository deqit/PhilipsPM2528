# Deepdive
An explanation of how the PM2528 works, board by board. If you're new to the meter, start with the overview.

> [!NOTE]
> These pages are moving to the new manual, one by one. It starts at the [preface](../README.md).

### Overview
- See [PM2528 Overview](Overview/README.md "A very broad overview")
### Motherboard and display
- See [Motherboard (N1)](../Manual/Hardware/N1/README.md "Motherboard (N1)")
- See [Display Unit (N2)](../Manual/Hardware/N2/README.md "Display Unit (N2)")
### Firmware
- See [Firmware: memory, I/O and ports](../Manual/PhilipsFirmware/README.md "Firmware: memory, I/O and ports")
- See [dIAG28 Testrom: test firmware](dIAG28/README.md "dIAG28 Testrom: test firmware for repair and signature analysis")
- See [cAL28 Testrom: calibration firmware](cAL28/README.md "cAL28 Testrom: calibration firmware for the analog boards")

There are three firmwares for the PM2528. Each one is a pair of 2 KB EPROMs for the sockets D1810 and D1813, so you use one at a time. The cAL28 Testrom comes in two versions, because its tests don't fit in one pair. One [One ROM](Tools/README.md#one-rom) can hold them all.

| | [Philips](../Manual/PhilipsFirmware/README.md) | [dIAG28 Testrom](dIAG28/README.md) | [cAL28 Testrom](cAL28/README.md) |
| - | - | - | - |
| Purpose | Normal use: the meter as Philips made it | Find a fault in the digital part | Check and adjust the analog part |
| Works on | The whole meter | CPU, display, keys, relay drivers, interrupts, option cards | N20 to N25, and N1 |
| Card N20 | In | Taken out | In |
| Operated with | The front keys, or the IEC bus | A trigger button on **XC20** | The front keys |
| You need | - | For most tests a signature analyser | For test N20 nothing; a reference meter for N21; a scope and a stable voltage for N22; five resistors for N23; a function generator, a scope and a true rms meter for N24 and N25, and a current source up to 1 A for N1 |
| Images in `Firmware` | `Philips` | `Custom/dIAG28` | `Custom/cAL28` |
| Tests | - | 0 to 12, and 99 | cAL28-1: N20 to N23; cAL28-2: N24, N25 and N1 |

For a repair, start with the dIAG28 Testrom: the cAL28 Testrom only works when the digital part is good. For the adjustments, go on with the cAL28 Testrom.

### ADC
- See [ADC Overview](../Manual/Hardware/ADC/README.md "The ADC in more detail")
- See [ADC Control (Expansionboard N20)](../Manual/Hardware/N20/README.md "ADC Control (Expansionboard N20)")
- See [ADC Analog (Expansionboard N21)](../Manual/Hardware/N21/README.md "ADC Analog (Expansionboard N21)")
### DC and resistance
- See [DC Amplifier (Expansionboard N22)](../Manual/Hardware/N22/README.md "DC Amplifier (Expansionboard N22)")
- See [Current Source (Expansionboard N23)](../Manual/Hardware/N23/README.md "Current Source (Expansionboard N23)")
### AC
- See [AC Amplifier (Expansionboard N24)](../Manual/Hardware/N24/README.md "AC Amplifier (Expansionboard N24)")
- See [RMS Converter (Expansionboard N25)](../Manual/Hardware/N25/README.md "RMS Converter (Expansionboard N25)")
- See [HF Unit (Expansionboard N26)](../Manual/Hardware/N26/README.md "HF Unit (Expansionboard N26)")
- See [Peak Detector (Expansionboard N27)](../Manual/Hardware/N27/README.md "Peak Detector (Expansionboard N27)")
### Outguard
- See [Galvanic Separation (Expansionboard N30)](../Manual/Hardware/N30/README.md "Galvanic Separation (Expansionboard N30)")
- See [Analog Output (Expansionboard N31)](../Manual/Hardware/N31/README.md "Analog Output (Expansionboard N31)")
- See [IEC-Bus Interface (Expansionboard N32)](../Manual/Hardware/N32/README.md "IEC-Bus Interface (Expansionboard N32)")
- See [BCD Output (Expansionboard N34)](../Manual/Hardware/N34/README.md "BCD Output (Expansionboard N34)")
### Risercard
- See [PM2528 Risercard](Risercard/README.md "A Risercard for testing the Expansionboards")
### Tools
- See [Tools](Tools/README.md "The tools used for the reverse engineering")
- See [DSView decoders](Tools/DSView.md "Logic analyser decoders for the signatures and the option boards")

Back to the [main page](../README.md).
