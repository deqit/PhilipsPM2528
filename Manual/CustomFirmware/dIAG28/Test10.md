# dIAG28 Testrom · Test 10
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · **Test 10** · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

> [!NOTE]
> The reference unit doesn't have the N30 and N31 cards, so test 10 has never run on real hardware. It's based on the schematics and was only checked in an emulator with a model of the cards.

Test 10 checks the analog output [N31](../../Hardware/N31/README.md), like the Philips test 10. It has four parts, and any key on the front panel goes to the next one:

| Display | Part | You need |
| - | - | - |
| `t10.1.SA` | The receiver: the serial data, the digit selection and the +500 adder (Philips test 10A) | Analyser |
| `t10.2.SA` | The counters that make the pulse width (Philips test 10B). The reading is always 173456 | Analyser, or a voltmeter |
| `t10.3` | The reading 000000 | Voltmeter |
| `t10.4` | The reading 239999, the largest one without overload | Voltmeter |

Start with the voltmeter in parts 2, 3 and 4: if the voltages are right in all positions of DIGIT SELECT, nearly the whole card works. The signatures are the ones Philips printed in its signature-analysis manual: as in [test 9](Test09.md#the-philips-data) the data of the original test ROM was derived from them (see [The Philips data](#the-philips-data)).

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## Setup
1. Switch the meter off and pull the mains plug.
2. Put N30 in its socket X30 and N31 in X31. Check N30 first with [test 7](Test07.md): all data for N31 goes through it.
3. For the voltages: connect a voltmeter to the **HI** and **LO** jacks of the analog output.
4. For signatures: put N31 on an extender card, and link pin 12 (-5 V) of the N30 connector X3001 to pin 8 (outguard zero), as in test 7. Logic 0 on N31 is then the ground of the analyser.

> [!WARNING]
> The link between pins 12 and 8 bridges the isolation between the measuring circuit and the outguard side. Connect nothing to the input terminals while it's in place, and remove it after the test. For the voltages you don't need it.

## The voltages
In parts 2, 3 and 4 the test sends the same reading twice per second, so after you turn DIGIT SELECT the output follows at the next transfer. Wait about a second before you read the voltmeter.

| DIGIT SELECT | `t10.2.SA` (173456) | `t10.3` (000000) | `t10.4` (239999) |
| :-: | -: | -: | -: |
| A | 0.694 V | 0.000 V | 0.960 V |
| B | 0.734 V | 0.000 V | 0.399 V |
| C | 0.234 V | 0.500 V | 0.899 V |
| D | 0.345 V | 0.000 V | 0.999 V |
| E | 0.845 V | 0.500 V | 0.499 V |
| F | 0.456 V | 0.000 V | 0.999 V |
| G | 0.956 V | 0.500 V | 0.499 V |

How the switch positions work is on the [N31 Operation](../../Hardware/N31/Operation.md#output-scaling) page. The values are calculated with a **Vref** of exactly 1.024 V. `t10.3` in position B shows the offset (**Voffset**, R3105), and `t10.4` in position D the full scale (**Cal**, R3103).

| Symptom | Look at |
| - | - |
| 0 V in every part and position | **DLEN1**, **CLOCK** or **DA0** don't arrive, the switch D3115, the output buffer, or the oscillator doesn't run (TP3103) |
| All voltages wrong by the same factor | **Vref**: R3103, R3101, R3102, A3101 |
| All voltages wrong by the same amount | The offset: R3105, V3101, or the -7 V (TP3104) |
| About 1 V in every part and position | **TC** (TP3105) stays low: the counters D3106-D3109 don't run |
| Only position A is wrong | D3114B/C, D3106, or the LOAD decoder D3113A/D3111 |
| Only C, E and G are wrong | The adder: D3105, D3110B, D3112A, D3114A/D |
| Only D and E, or only F and G are wrong | The clock gate: D3103, D3113B/C, D3110A |
| One digit is wrong | Its counter, or the shift register D3101/D3102: go on with the signatures |

## Part 1: the receiver
Set DIGIT SELECT to position **C** (only the [switch decoder](#the-switch-decoder) table needs the other positions). The analyser settings are the same as in test 7, including the [connection points](Test07.md#setup) on N1 and the changes in DSView:

| Analyser input | Signal | Where | Edge / level |
| - | - | - | - |
| START | **SRUP** | TP1004 (CPU pin 29) | Rising |
| STOP | **SRUP** | TP1004 (or leave it open with the PM2528 SA decoder) | Rising |
| CLOCK | **/WR** | TP1009, or N30 pin 15 | Rising |
| QUAL | none | | |
| DATA | The point under test | N31 | |
| GROUND | -5 V (logic 0) | TP1003 | |

Philips starts on the falling edge of **SRUP**. That gives the same signatures here, because there are no writes while **SRUP** is high.

**First check.** Put DATA on pin 5 of N31 (+5 V): the decoder must show `C340 (260 clocks)`. Another clock count or signature means the setup is wrong, not the card.

### Expected signatures
Test 10 part 1 · DIGIT SELECT in position C · 260 clocks per round · logic 1 = **C340**

| Signal | Where | Signature |
| - | - | :-: |
| **DA0** | X3101 pin 18, D3101 pin 2 | `749C` |
| **DLEN1** | X3101 pin 17 | `5750` |
| **DLEN1**, inverted | D3112 pin 15, D3101 and D3102 pin 1 | `P410` |
| Clock gate open | D3110 pin 3 | `C340` |
| Clock counter, 4 | D3103 pin 6 | `C3AU` |
| Clock counter, 8 | D3103 pin 5 | `P300` |
| Clock counter, 16 | D3103 pin 3 | `C403` |
| Clock counter, 20 | D3113 pin 9 | `60AA` |
| Serial data to D3102 | D3101 pin 10 | `U805` |
| D5 bit 8 | D3101 pin 4 | `U1CA` |
| D5 bit 4 | D3101 pin 5 | `33H3` |
| D5 bit 2 | D3101 pin 6 | `F004` |
| D5 bit 1 | D3101 pin 7 | `4C43` |
| D4 bit 8 | D3101 pin 14 | `F92A` |
| D4 bit 4 | D3101 pin 13 | `C4UP` |
| D4 bit 2 | D3101 pin 12 | `302U` |
| D4 bit 1 | D3101 pin 11 | `0C5U` |
| D3 bit 8 | D3102 pin 4 | `P613` |
| D3 bit 4 | D3102 pin 5 | `4097` |
| D3 bit 2 | D3102 pin 6 | `7344` |
| D3 bit 1 | D3102 pin 7 | `UFFA` |
| D2 bit 8 | D3102 pin 14 | `C475` |
| D2 bit 4 | D3102 pin 13 | `761F` |
| D2 bit 2 | D3102 pin 12 | `3C70` |
| D2 bit 1 | D3102 pin 11 | `C81U` |
| D4 below 5 | D3110 pin 4, D3105 pin 2 | `6H48` |
| D4 is 5 or more | D3112 pin 2, D3105 pins 4 and 15 | `HP08` |
| D4 + 5, bit 8 | D3105 pin 13 | `1FU6` |
| D4 + 5, bit 4 | D3105 pin 12 | `24PH` |
| D4 + 5, bit 2 | D3105 pin 11 | `P578` |
| D4 + 5, bit 1 | D3105 pin 10 | `C81U` |

In position A the two gates for D5 open: D3114 pin 10 then reads `F004` and pin 4 `4C43`; in the other positions both read `0000`.

> [!IMPORTANT]
> The table above is only for position C. In A and B only the adder changes: it adds nothing, so its outputs read the same as D4. In D to G the clock gate closes earlier, so nearly all values of the shift registers, D3110B and the adder change too. D3110 pin 4, for example, then reads `C5U8` (D and E) or `FHP3` (F and G) instead of `6H48`.

**CLOCK** has no useful signature. At the clock edge it's at rest, except at the end of a word: the device select goes off 10 µs after the last bit, while the **CLOCK** pulse of about 15 µs is still high. So the value behind the gate (D3113 pin 10) depends on the speed of the optocouplers. **DA0** can also change with slow optocouplers: with a delay of more than about 10 µs it reads `P8PA`.

### The switch decoder
D3110A decides after how many clocks the shift registers stop: 24 (A, B, C), 20 (D, E) or 16 (F, G). Philips gives its signatures for every position of DIGIT SELECT. Stay in part 1 (`t10.1.SA`) and turn the switch:

| D3110A | A | B | C | D | E | F | G |
| - | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Pin 12, from the switch (D, E) | `0000` | `0000` | `0000` | `C340` | `C340` | `0000` | `0000` |
| Pin 13, 20 clocks counted | `60AA` | `60AA` | `60AA` | `60AA` | `60AA` | `0000` | `0000` |
| Pin 1, 16 clocks counted | `C403` | `C403` | `C403` | `C403` | `C403` | `C403` | `C403` |
| Pin 2, from the switch (F, G) | `0000` | `0000` | `0000` | `0000` | `0000` | `C340` | `C340` |
| Pin 3, clock gate open | `C340` | `C340` | `C340` | `H3PA` | `H3PA` | `0743` | `0743` |

In F and G the counter stops at 16, so pin 13 never goes high.

| Symptom | Look at |
| - | - |
| Pin 12 is wrong in D and E | The switch S3101, R3113 |
| Pin 12 is wrong only in E | V3102 |
| Pin 2 is wrong in F and G | The switch S3101, R3114 |
| Pin 2 is wrong only in G | V3104 |
| Pins 12 and 2 are right, pin 1 or 13 is wrong | D3103, D3113B |
| Only pin 3 is wrong | D3110 |

## Part 2: the counters
Set DIGIT SELECT to position **A** and press a key until the display shows `t10.2.SA`. This part of the card runs on its own oscillator, so the analyser gets its signals from N31. Only the ground stays the same.

| Analyser input | Signal | Where | Edge / level |
| - | - | - | - |
| START | **LOAD** | D3111 pin 3 | Falling |
| STOP | **LOAD** | D3111 pin 3 | Rising |
| CLOCK | Oscillator | TP3103 | Falling |
| QUAL | none | | |
| DATA | The point under test | N31 | |
| GROUND | -5 V (logic 0) | TP1003 | |

The oscillator runs at about 850 kHz and **LOAD** is a pulse of about 1 µs, so sample at 20 MHz or more. If your analyser can't use one signal for START and STOP with different edges, use the falling edge for both.

**First check.** DATA on +5 V must give `6009 (2561 clocks)`. The counter D3104 counts to 2560. The extra clock comes from R3117 and C3118: they delay the reset of D3104, so it misses one clock (the **Cal** trimmer takes care of that small difference in the output voltage). These two parts are a modification by Philips. They aren't in the KiCad schematic, and a card without the modification doesn't have them. If you get 2560 clocks, the table below doesn't apply.

### Expected signatures
Test 10 part 2 · DIGIT SELECT in position A · 2561 clocks per period · logic 1 = **6009**

| Signal | Where | Signature |
| - | - | :-: |
| Oscillator counter, 1 | D3104 pin 9 | `PUUF` |
| Oscillator counter, 2 | D3104 pin 7 | `5AAC` |
| Oscillator counter, 4 | D3104 pin 6 | `1222` |
| Oscillator counter, 8 | D3104 pin 5 | `89C9` |
| Oscillator counter, 16 | D3104 pin 3 | `7AU3` |
| Oscillator counter, 32 | D3104 pin 2 | `FAHF` |
| Oscillator counter, 64 | D3104 pin 4 | `PC02` |
| Oscillator counter, 128 | D3104 pin 13 | `7457` |
| Oscillator counter, 256 | D3104 pin 12 | `58PU` |
| Oscillator counter, 512 | D3104 pin 14 | `6H44` |
| Oscillator counter, 1024 | D3104 pin 15 | `9960` |
| Oscillator counter, 2048 | D3104 pin 1 | `4596` |
| **LOAD**, after R3117 | D3104 pin 11 | `780C` |
| D3106 bit 1 | D3106 pin 7 | `U56H` |
| D3106 at 0 | D3106 pin 12 | `9564` |
| D3107 bit 8 | D3107 pin 1 | `2870` |
| D3107 bit 4 | D3107 pin 15 | `30C1` |
| D3107 bit 2 | D3107 pin 9 | `C224` |
| D3107 bit 1 | D3107 pin 7 | `6UFC` |
| D3106 to D3107 at 0 | D3107 pin 12 | `FA9P` |
| D3108 bit 8 | D3108 pin 1 | `CP3H` |
| D3108 bit 4 | D3108 pin 15 | `4046` |
| D3108 bit 2 | D3108 pin 9 | `95H3` |
| D3108 bit 1 | D3108 pin 7 | `46AU` |
| D3106 to D3108 at 0 | D3108 pin 12 | `CH23` |
| D3109 bit 8 | D3109 pin 1 | `6U0U` |
| D3109 bit 4 | D3109 pin 15 | `4H3P` |
| D3109 bit 2 | D3109 pin 9 | `A67A` |
| D3109 bit 1 | D3109 pin 7 | `F0C2` |
| **TC** | D3109 pin 12, TP3105 | `21HP` |
| **TC**, inverted | D3115 pin 12 | `41H7` |

The inputs of the counters are constant, because the reading doesn't change: 1734 in BCD. A 1 reads `6009`, a 0 `0000`.

## The Philips data
The logic-1 signature `C340` fits a round of 260 clocks: 10 words of 26 writes (select, 24 bits, select off). For every output of the shift registers only one set of values gives the printed signature. Together they show the rule: the first byte is 0x55, and every next byte is 0x23 more. That also explains the lines that weren't used to find it: **DA0**, the serial link between the registers, the clock counter, the adder and the switch decoder.

The clock counter gave one more detail. Its signatures only fit when the last **CLOCK** pulse is still high at the last write, so the Philips test ROM switched the device select off very soon after the last bit. The testrom does the same.

For part 2 the printed values at the counter inputs give the number 1734. Two printed values can't be reproduced. For D3104 pin 2 Philips gives `FHAF`, but the calculated value is `FAHF`, so that's probably a printing error. The other one is `2HUH` for the gated **CLOCK**, which depends on the optocouplers.

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · **Test 10** · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
