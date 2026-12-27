# dIAG28 Testrom · Test 3
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · **Test 3** · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

Test 3 checks the keys of the N2 keyboard, like the Philips test 3 (keys). It scans the keyboard matrix and shows the key you hold down, so a quick check needs no analyser. Like Philips, it also gives signatures: every key column has its own signature (the block signature), and it appears on the row of a held key and on **/INTX**. The general description is on the [Signature analysis](SignatureAnalysis.md) page, the analyser settings are in the [Manual](Manual.md#connecting-the-analyser). The column lines themselves are covered by [test 2](Test02.md) (D201 P40-P43, P60).

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What it does
On every pass of the main loop (about 12 ms) the test scans the matrix: it pulls one column low at a time and reads the four rows. A closed key pulls its row low, and through its second contact also **/INTX**.

| Block | Column (D201) | Diode | Row P50 | Row P51 | Row P52 | Row P53 |
| - | - | - | - | - | - | - |
| A | P40 | V201 | S201 V DC | S202 V AC | S203 V DC/AC | S204 Ω2W |
| B | P41 | V202 | S205 Ω4W | S206 A DC | S207 A DC/AC | S208 °C |
| C | P42 | V203 | S209 Vhf | S210 Vpeak | | |
| D | P43 | V204 | S214 MAN | S213 EXT | S212 INT | S211 HR |
| E | P60 | V205 | S218 OFFSET | S217 UP | S216 DOWN | S215 AUTO |

The rows have the pull-ups R202-R205, **/INTX** has R201. After the scan all columns are low again, as in the menu.

Each scan starts with a pulse on **SRUP** and always covers all five columns, also when a key is found, so every analyser window holds the same 17 accesses to D201. The display shows `t03`, with the key behind it (see [What to expect](#what-to-expect)). Select it in the menu (see the [Manual](Manual.md#the-test-menu)); the trigger button on **XC20** ([The trigger button](Manual.md#the-trigger-button)) leaves the test.

## Setup
For the display check you need nothing else. For signatures, START, STOP, CLOCK and the ground are on the motherboard N1, around the CPU D1809; QUAL and DATA are on the display unit N2. These are the general settings of the [Manual](Manual.md#connecting-the-analyser), with QUAL on D201.

| Analyser input | Signal | Where | Edge / level |
| - | - | - | - |
| START | **SRUP** | N1 TP1004 (CPU pin 29) | Rising |
| STOP | **SRUP** | N1 TP1004 (or leave it open with the PM2528 SA decoder) | Rising |
| CLOCK | **PROG** | N1 TP1005 (CPU pin 25), or pin 7 of D201 on N2 | Falling |
| QUAL | /CS of D201 | N2: D201 pin 6 (from D212 pin 4) | Low |
| DATA | A column, a row or **/INTX** | D201, see [Expected signatures](#expected-signatures); **/INTX** on N2 X1 pin 6 or R201, on N1 X201 pin 6 | |
| GROUND | -5 V (logic 0) | N1 TP1003 | |

![N1 analyser connection points](assets/Testrom_N1_AnalyserPoints.png "N1 PCB: the connection points of the signature analyser")

![N2 /CS lines](assets/Testrom_N2_CSLines.png "N2 PCB: the /CS lines of D201 and D202 (QUAL)")

**With DSView.** Load `PM2528-SA_DSView.dsc`: see [DSView decoders](../../../Deepdive/Tools/DSView.md#pm2528-sa). The configuration fits this test as it is (0 **SRUP**, 1 **PROG**, 2 /CS, 4 DATA, 5 MHz, clock on the falling edge). On the rising edge the last bit isn't stable.

**First check.** Put DATA on pin 24 of D201 (VCC, 0 V = logic 1): the decoder must show `UFP6 (17 clocks)` and "Logic 1". Another clock count or signature means the setup is wrong (most often QUAL on the wrong /CS), not the board.

## What to expect
**What you see.**

| Display | Meaning |
| - | - |
| `t03` | No key pressed |
| `t03.2xx` | Key S2xx is closed, e.g. `t03.214` for MAN. The decimal point (of H204) separates the test number from the key |

Press every key in turn and check the number. With two keys down the display shows the first one in the scan order (P40, P41, P42, P43, P60; then P50 … P53).

| Symptom | Look at |
| - | - |
| One key shows nothing | The key itself |
| All keys of one row show nothing | The row line: D201 P5x, its pull-up R202-R205 |
| All keys of one column show nothing | The column line: D201 P4x or P60, the diode V201-V205 |
| A key shows without being pressed (`t03.2xx` stays) | A shorted key, or a row stuck low |
| A key shows another number | Row or column lines swapped or shorted |

The display doesn't use **/INTX**; check it with the analyser.

**What you measure.** After the first check (see [Setup](#setup)), probe the column pins, then hold each key and probe its row and **/INTX**. With no key held, the rows and **/INTX** read logic 1. A held key puts the signature of its column (the block signature) on its row and on **/INTX**: the block signature shows the column, the row it appears on shows the key. The other three rows stay at logic 1.

| Symptom | Look at |
| - | - |
| A column pin isn't its block signature | D201, or the column line shorted (test 2 checks these lines too) |
| Column right, row stays `UFP6` with the key held | The key, the diode V201-V205 of that column, or the row line to D201 |
| Row right, **/INTX** stays `UFP6` | The second contact of the key, R201, the **/INTX** line to N1 (X1/X201 pin 6) |
| A row or **/INTX** shows a block signature with no key held | A shorted key |

A window in which a key is pressed or released gives a different signature once; that's normal.

## Expected signatures
Measured at the 8243 pins and on **/INTX**. Block E (`UFP0`) differs from logic 1 (`UFP6`) only in the last character.

### N2 D201 columns
Test 3 · 17 clocks per round · logic 1 = **UFP6**

| Block | Line | Pin | Signal | Signature |
| - | - | :-: | - | :-: |
| A | P40 | 2 | Key column 0 | `1UFP` |
| B | P41 | 3 | Key column 1 | `P244` |
| C | P42 | 4 | Key column 2 | `UHU5` |
| D | P43 | 5 | Key column 3 | `UP03` |
| E | P60 | 20 | Key column AUTO/DOWN/UP/OFFSET | `UFP0` |

### Keys
Test 3 · 17 clocks per round · logic 1 = **UFP6**

Hold the key: its block signature appears on its row pin of D201 and on **/INTX**.

| Key | Signal | Row | Pin | Signature (row and /INTX) |
| - | - | - | :-: | :-: |
| S201 | V DC | P50 | 1 | `1UFP` |
| S202 | V AC | P51 | 23 | `1UFP` |
| S203 | V DC/AC | P52 | 22 | `1UFP` |
| S204 | Ω2W | P53 | 21 | `1UFP` |
| S205 | Ω4W | P50 | 1 | `P244` |
| S206 | A DC | P51 | 23 | `P244` |
| S207 | A DC/AC | P52 | 22 | `P244` |
| S208 | °C | P53 | 21 | `P244` |
| S209 | Vhf | P50 | 1 | `UHU5` |
| S210 | Vpeak | P51 | 23 | `UHU5` |
| S211 | HR | P53 | 21 | `UP03` |
| S212 | INT | P52 | 22 | `UP03` |
| S213 | EXT | P51 | 23 | `UP03` |
| S214 | MAN | P50 | 1 | `UP03` |
| S215 | AUTO | P53 | 21 | `UFP0` |
| S216 | DOWN | P52 | 22 | `UFP0` |
| S217 | UP | P51 | 23 | `UFP0` |
| S218 | OFFSET | P50 | 1 | `UFP0` |

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · **Test 3** · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
