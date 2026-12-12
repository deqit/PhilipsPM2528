# DEQIT Testrom · Test 0
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; DEQIT Testrom › [Overview](README.md) · [Manual](Manual.md) · **Test 0** · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)

Test 0 checks the CPU itself, like the Philips test 0 (microprocessor). Phase 1 tests the internal RAM and the timer; if both pass, phase 2 writes signature patterns to CPU port P1. The general description and the analyser settings are on the [Signature analysis](SignatureAnalysis.md) page.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What it does
**Phase 1: self-test**, once, when the test starts:

| Check | How | On a fault |
| - | - | - |
| RAM | The cells 0x18-0x1F (register bank 1) and 0x28-0x3F: every cell `55` and `AA`, then every cell its own address (finds shorted or swapped address lines) | `Err  1` |
| Timer | Starts the timer (prescaler 32) and counts loop rounds until it overflows: 8192 cycles, so the overflow comes in round 8 (a round is about 1 ms). Accepted: round 6 to 11 | `Err  2` |

A fault stops the test, as in the Philips flowchart: the error stays on the display until you press the button. The RAM the test can't touch while it runs (registers, stack and the test state, 0x00-0x17 and 0x20-0x27) is used by every test, so a fault there shows up as a testrom that doesn't run at all.

The timer shares its register with the trigger counter: a button press during the timer test (a few ms) is lost.

**Phase 2: P1 signatures.** The CPU ports have no write strobe, so after every P1 write the test makes one dummy expander write with no expander selected: its **PROG** pulse is the analyser clock. One write per step, 16 clocks per round, no QUAL.

| P1 line | Signal | Written |
| - | - | - |
| P1.1 | **SAZ** | Pattern |
| P1.3 | **HSM** | Pattern |
| P1.6 | **ENI** | Pattern |
| P1.2 | **SRUP** | 0 (the round marker, pulsed at step 0) |
| P1.5 | **WDOG** | 0 (the main loop pulses it between steps) |
| P1.0, P1.4, P1.7 | **AZ**, **POL**, **/INT0** (inputs) | 1 (inputs must stay high) |

A step every 5 passes of the main loop (about 50 ms), so one round of 16 steps takes 0.84 s. The display shows `t 00` while the test runs. Select it in the menu (see the [Manual](Manual.md#the-test-menu)).

| | |
| - | - |
| Table | `SaTest00` in `SignatureAnalysis/SAData.a48`: 1 target |
| Code | `TST_Test00Init`, `TST_Test00Step`, `T00RamTest`, `T00TimerTest` in `Tests/Test_00.a48`; the P1 target kind in `SaWriteTarget` (`SignatureAnalysis/SAHelpers.a48`) |

## What to expect
**What you see.** `t 00` on the display: phase 1 passed and phase 2 runs. Nothing else changes on N2 or the motherboard. `Err  1` or `Err  2`: the self-test failed; suspect the CPU (D1809).

**What you measure.** Set up the analyser as on the [Signature analysis](SignatureAnalysis.md#analyser-settings) page: START and STOP on **SRUP**, CLOCK on **PROG**, **no QUAL** (the dummy write selects no expander, so no /CS goes low). Probe the P1 pins of the CPU D1809. First check logic 1 on an input pin (P1.0, P1.4 or P1.7): if that's wrong, the analyser setup is wrong, not the board.

## Expected signatures
Measured at the CPU pins. 16 clocks per round, logic 1 = **UP73**.

| Line | Pin | Signal | Signature | Verified on device |
| - | :-: | - | :-: | :-: |
| P1.0 | 27 | **AZ** (input) | `UP73` |  |
| P1.1 | 28 | **SAZ** | `334U` |  |
| P1.2 | 29 | **SRUP** | `0000` |  |
| P1.3 | 30 | **HSM** | `00UP` |  |
| P1.4 | 31 | **POL** (input) | `UP73` |  |
| P1.5 | 32 | **WDOG** | `0000` |  |
| P1.6 | 33 | **ENI** | `0UP8` |  |
| P1.7 | 34 | **/INT0** (input) | `UP73` |  |

**/INT0** reads `UP73` only while nothing pulls it low: an external start, the IEC bus or BCD START DVM would (see [Interrupts](../Firmware/Interrupts.md)). With N20 removed, **AZ** and **POL** are held high by the CPU's internal pull-ups.

---
DEQIT Testrom › [Overview](README.md) · [Manual](Manual.md) · **Test 0** · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)
