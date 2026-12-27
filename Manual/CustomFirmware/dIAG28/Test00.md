# dIAG28 Testrom · Test 0
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · **Test 0** · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

Test 0 checks the CPU itself, like the Philips test 0 (microprocessor). Phase 1 tests the internal RAM and the timer; if both pass, phase 2 writes signature patterns to CPU port P1. The general description is on the [Signature analysis](SignatureAnalysis.md) page, the analyser settings are in the [Manual](Manual.md#connecting-the-analyser).

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What it does
**Phase 1: self-test**, once, when the test starts. The display shows `t00.0`.

| Check | How | On a fault |
| - | - | - |
| RAM | The cells 0x18-0x1F (register bank 1) and 0x28-0x3F: every cell `55` and `AA`, then every cell its own address (finds shorted or swapped address lines) | `E1.cc.bb` |
| Timer | Starts the timer (prescaler 32) and counts loop rounds until it overflows: 8192 cycles, so the overflow comes in round 8 (a round is about 1 ms). Accepted: round 6 to 11 | `E2.  nn` or `E2.  --` |

A fault stops the test, as in the Philips flowchart: the error stays on the display until you press the button. The RAM the test can't touch while it runs (registers, stack and the test state, 0x00-0x17 and 0x20-0x27) is used by every test, so a fault there shows up as a testrom that doesn't run at all.

The error codes carry the details of the fault:

| Display | Meaning |
| - | - |
| `E1.cc.bb` | RAM: cell `cc` (hex) holds the wrong value; `bb` (hex) are the wrong bits, the value read XOR the value written. One bit points to a stuck bit; several bits in the address check point to the address decoding inside the CPU. Example: `E1.2A.04` = cell 0x2A, bit 2 |
| `E2.  nn` | Timer: the overflow came in round `nn` (decimal), outside 6 to 11 |
| `E2.  --` | Timer: no overflow at all within 16 rounds |

The timer and the counting loop both run from the CPU clock, so the round doesn't depend on the crystal: any deviation points to the CPU itself.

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

A step every 5 passes of the main loop (about 50 ms), so one round of 16 steps takes 0.84 s. The display shows `t00.1` while phase 2 runs. It is written once, before the first round marker, and not touched during the rounds: every display write is an expander write with its own **PROG** pulse, and **PROG** is the analyser clock here. Select the test in the menu (see the [Manual](Manual.md#the-test-menu)).

**End of the test.** Press the button, in phase 2 or after an error. Test 0 is then finished and the menu goes on with **test 1** (`t01`), with the usual countdown, instead of returning to `t00` as the other tests do.

## Setup
Phase 1 needs no analyser: it shows its result on the display. For phase 2 all connections are on the motherboard N1, around the CPU D1809. The general settings are in the [Manual](Manual.md#connecting-the-analyser); test 0 differs in one way: there is no QUAL, because the dummy write selects no expander, so no /CS goes low.

| Analyser input | Signal | Where | Edge / level |
| - | - | - | - |
| START | **SRUP** | TP1004 (CPU pin 29) | Rising |
| STOP | **SRUP** | TP1004 (or leave it open with the PM2528 SA decoder) | Rising |
| CLOCK | **PROG** | TP1005 (CPU pin 25) | Falling |
| QUAL | none | | |
| DATA | The P1 line under test | CPU D1809 pins 27-34, see [Expected signatures](#expected-signatures) | |
| GROUND | -5 V (logic 0) | TP1003 | |

![N1 analyser connection points](assets/Testrom_N1_AnalyserPoints.png "N1 PCB: the connection points of the signature analyser")

**With DSView.** Load `PM2528-SA_DSView.dsc` (see [DSView decoders](../../../Deepdive/Tools/DSView.md#pm2528-sa)) and remove the QUAL channel from the PM2528 SA decoder: with channel 2 left open, it would gate the clock at random. 5 MHz is enough.

**First check.** Put DATA on an input pin, P1.0 (pin 27), P1.4 (pin 31) or P1.7 (pin 34): it's 1 all the time, so the decoder must show `UP73 (16 clocks)` and "Logic 1". Another clock count or signature means the setup is wrong, not the board.

## What to expect
**What you see.** `t00.0` only flashes by: phase 1 takes about 25 ms. If it stays on, the CPU hangs in the self-test. `t00.1`: phase 1 passed and phase 2 runs; nothing else changes on N2 or the motherboard. `E1…` or `E2…`: the self-test failed; suspect the CPU (D1809).

**What you measure.** In phase 2, the signature of each P1 pin, as in the table below.

## Expected signatures
Measured at the CPU pins. 16 clocks per round, logic 1 = **UP73**.

| Line | Pin | Signal | Signature |
| - | :-: | - | :-: |
| P1.0 | 27 | **AZ** (input) | `UP73` |
| P1.1 | 28 | **SAZ** | `334U` |
| P1.2 | 29 | **SRUP** | `0000` |
| P1.3 | 30 | **HSM** | `00UP` |
| P1.4 | 31 | **POL** (input) | `UP73` |
| P1.5 | 32 | **WDOG** | `0000` |
| P1.6 | 33 | **ENI** | `0UP8` |
| P1.7 | 34 | **/INT0** (input) | `UP73` |

**/INT0** reads `UP73` only while nothing pulls it low: an external start, the IEC bus or BCD START DVM would (see [Interrupts](../../PhilipsFirmware/Interrupts.md)). With N20 removed, **AZ** and **POL** are held high by the CPU's internal pull-ups.

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · **Test 0** · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
