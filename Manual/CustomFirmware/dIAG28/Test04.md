# dIAG28 Testrom · Test 4
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · **Test 4** · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

Test 4 checks the motherboard expanders D1701-D1703 and the lines to the relays and the option cards by signature analysis, like the Philips test 4 (analog control). The general description is on the [Signature analysis](SignatureAnalysis.md) page, the analyser settings are in the [Manual](Manual.md#connecting-the-analyser).

![Test 4 on the PM2528](assets/Test04_PM2528Display.jpg "Test 4 on the PM2528: the display shows t04  SA, the logic analyser is connected")

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What it writes
| Device | Ports |
| - | - |
| D1701 | P4-P7 |
| D1702 | P4-P7 |
| D1703 | P5-P7 |

D1703 P4 (status inputs) isn't written. A step every 2 passes of the main loop (about 20 ms), so the relays can follow; one round takes 0.37 s and the relays click along. Without an input signal the relay combinations are harmless (the Philips test 4 does the same). D1702 P60 (**/ES_Enable**, probe supply) and P70 (**/DH_SAMPLE**) toggle too; they are candidates for a mask later. The display shows `t04  SA` while the test runs. Select it in the menu (see the [Manual](Manual.md#the-test-menu)).

## Setup
All connections are on the motherboard N1: START, STOP, CLOCK and the ground around the CPU D1809, QUAL and DATA at the expanders D1701-D1703. These are the general settings of the [Manual](Manual.md#connecting-the-analyser).

| Analyser input | Signal | Where | Edge / level |
| - | - | - | - |
| START | **SRUP** | TP1004 (CPU pin 29) | Rising |
| STOP | **SRUP** | TP1004 (or leave it open with the PM2528 SA decoder) | Rising |
| CLOCK | **PROG** | TP1005 (CPU pin 25), or pin 7 of the expander | Falling |
| QUAL | /CS of the device under test | D1701 pin 6 (from D1803 pin 12), D1702 pin 6 (D1803 pin 11), D1703 pin 6 (D1803 pin 10) | Low |
| DATA | The expander pin under test | D1701-D1703, see [Expected signatures](#expected-signatures) | |
| GROUND | -5 V (logic 0) | TP1003 | |

![N1 analyser connection points](assets/Testrom_N1_AnalyserPoints.png "N1 PCB: the connection points of the signature analyser")

![N1 /CS lines](assets/Testrom_N1_CSLines.png "N1 PCB: the /CS lines of D1701-D1703 (QUAL)")

**With DSView.** Load `PM2528-SA.dsc` (see [DSView decoders](../../Tools/DSView/SA.md)); the channels and decoder fit this test as they are (0 **SRUP**, 1 **PROG**, 2 /CS, 4 DATA, 5 MHz). Only move the QUAL and DATA probes to the motherboard.

**First check.** Put DATA on pin 24 of the expander (VCC, 0 V = logic 1): the decoder must show the logic-1 value of that device (D1701 and D1702 `A70F (64 clocks)`, D1703 `59A4 (48 clocks)`) and "Logic 1". Another clock count or signature means the setup is wrong (most often QUAL on the wrong /CS), not the board.

## What to expect
**What you see and hear.** The test writes its patterns to the relay drivers on the motherboard, so the relays on the motherboard and the cards click along: that's normal.
- The digits keep showing `t04  SA`; the test doesn't touch them, and the N2 lamps stay as the menu left them.
- The relays change every step, about 50 times a second, and the pattern repeats every 0.37 s (16 steps).
- Without an input signal the relay combinations are harmless, as in the Philips test 4. Don't connect anything to the inputs while the test runs.
- D1702 P60 (**/ES_Enable**, probe supply) and P70 (**/DH_SAMPLE**) toggle too.

A relay that never clicks points to that relay, its driver or its expander line. To find out which, use the [relay test](../cAL28/TestRelays.md) of the cAL28 Testrom: it switches them one by one.

**What you measure.** After the first check (see [Setup](#setup)), probe the pins in the tables below. A wrong signature on a pin means a fault between the CPU and that pin; a right one at the expander pin and a relay that doesn't switch means the fault is further on (driver, relay).

## Expected signatures
Measured at the 8243 pins. Behind an inverting stage (the ULN2003s D1704 and D203) use the **Inverted** column: the pin value XOR logic 1. A line stuck at 0 reads `0000`, a line stuck at 1 reads the logic-1 value.

### D1701
Test 4 · 64 clocks per round · logic 1 = **A70F**

| Line | Pin | Signal | Signature | Inverted |
| - | :-: | - | :-: | :-: |
| P40 | 2 | K2306 | `3H28` | `9A24` |
| P41 | 3 | K2305 | `U8H5` | `5UH9` |
| P42 | 4 | K2304 | `CCF9` | `1FF5` |
| P43 | 5 | K2303 | `6822` | `FU2P` |
| P50 | 1 | K2307 | `62UP` | `F5U2` |
| P51 | 23 | K2302 | `A18P` | `0682` |
| P52 | 22 | K2301 | `69U5` | `FPU9` |
| P53 | 21 | K1307 | `AA85` | `0H89` |
| P60 | 20 | K1610 | `P1C8` | `46C4` |
| P61 | 19 | K1607 | `P43H` | `4331` |
| P62 | 18 | K1606 | `5142` | `U64P` |
| P63 | 17 | K1608 | `8400` | `230F` |
| P70 | 13 | K1304+K1305 | `F656` | `615A` |
| P71 | 14 | K1605 | `2P35` | `8939` |
| P72 | 15 | K2201+K2202 | `02F2` | `A5FP` |
| P73 | 16 | K1301+K1306 | `84UC` | `23U7` |

Example: D1701 pin 2 (P40, K2306) in DSView. The decoder shows `3H28 (64 clocks)` in every round, the value in the table.

![D1701 pin 2 in DSView](assets/Test04_D1701_2.png "Test 4 in DSView: D1701 pin 2 gives 3H28 (64 clocks) in every round of 0.37 s")

### D1702
Test 4 · 64 clocks per round · logic 1 = **A70F**

| Line | Pin | Signal | Signature | Inverted |
| - | :-: | - | :-: | :-: |
| P40 | 2 | K1401 | `3H28` | `9A24` |
| P41 | 3 | K1602 | `U8H5` | `5UH9` |
| P42 | 4 | K1302 | `CCF9` | `1FF5` |
| P43 | 5 | K1603 | `6822` | `FU2P` |
| P50 | 1 | K1601 | `62UP` | `F5U2` |
| P51 | 23 | K1201 | `A18P` | `0682` |
| P52 | 22 | K1402 | `69U5` | `FPU9` |
| P53 | 21 | K1604 | `AA85` | `0H89` |
| P60 | 20 | **/ES_Enable** | `P1C8` | `46C4` |
| P61 | 19 | ADC mux A2 | `P43H` | `4331` |
| P62 | 18 | ADC mux A0 | `5142` | `U64P` |
| P63 | 17 | ADC mux A1 | `8400` | `230F` |
| P70 | 13 | **/DH_SAMPLE** | `F656` | `615A` |
| P71 | 14 | K2604+K2605 | `2P35` | `8939` |
| P72 | 15 | K2602+K2603 | `02F2` | `A5FP` |
| P73 | 16 | K2601 | `84UC` | `23U7` |

### D1703
Test 4 · 48 clocks per round · logic 1 = **59A4**

| Line | Pin | Signal | Signature | Inverted |
| - | :-: | - | :-: | :-: |
| P50 | 1 | N27 SEL | `6F2A` | `358P` |
| P51 | 23 | K1609 | `3960` | `60F4` |
| P52 | 22 | K2501 | `FH79` | `94HH` |
| P53 | 21 | N27 **/RESET** | `9833` | `F197` |
| P60 | 20 | K1403 | `AAA5` | `U301` |
| P61 | 19 | K1404 | `7A0F` | `23A8` |
| P62 | 18 | K1405 | `43AA` | `1A0P` |
| P63 | 17 | K1406 | `0UC3` | `5617` |
| P70 | 13 | K1204 | `27UH` | `7P59` |
| P71 | 14 | K1203 | `69A5` | `3001` |
| P72 | 15 | K1202 | `P854` | `C1U0` |
| P73 | 16 | K1303+K2701 | `9A95` | `F331` |

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · **Test 4** · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
