# dIAG28 Testrom · Test 9
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · **Test 9** · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

> [!NOTE]
> The reference unit doesn't have the N30 and N34 cards, so test 9 has never run on real hardware. It's based on the schematics and was only checked in an emulator with a model of the cards.

Test 9 checks the outputs of the BCD output [N34](../../Hardware/N34/README.md), like the Philips test 9. It does two things at the same time: signature analysis of the card, and a pin finder that needs only a piece of wire. The pin finder shows on the display which output of the BCD socket you touched. Start with that one: it covers all the switching outputs without an analyser.

The signatures are the ones Philips printed in its signature-analysis manual. The original test ROM is lost, but for this test its data was derived from the printed signatures (see [The Philips data](#the-philips-data)). So you can use this page and the Philips drawing side by side.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What it does
N34 has two SAA1060 chips with 16 outputs each: D3404 for the low digits and D3401 for the high digits and the codes (see [N34 Operation](../../Hardware/N34/Operation.md#a-reading-from-n34s-perspective)). In each of the 16 steps the test sends the same 16 bits to both, first to D3404 with **DLEN2**, then to D3401 with **DLEN3**. The words have the same form as in the original firmware. After step 15 one more word goes to D3404, which changes nothing but belongs to the Philips pattern.

A word is 21 writes, so 21 clocks for the analyser:

| Writes | Address | What |
| :-: | - | - |
| 1 | 0x10 | Device select: **DLEN2** or **DLEN3** high |
| 18 | 0x08 | A leading 0, 16 data bits, and a 1 (use latch A) |
| 1 | 0x10 | Device select off |
| 1 | 0x08 | The load pulse: the outputs change |

A step every 5 passes of the main loop, one round takes about 1.1 s. The writes are 0.2 ms apart, slower than in the original firmware, so slow optocouplers on N30 don't change the signatures of the outputs.

**Pin finder.** START DVM (pin 46) becomes a probe. A falling edge on it sets the latch D3405B, which pulls **DA1** low, and the CPU can read that. **DLEN2** clears the latch again at the start of the next step. The test reads **DA1** after each of the two words: low after the first word means that an output of D3404 fell, low only after the second one means an output of D3401, or **PRINT**. Every output falls in its own set of steps, so after 16 steps the test knows which one is linked.

## Setup
1. Switch the meter off and pull the mains plug.
2. Put N30 in its socket X30 and connect the flat cable of N34 to X1901. Check N30 first with [test 7](Test07.md), and START DVM with [test 8](Test08.md): the pin finder needs both.
3. Leave JP1 on N34 closed (outputs at +5 V), and connect nothing else to the BCD socket.
4. For the pin finder: connect one end of a piece of wire to pin 46 (**START DVM**) of the BCD socket X3402.
5. For signatures: link pin 12 (-5 V) of the N30 connector X3001 to pin 8 (outguard zero), as in test 7. Logic 0 on N34 is then the ground of the analyser.

> [!WARNING]
> The link between pins 12 and 8 bridges the isolation between the measuring circuit and the outguard side. Connect nothing to the input terminals while it's in place, and remove it after the test. For the pin finder alone you don't need it.

The analyser settings are the same as in test 7, including the [connection points](Test07.md#setup) on N1 and the changes in DSView:

| Analyser input | Signal | Where | Edge / level |
| - | - | - | - |
| START | **SRUP** | TP1004 (CPU pin 29) | Rising |
| STOP | **SRUP** | TP1004 (or leave it open with the PM2528 SA decoder) | Rising |
| CLOCK | **/WR** | TP1009, or N30 pin 15 | Rising |
| QUAL | none | | |
| DATA | The point under test | N34, see [Expected signatures](#expected-signatures) | |
| GROUND | -5 V (logic 0) | TP1003 | |

**First check.** Put DATA on pin 15 of the BCD socket (+5 V): the decoder must show `5CU2 (693 clocks)`. Another clock count or signature means the setup is wrong, not the card.

Don't measure a signature on an output while the wire links it to pin 46. The input of START DVM pulls the high level down to about 2.7 V, and the analyser may not see that as a 1.

## What to expect
The display shows `t09.APP`: digit A is the probe, PP the pin number. The menu shows `t09  SA`; the first result takes the place of `SA`. Digit A uses only its horizontal bars, as in [test 5](Test05.md). The first result comes after one complete round. After you move the wire, wait two rounds (about 2 seconds).

| Digit | Shows |
| - | - |
| A, top bar | An edge came through: **DA1** was low |
| A, middle bar | The edges fit one of the outputs |
| A, bottom bar | **DA1** was also high |
| PP | The pin of X3402 that is linked to pin 46, `--` = not recognised |

Touch the outputs one by one with the wire. With a good card A = `≡`, and PP is the number of the pin you touch:

| Pins | What | Display |
| - | - | - |
| 1-14, 16-18, 26-35, 37-40, 42 | The outputs | The pin number, except for pins 11 and 34 |
| 11 and 34 | 10⁵ bit 1 and 10⁴ bit 4 | `11` and `34` in turn, for both: they fall in the same steps. Use the analyser to tell them apart |
| 48 | **PRINT** | `48` |
| 15, 41 and 36, 43 | Always 1 and always 0 | `--`, and A shows only its bottom bar |

| Symptom | Look at |
| - | - |
| A shows only the bottom bar on one pin | That output doesn't move: the SAA1060 pin, its pull-up, or a gate of the 10⁵ logic (pins 11, 12 and 37) |
| The same on pin 48 only | **PRINT**: D3406 and D3403C |
| The same on all outputs of D3404 | **DLEN2** doesn't arrive, or D3404 is dead |
| The same on all outputs of D3401, and on pin 48 | **DLEN3** doesn't arrive |
| The same on all outputs, but pin 48 is good | **DA0** doesn't move |
| The same on every pin | **CLOCK**, the supply, or the probe itself: check it with [test 8](Test08.md) |
| A shows only the top bar | The latch isn't cleared, or **DA1** is stuck at 0: **DLEN2**, D3405B, or N30 |
| PP shows another pin than the one you touch | Two outputs shorted together, or a mix-up in the wiring. Measure both pins with the analyser |
| A has top and bottom, but no middle | The edges fit no output: a bad contact, or a short to another signal |

## Expected signatures
Test 9 · 693 clocks per round · logic 1 = **5CU2**

A line stuck at 0 reads `0000`, a line stuck at 1 reads `5CU2`.

### BCD socket
"Chip pin" is the chip output that drives the socket pin, with the same signature.

| Signal | Socket pin | Chip pin | Signature |
| - | :-: | - | :-: |
| 10⁰ bit 1 | 1 | D3404 pin 14 | `539C` |
| 10⁰ bit 2 | 2 | D3404 pin 17 | `2110` |
| 10⁰ bit 4 | 26 | D3404 pin 21 | `ACC2` |
| 10⁰ bit 8 | 27 | D3404 pin 24 | `50U0` |
| 10¹ bit 1 | 3 | D3404 pin 23 | `0869` |
| 10¹ bit 2 | 4 | D3404 pin 20 | `7AP2` |
| 10¹ bit 4 | 28 | D3404 pin 16 | `U040` |
| 10¹ bit 8 | 29 | D3404 pin 13 | `0C02` |
| 10² bit 1 | 5 | D3404 pin 18 | `227C` |
| 10² bit 2 | 6 | D3404 pin 22 | `H939` |
| 10² bit 4 | 30 | D3404 pin 2 | `81A0` |
| 10² bit 8 | 31 | D3404 pin 10 | `U32C` |
| 10³ bit 1 | 7 | D3404 pin 12 | `7989` |
| 10³ bit 2 | 8 | D3404 pin 11 | `82FC` |
| 10³ bit 4 | 32 | D3404 pin 3 | `HA52` |
| 10³ bit 8 | 33 | D3404 pin 1 | `A8H9` |
| 10⁴ bit 1 | 9 | D3401 pin 14 | `26H0` |
| 10⁴ bit 2 | 10 | D3401 pin 17 | `56C9` |
| 10⁴ bit 4 | 34 | D3401 pin 21 | `9983` |
| 10⁴ bit 8 | 35 | D3401 pin 24 | `196H` |
| 10⁵ bit 1 | 11 | D3403 pin 10 | `CFC6` |
| 10⁵ bit 2 | 12 | D3403 pin 8 | `A8A9` |
| 10⁵ bit 4 (always 0) | 36 | - | `0000` |
| 10⁵ bit 8 (overload) | 37 | D3403 pin 2 | `F271` |
| Polarity bit 1 (always 1) | 15 | - | `5CU2` |
| Polarity bit 2 | 16 | D3401 pin 13 | `429U` |
| Polarity bit 4 | 40 | D3401 pin 18 | `6904` |
| Polarity bit 8 (always 1) | 41 | - | `5CU2` |
| Function bit 1 | 17 | D3401 pin 22 | `P9PA` |
| Function bit 2 | 18 | D3401 pin 2 | `8HA5` |
| Function bit 4 | 42 | D3401 pin 10 | `UHFF` |
| Function bit 8 (always 0) | 43 | - | `0000` |
| Range bit 1 | 13 | D3401 pin 12 | `32U6` |
| Range bit 2 | 14 | D3401 pin 11 | `C218` |
| Range bit 4 | 38 | D3401 pin 3 | `H657` |
| Range bit 8 | 39 | D3401 pin 1 | `A63P` |
| **PRINT** | 48 | D3403 pin 6 | `5CU2` |

### Inside N34
| Signal | Where | Signature |
| - | - | :-: |
| **DA0** | X3401, D3404, D3401 | `4096` |
| **DLEN2** | X3401, D3404 | `F629` |
| **DLEN3** | X3401, D3401 | `A5PC` |
| D5 bit 0 | D3401 pin 23 | `7H22` |
| D5 bit 0, inverted | D3402 pin 3 | `26H0` |
| D5 bit 1 | D3401 pin 20 | `0H4C` |
| Overload | D3401 pin 16 | `F271` |
| Overload, inverted | D3402 pin 4 | `9983` |
| 10⁵ bit 1, before the inverters | D3402 pin 11 | `CFC6` |
| 10⁵ bit 1, inverted | D3403 pin 12 | `P744` |
| 10⁵ bit 2, inverted | D3402 pin 10 | `U35C` |
| PRINT delay (40 µs) | D3406 pin 6 | `1188` |
| PRINT delay, inverted | D3406 pin 7 | `4A7A` |
| **DA1**, pin 46 not linked | X3401 | `5CU2` |
| **DA1**, pin 46 linked to pin 48 (**PRINT**) | X3401 | `5336` |

**PRINT** itself reads `5CU2`: its pulse of 0.9 ms falls between two clocks. That signature says nothing about the pulse, so use the pin finder or a scope for it.

The signatures of **DLEN2**, **DLEN3** and the PRINT delay depend on speed: the load pulse comes 25 µs after the device select goes off. With slower optocouplers on N30 **DLEN2** reads `5F73`, **DLEN3** `C463` and pin 6 of D3406 `0000`, while the outputs still have the right signatures.

## The Philips data
The Philips manual gives the setup and the signatures of its test 9, but not the data. The logic-1 signature `5CU2` fits a round of 693 clocks: 33 words of 21 writes. For every output, the values in the 16 steps that give the printed signature were then determined. They turned out to be simple: the first eight outputs of each chip carry `00011110` and its seven shifts, the other eight `11010010` and its shifts, and the pattern repeats after 8 steps.

With this data all the signatures in the Philips drawing come out, also the ones that weren't used to find it: the gates of the 10⁵ logic, **DA0**, **DLEN2** and **DLEN3**, the PRINT delay, and **DA1** with **PRINT** linked to START DVM.

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · **Test 9** · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
