# DEQIT Testrom · Test 2
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; DEQIT Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · **Test 2** · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)

Test 2 checks the outputs of the N2 expanders by signature analysis, like the Philips test 2 (display/keyboard LEDs). Every output line of D201 and D202 gets its own pattern; an analyser on a pin shows the signature below when the line works. The general description and the analyser settings are on the [Signature analysis](SignatureAnalysis.md) page.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What it writes
| Device | Ports | Pattern |
| - | - | - |
| D201 | P4, P6, P7 | P4: counter, P6/P7: the P6/P7 patterns |
| D202 | P4-P7 | The four patterns |

D201 P5 (keyboard rows) is an input and isn't written. A step every 5 passes of the main loop (about 50 ms), so one round of 16 steps takes 0.84 s and the LEDs visibly count. The display shows `t 02` while the test runs. Select it in the menu (see the [Manual](Manual.md#the-test-menu)).

| | |
| - | - |
| Table | `SaTest02` in `SignatureAnalysis/SAData.a48`: 7 targets |
| Code | `TST_Test02Init`, `TST_Test02Step` in `Tests/Test_02.a48` |

## What to expect
**What you see.** The test writes its patterns to the lamp drivers, so the display unit goes haywire: that's normal.
- The digits keep showing `t 02`; the test doesn't touch them.
- The decimal points, the sign (+, −), the Vpeak marks, the mode lamps (INT, EXT, MAN, AUTO, OFFSET, HR, REMOTE) and the unit and function lamps flicker in an apparently random way, about 20 changes per second.
- The unit and function lamps come from the 4-bit codes on D202 P4 and P5: codes 10-15 light nothing, so these lamps are dark part of the time.
- The flicker repeats every 0.84 s (16 steps), always in the same order.

A lamp that never lights, or never goes out, points to that lamp, its driver or its expander line. To find out which, measure.

**What you measure.** Set up the analyser as on the [Signature analysis](SignatureAnalysis.md#analyser-settings) page: START and STOP on **SRUP**, CLOCK on **PROG**, QUAL on /CS of the device you measure (D201 or D202, pin 6; see [Where to connect](SignatureAnalysis.md#where-to-connect)). With DSView, load the ready configuration and compare with the example capture of D201 pin 2: see [Logic analyser (DSView)](SignatureAnalysis.md#logic-analyser-dsview).

![N2 /CS lines](assets/Testrom_N2_CSLines.png "N2 PCB: the /CS lines of D201 and D202 (QUAL)")

 First check logic 1 (the value below each device header): if that's wrong, the analyser setup is wrong, not the board. Then probe the pins in the tables below. A wrong signature on a pin means a fault between the CPU and that pin; a right one at the expander pin and a dead lamp means the fault is further on (driver, decoder, lamp).

## Expected signatures
Measured at the 8243 pins. Behind an inverting stage (the ULN2003s D1704 and D203) use the **Inverted** column: the pin value XOR logic 1. A line stuck at 0 reads `0000`, a line stuck at 1 reads the logic-1 value.

### N2 D201
Test 2 · 48 clocks per round · logic 1 = **59A4**

| Line | Pin | Signal | Signature | Inverted | Verified on device |
| - | :-: | - | :-: | :-: | :-: |
| P40 | 2 | Key column 0 | `54H9` | `0H7H` | ✅ |
| P41 | 3 | Key column 1 | `38U3` | `6157` | ✅ |
| P42 | 4 | Key column 2 | `0193` | `5837` |  |
| P43 | 5 | Key column 3 | `FFPA` | `954P` |  |
| P60 | 20 | Key column AUTO/DOWN/UP/OFFSET | `AAA5` | `U301` |  |
| P61 | 19 | OFFSET LED | `7A0F` | `23A8` |  |
| P62 | 18 | REMOTE LED | `43AA` | `1A0P` |  |
| P63 | 17 | HR LED | `0UC3` | `5617` |  |
| P70 | 13 | INT LED | `27UH` | `7P59` |  |
| P71 | 14 | EXT LED | `69A5` | `3001` |  |
| P72 | 15 | MAN LED | `P854` | `C1U0` |  |
| P73 | 16 | AUTO LED | `9A95` | `F331` |  |

### N2 D202
Test 2 · 64 clocks per round · logic 1 = **A70F**

| Line | Pin | Signal | Signature | Inverted | Verified on device |
| - | :-: | - | :-: | :-: | :-: |
| P40 | 2 | Unit code bit 0 | `3H28` | `9A24` |  |
| P41 | 3 | Unit code bit 1 | `U8H5` | `5UH9` |  |
| P42 | 4 | Unit code bit 2 | `CCF9` | `1FF5` |  |
| P43 | 5 | Unit code bit 3 | `6822` | `FU2P` |  |
| P50 | 1 | Function code bit 0 | `62UP` | `F5U2` |  |
| P51 | 23 | Function code bit 1 | `A18P` | `0682` |  |
| P52 | 22 | Function code bit 2 | `69U5` | `FPU9` |  |
| P53 | 21 | Function code bit 3 | `AA85` | `0H89` |  |
| P60 | 20 | Sign + | `P1C8` | `46C4` |  |
| P61 | 19 | Sign − | `P43H` | `4331` |  |
| P62 | 18 | Vpeak low mark | `5142` | `U64P` |  |
| P63 | 17 | Vpeak high mark | `8400` | `230F` |  |
| P70 | 13 | Decimal point line 0 | `F656` | `615A` |  |
| P71 | 14 | Decimal point line 1 | `2P35` | `8939` |  |
| P72 | 15 | Decimal point line 2 | `02F2` | `A5FP` |  |
| P73 | 16 | Decimal point line 3 | `84UC` | `23U7` |  |

---
DEQIT Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · **Test 2** · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)
