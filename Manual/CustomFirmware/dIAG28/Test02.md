# dIAG28 Testrom · Test 2
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · **Test 2** · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

Test 2 checks the outputs of the N2 expanders by signature analysis, like the Philips test 2 (display/keyboard LEDs). Every output line of D201 and D202 gets its own pattern; an analyser on a pin shows the signature below when the line works. The general description is on the [Signature analysis](SignatureAnalysis.md) page, the analyser settings are in the [Manual](Manual.md#connecting-the-analyser).

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What it writes
| Device | Ports | Pattern |
| - | - | - |
| D201 | P4, P6, P7 | P4: counter, P6/P7: the P6/P7 patterns |
| D202 | P4-P7 | The four patterns |

D201 P5 (keyboard rows) is an input and isn't written. A step every 5 passes of the main loop (about 50 ms), so one round of 16 steps takes 0.84 s and the LEDs visibly count. The display shows `t02` while the test runs. Select it in the menu (see the [Manual](Manual.md#the-test-menu)).

## Setup
START, STOP, CLOCK and the ground are on the motherboard N1, around the CPU D1809; QUAL and DATA are on the display unit N2. These are the general settings of the [Manual](Manual.md#connecting-the-analyser).

| Analyser input | Signal | Where | Edge / level |
| - | - | - | - |
| START | **SRUP** | N1 TP1004 (CPU pin 29) | Rising |
| STOP | **SRUP** | N1 TP1004 (or leave it open with the PM2528 SA decoder) | Rising |
| CLOCK | **PROG** | N1 TP1005 (CPU pin 25), or pin 7 of the expander on N2 | Falling |
| QUAL | /CS of the device under test | N2: D201 pin 6 (from D212 pin 4), D202 pin 6 (from D212 pin 5) | Low |
| DATA | The expander pin under test | D201 / D202, see [Expected signatures](#expected-signatures) | |
| GROUND | -5 V (logic 0) | N1 TP1003 | |

![N1 analyser connection points](assets/Testrom_N1_AnalyserPoints.png "N1 PCB: the connection points of the signature analyser")

![N2 /CS lines](assets/Testrom_N2_CSLines.png "N2 PCB: the /CS lines of D201 and D202 (QUAL)")

**With DSView.** Load `PM2528-SA_DSView.dsc` and compare with the example capture of D201 pin 2: see [DSView decoders](../../../Deepdive/Tools/DSView.md#pm2528-sa). The configuration fits this test as it is (0 **SRUP**, 1 **PROG**, 2 /CS, 4 DATA, 5 MHz).

**First check.** Put DATA on pin 24 of the expander (VCC, 0 V = logic 1): the decoder must show the logic-1 value of that device (D201 `59A4 (48 clocks)`, D202 `A70F (64 clocks)`) and "Logic 1". Another clock count or signature means the setup is wrong (most often QUAL on the wrong /CS), not the board.

## What to expect
**What you see.** The test writes its patterns to the lamp drivers, so the display unit goes haywire: that's normal.
- The digits keep showing `t02`; the test doesn't touch them.
- The decimal points, the sign (+, −), the Vpeak marks, the mode lamps (INT, EXT, MAN, AUTO, OFFSET, HR, REMOTE) and the unit and function lamps flicker in an apparently random way, about 20 changes per second.
- The unit and function lamps come from the 4-bit codes on D202 P4 and P5: codes 10-15 light nothing, so these lamps are dark part of the time.
- The flicker repeats every 0.84 s (16 steps), always in the same order.

A lamp that never lights, or never goes out, points to that lamp, its driver or its expander line. To find out which, measure.

**What you measure.** After the first check (see [Setup](#setup)), probe the pins in the tables below. A wrong signature on a pin means a fault between the CPU and that pin; a right one at the expander pin and a dead lamp means the fault is further on (driver, decoder, lamp).

## Expected signatures
Measured at the 8243 pins. Behind an inverting stage (the ULN2003s D1704 and D203) use the **Inverted** column: the pin value XOR logic 1. A line stuck at 0 reads `0000`, a line stuck at 1 reads the logic-1 value.

### N2 D201
Test 2 · 48 clocks per round · logic 1 = **59A4**

| Line | Pin | Signal | Signature | Inverted |
| - | :-: | - | :-: | :-: |
| P40 | 2 | Key column 0 | `54H9` | `0H7H` |
| P41 | 3 | Key column 1 | `38U3` | `6157` |
| P42 | 4 | Key column 2 | `0193` | `5837` |
| P43 | 5 | Key column 3 | `FFPA` | `954P` |
| P60 | 20 | Key column AUTO/DOWN/UP/OFFSET | `AAA5` | `U301` |
| P61 | 19 | OFFSET LED | `7A0F` | `23A8` |
| P62 | 18 | REMOTE LED | `43AA` | `1A0P` |
| P63 | 17 | HR LED | `0UC3` | `5617` |
| P70 | 13 | INT LED | `27UH` | `7P59` |
| P71 | 14 | EXT LED | `69A5` | `3001` |
| P72 | 15 | MAN LED | `P854` | `C1U0` |
| P73 | 16 | AUTO LED | `9A95` | `F331` |

### N2 D202
Test 2 · 64 clocks per round · logic 1 = **A70F**

| Line | Pin | Signal | Signature | Inverted |
| - | :-: | - | :-: | :-: |
| P40 | 2 | Unit code bit 0 | `3H28` | `9A24` |
| P41 | 3 | Unit code bit 1 | `U8H5` | `5UH9` |
| P42 | 4 | Unit code bit 2 | `CCF9` | `1FF5` |
| P43 | 5 | Unit code bit 3 | `6822` | `FU2P` |
| P50 | 1 | Function code bit 0 | `62UP` | `F5U2` |
| P51 | 23 | Function code bit 1 | `A18P` | `0682` |
| P52 | 22 | Function code bit 2 | `69U5` | `FPU9` |
| P53 | 21 | Function code bit 3 | `AA85` | `0H89` |
| P60 | 20 | Sign + | `P1C8` | `46C4` |
| P61 | 19 | Sign − | `P43H` | `4331` |
| P62 | 18 | Vpeak low mark | `5142` | `U64P` |
| P63 | 17 | Vpeak high mark | `8400` | `230F` |
| P70 | 13 | Decimal point line 0 | `F656` | `615A` |
| P71 | 14 | Decimal point line 1 | `2P35` | `8939` |
| P72 | 15 | Decimal point line 2 | `02F2` | `A5FP` |
| P73 | 16 | Decimal point line 3 | `84UC` | `23U7` |

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · **Test 2** · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
