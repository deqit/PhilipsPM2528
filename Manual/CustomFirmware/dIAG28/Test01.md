# dIAG28 Testrom · Test 1
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · **Test 1** · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

Test 1 is the visual display test, as the Philips test 1 ("Visual display/keyboard, no S.A."): every lamp, digit and decimal point on N2 lights in turn, one step every 0.5 s, and then the sequence starts again. You check by eye that each part lights, and only that part. It's the first test in the menu: after switching on it starts by itself when the countdown is over (see the [Manual](Manual.md#the-test-menu)).

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## Setup
No analyser: you check by eye. Take out N20 (see the warning above) and connect the trigger button to **XC20**, as described in [The trigger button](Manual.md#the-trigger-button); you need it only to leave the test.

## Sequence
The order is the one in the Philips SA manual (11.4, `PM2528_SignatureAnalysis.pdf` p13), with one addition: the °C unit lamp H212, which the Philips list skips. Without it, H212 and output 3 of D211 would never be tested.

| Steps | Lamps | Driven by |
| - | - | - |
| Digits 0 … 9 (10 steps) | H201-H206, all six | Shift registers D204-D209 |
| Decimal points 1-4 | H202-H205 | D202 P70-P73, 0 = on |
| +, − | H207, H208 | D202 P60, P61 (through D203), 1 = on |
| v, ^ (Vpeak marks) | H218, H217 | D202 P62, P63 (through D203), 1 = on |
| Units V, mV, mA, µA, °C, MΩ, kΩ, Ω | H216, H215, H214, H213, H212, H211, H210, H209 | Code 9, 8, 6, 4, 3, 2, 1, 0 on D202 P4, decoded by D211 |
| REMOTE | H219 | D201 P62 (through D203), 1 = on |
| INT, EXT, MAN, AUTO | H392, H393, H394, H395 | D201 P70-P73, 0 = on |
| OFFSET, HIGH RES. | H391, H390 | D201 P61, P63, 0 = on |
| Functions V PEAK, Vhf, °C, A≈, A⎓, Ω4W, Ω2W, V≈, V~, V⎓ | H310 … H301 | Code 9 … 0 on D202 P5, decoded by D210 |

43 steps in all; one round takes 21.5 s.

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · **Test 1** · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
