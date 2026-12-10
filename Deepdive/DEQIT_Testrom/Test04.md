# DEQIT Testrom · Test 4
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; DEQIT Testrom › [Overview](README.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · **Test 4** · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)

Test 4 checks the motherboard expanders D1701-D1703 and the lines to the relays and the option cards by signature analysis, like the Philips test 4 (analog control). The general description and the analyser settings are on the [Signature analysis](SignatureAnalysis.md) page.

> [!WARNING]
> Work in progress. This firmware is a thought process under development: nothing on these pages has been tested on the instrument yet. Code, tables and signatures may still change.

## What it writes
| Device | Ports |
| - | - |
| D1701 | P4-P7 |
| D1702 | P4-P7 |
| D1703 | P5-P7 |

D1703 P4 (status inputs) isn't written. A step every 2 passes of the main loop (about 20 ms), so the relays can follow; one round takes 0.37 s and the relays click along. Without an input signal the relay combinations are harmless (the Philips test 4 does the same). D1702 P60 (**/ES_Enable**, probe supply) and P70 (**/DH_SAMPLE**) toggle too; they are candidates for a mask later. The display shows `t 4` while the test runs.

| | |
| - | - |
| Table | `SaTest04` in `SignatureAnalysis/SAData.a48`: 11 targets |
| Code | `TST_Test04Init`, `TST_Test04Step` in `Tests/Test_04.a48` |

## Expected signatures
Measured at the 8243 pins. Behind an inverting stage (the ULN2003s D1704 and D203) use the **Inverted** column: the pin value XOR logic 1. A line stuck at 0 reads `0000`, a line stuck at 1 reads the logic-1 value.

> [!NOTE]
> These values are computed, and checked by running the firmware in an emulator; they haven't been measured on the instrument yet. They assume a port keeps its old value until **PROG** of its own write rises. If a first measurement shows otherwise, every stream shifts by one clock and the table is recomputed.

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
DEQIT Testrom › [Overview](README.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · **Test 4** · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)
