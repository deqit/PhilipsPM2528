# dIAG28 Testrom · Test 3
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; dIAG28 Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · **Test 3** · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)

Test 3 checks the keys of the N2 keyboard, like the Philips test 3 (key test). Philips sends signatures to the keys and reads them back; our test 3 scans the keyboard matrix and shows the key you hold down, so you need no analyser. The column lines themselves are covered by [test 2](Test02.md) (D201 P40-P43, P60).

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## Setup
No analyser: the display shows the result. Take out N20 (see the warning above) and connect the trigger button to **XC20**, as described in [The trigger button](Manual.md#the-trigger-button); you need it only to leave the test.

## What it does
On every pass of the main loop (10 ms) the test scans the matrix: it pulls one column low at a time and reads the four rows. A closed key pulls its row low.

| Column (D201) | Diode | Row P50 | Row P51 | Row P52 | Row P53 |
| - | - | - | - | - | - |
| P40 | V201 | S201 V DC | S202 V AC | S203 V DC/AC | S204 Ω2W |
| P41 | V202 | S205 Ω4W | S206 A DC | S207 A DC/AC | S208 °C |
| P42 | V203 | S209 Vhf | S210 Vpeak | | |
| P43 | V204 | S214 MAN | S213 EXT | S212 INT | S211 HR |
| P60 | V205 | S218 OFFSET | S217 UP | S216 DOWN | S215 AUTO |

The rows have the pull-ups R202-R205. After the scan all columns are low again, as in the menu.

## What to expect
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

The **/INTX** line (the keys to the CPU interrupt, R201) isn't used by this test.

---
dIAG28 Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · **Test 3** · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
