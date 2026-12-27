# dIAG28 Testrom · Test 99
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · **Test 99** · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

Test 99 is a demo of the 7-segment display and the LEDs in the buttons: a show of about 28 seconds that repeats until you press the trigger button. It isn't a Philips test and it's mostly for fun. But it does use every segment of all six digits and all four decimal points, and the LEDs of all 16 buttons that have one, so a segment or LED that doesn't light stands out right away. [Test 1](Test01.md) is the real display test.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## The show
| Scene | What you see | Time |
| - | - | - |
| 1. Text | `PHILIPS 2528 dIAG28` runs from right to left, as on the splash screen. "PM" is missing, because 7 segments can't make an M | 4 s |
| 2. Snake | Four lit segments run around the outside of the display, two rounds clockwise and two back | 4 s |
| 3. Wave | The horizontal bars go up and down as a wave through the digits | 4 s |
| 4. Slot machine | All digits spin, then stop one by one from left to right, until `dIAG28` is left | 5 s |
| 5. Lights | The LEDs in the buttons: a light runs to and fro along the ten function buttons, INT, EXT, MAN and AUTO fill up and empty, and OFFSET and HIGH RES. take turns. In every digit one segment runs in a figure eight, and one decimal point runs back and forth over its four positions | 5 s |
| 6. Big bang | Two lights shoot in from the sides and collide: INT, EXT, MAN, AUTO, OFFSET and HIGH RES. flash, and a shock wave rolls outward over the digits. Three times; behind the last wave `dIAG28` appears, from the middle outward | 3 s |
| 7. Finale | `dIAG28` blinks three times | 3 s |

UP and DOWN stay dark: they have no LED. Only one function LED is lit at a time, because all ten share one decoder (D210).

There's more in this test than you see at first.

The display blinks about once per second, on purpose: fast flashing of a whole display is unpleasant, and can be dangerous for people with photosensitive epilepsy.

## How it works
There are no stored animations: every frame is worked out from a step number. How that's done is on the [Internals](Internals.md#tests-as-tasks) page.

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · **Test 99** · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
