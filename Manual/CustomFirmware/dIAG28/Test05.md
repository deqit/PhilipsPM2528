# dIAG28 Testrom · Test 5
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · **Test 5** · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

Test 5 checks the mains sync, the watchdog and the ADC TEST switch, like the Philips test 5 (synchronous mains/ADC start circuit). Philips shows the three checks one after the other; test 5 of the dIAG28 Testrom runs them at the same time and shows each result as a digit of bars. It uses no signature analysis, so you need no analyser.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## Setup
No analyser: the display shows the result. Take out N20 (see the warning above) and connect the trigger button to **XC20**, as described in [The trigger button](Manual.md#the-trigger-button); you need it only to leave the test. The meter must run on the mains: the sync pulses come from the mains transformer.

## What it does
All three circuits come together in one byte: the status port D1814, which the CPU reads at address 0x20 (see [Mains sync and status port](../../Hardware/N1/Digital.md#mains-sync-and-status-port)).

| Bit | Signal | Source |
| - | - | - |
| D7, D6 | The two mains-sync phases | A1801, D1807B, D1811B, D1817C/D |
| D5 | **/WDTO**, inverted by D1814: 0 = time-out | The watchdog D1807A |
| D4 | TEST ADC | The switch S1801B |

On every pass of the main loop the test runs one window of about 100 ms, then shows the result:
- **Watchdog:** D1807A (R1809/C1804, 562k and 22 µF) times out about 7.4 s after the last **WDOG** pulse: 44 rounds measured gave 7.39-7.53 s, the first rounds after the test starts are longest (7.53 s, 7.43 s), then it settles at 7.39-7.41 s. A **WDOG** pulse (5 µs) restarts it on its rising edge: **/WDTO** drops back within 0.2 µs. At the pin, **/WDTO** (D1807 pin 7, the ~Q output) is logic 0 while the watchdog is pulsed and goes to logic 1 on the time-out; D1814 inverts it, so D5 reads 0 after a time-out. The check runs over many windows, in three phases:
  1. **Pulsed** (about 1 s): the main loop pulses **WDOG** (P1.5) as usual, and **/WDTO** must stay at logic 0.
  2. **Starved:** the main loop stops pulsing, and **/WDTO** must go to logic 1 within about 12 s.
  3. **Recover** (about 0.5 s): the pulses start again, and **/WDTO** must be back at logic 0.

  Then the check starts over. The bars of digit A keep the last result, so after you start the test, A fills in over the first round: the top bar after about 1 s, the middle bar after the time-out (7.4 s more), the bottom bar 0.5 s later.
- **Mains sync:** the comparator A1801 gives a pulse at every zero crossing of the mains (100 Hz at 50 Hz mains). The one-shot D1807B makes it 16 µs wide (D1807 pin 10), and D1811B sends the pulses alternately to D7 and D6. The test waits for a D7 pulse, then for a D6 pulse and for the next D7 pulse, and times both gaps: each must be half a mains period (7.6-10.9 ms, 46-66 Hz). It reads the port every 10-15 µs, like the original firmware, so it doesn't miss a pulse. If the timing is wrong it tries again, at most three times per window.
- **TEST switch:** it reads D4 once per window, so the digit follows the switch at once.

The testrom never enables interrupts, so the firing watchdog only pulls **/INT** low; nothing else happens.

## What to expect
The display shows `t05.ABC`. Each result digit uses only its three horizontal bars. For A and B each bar is one check, and all three lit (≡) means good; C shows the position of the TEST switch.

| Digit | Top bar | Middle bar | Bottom bar |
| - | - | - | - |
| A: watchdog | **/WDTO** stays at logic 0 while pulsed | **/WDTO** goes to logic 1 within about 12 s when the pulses stop | **/WDTO** back at logic 0 after the pulses resume |
| B: mains sync | D7 pulses seen | D7, D6 and D7 each half a period apart (46-66 Hz) | D6 pulses seen |
| C: TEST switch | Not used | Always on: the switch is read | S1801B in TEST |

After the first watchdog round a good meter shows `t05.≡≡-` with S1801B in normal, and `t05.≡≡=` in TEST (middle and bottom bar of C).

| Symptom | Look at |
| - | - |
| A has no top bar | **/WDTO** at logic 1 while the watchdog is pulsed: D1807A, its timing parts, or **WDOG** (P1.5) |
| A has no middle bar (after 12 s) | The watchdog never fires: D1807A and its timing parts |
| A has no bottom bar | **/WDTO** stays at logic 1 after the pulses resume: D1807A |
| B blank | No sync pulses at all: the winding TR1.13/TR1.15, V1801/V1802, A1801, D1807B |
| B shows only the top bar, or only the bottom bar | One phase is missing: D1811B, D1817C or D1817D |
| B has top and bottom but no middle | Pulses at the wrong times: extra pulses (noise on the comparator, R1805/R1806), missing ones, or the phases don't alternate (D1811B) |
| C stays `-` in both switch positions, or always shows the bottom bar | S1801B or its line to D1814 |

To measure the time-out yourself: run the test with a logic analyser on **WDOG** (P1.5, CPU pin 32) and **/WDTO** (D1807 pin 7). The time-out is the time from the last **WDOG** pulse until **/WDTO** goes to logic 1: 7.4 s on the reference unit. One round of the check takes 8.9 s.

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · **Test 5** · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
