# dIAG28 Testrom · Test 6
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · **Test 6** · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

Test 6 checks the interrupt controller, like the Philips test 6. Philips shows `int 1`, `int 2` and `int 3` one after the other; test 6 of the dIAG28 Testrom watches all three interrupt sources at the same time and shows each result as a digit of bars, as [test 5](Test05.md) does. It uses no signature analysis, so you need no analyser.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## Setup
No analyser: the display shows the result. Take out N20 (see the warning above) and connect the trigger button to **XC20**, as described in [The trigger button](Manual.md#the-trigger-button); you need it only to leave the test. For the external start you need access to the rear EXT START BNC (X6).

## What it does
Three sources share the single interrupt input **/INT** of the CPU (see [Interrupt controller](../../Hardware/N1/Digital.md#interrupt-controller)):

| Source | Path | Latch |
| - | - | - |
| Watchdog | **/WDTO** (D1807 pin 7) on the set input of D1811A | D1811A |
| Keys | **/INTX** from N2, through D1814B, clocks D1811A | D1811A |
| External start | The EXT START BNC, through V1903 and the optocoupler B1801, clocks D1816B; D1816B also pulls **/INT0** (P1.7) low | D1816B |

D1817A combines the two latches into **/INT**. **ENI** (P1.6) clears both latches. In the menu and the other tests the testrom keeps **ENI** high, so the latches stay cleared; test 6 sets it low (armed) and pulses it after every interrupt. The testrom never enables interrupts: it reads **/INT** with the `JNI` instruction.

On every pass of the main loop (a window of about 100 ms) the test looks at **/INT** and **/INT0**:
- **Watchdog:** the test starves the watchdog the same way as test 5: about 1 s with **WDOG** pulses, then none until it times out (7.4 s), then pulses again. At the time-out it checks the interrupt, pulses **ENI** and checks that **/INT** is high again. One round takes about 9 s.
- **External start:** **/INT0** low means an external start. The test checks that **/INT** is low too, then pulses **ENI** and checks that both are high again.
- **Keys:** **/INT** low with **/INT0** high, outside a watchdog time-out, counts as a key. The test checks the interrupt and pulses **ENI**.

When you leave the test, the menu sets **ENI** high again.

## What to expect
The display shows `t06.ABC`. Each result digit uses only its three horizontal bars, one per check; all three lit (≡) means good. A digit stays blank until its interrupt has come, and the bars keep the last result.

| Digit | You do | Top bar | Middle bar | Bottom bar |
| - | - | - | - | - |
| A: watchdog | Nothing: it fills in after about 9 s | **/INT** low at the time-out | **/INT0** high | **ENI** clears **/INT** |
| B: key | Press any key | **/INT** low | **/INT0** high | **ENI** clears **/INT** |
| C: EXT START | Short the BNC centre to its shell | **/INT0** low | **/INT** low | **ENI** clears **/INT** and **/INT0** |

A good meter shows `t06.≡≡≡` once all three interrupts have come.

The EXT START input reacts to an edge: C1903 (10 nF) passes the change when you short the BNC and when you remove the short, so holding the short does no harm. Contact bounce may give more starts, but the latch holds the first until the test clears it. The outguard supply of this circuit (A1901) is on N1, so it works with N30 removed.

| Symptom | Look at |
| - | - |
| A stays blank | The watchdog never times out: see [test 5](Test05.md), digit A |
| A, B or C without top bar | The source doesn't reach its latch, or the latch doesn't work: D1811A (A, B), D1816B (C) |
| A or B without middle bar | **/INT0** is low as well: D1816B is set by the wrong source, or **/INT0** is stuck low |
| C without middle bar | D1816B is set, but **/INT** stays high: D1817A, R1813 |
| No bottom bar | **ENI** (P1.6) doesn't clear the latch: D1811A or D1816B, the **ENI** line |
| B fills in without a key press | **/INT** goes low by itself: a stuck key or **/INTX** line, D1811A |
| B stays blank with a key pressed | **/INTX** (R201 on N2), D1814B, D1811A; check the keys with [test 3](Test03.md) |
| C stays blank | The EXT START circuit: X6, R1901, C1903, V1903, B1801, D1808 |

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · **Test 6** · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
