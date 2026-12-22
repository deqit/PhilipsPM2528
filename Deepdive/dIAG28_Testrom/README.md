# dIAG28 Testrom
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; dIAG28 Testrom › **Overview** · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)

The dIAG28 Testrom is our own test firmware for the PM2528. It takes the place of the two original EPROMs, 2514.5 in socket D1810 and 2515.6 in D1813, and turns the meter into its own test set: it checks the digital side of the instrument, from the CPU through the display unit to the expanders that drive the relays, so a fault can be traced to a card, a chip or a single line. It builds on what we learned from the original firmware (see [Firmware](../Firmware/README.md)), but it is a new program, not a modified copy.

![PM2528 front panel showing dIAG28](assets/Testrom_Splashscreen.jpg "The PM2528 with the dIAG28 Testrom: the start-up screen")

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## Why a testrom
The Philips service documentation describes a diagnostic procedure with a separate test ROM: you put it in the meter, select a test, and measure the lines with a signature analyser. That ROM can't be found any more. The dIAG28 Testrom fills that gap. It follows the Philips test numbers, so a test checks the same part of the instrument as the Philips test with that number, but the patterns and the expected signatures are our own, all computed in advance. Tests 9 and 10 are the exception: they send the original Philips data, so the signatures printed in the Philips manual apply.

## The idea
- **A known starting point.** After switching on, the testrom puts the meter in a safe state (all relays as for VDC on the highest range, all lamps off) and shows `dIAG28`. Every test starts from that same state.
- **One button.** The testrom is operated with a single trigger button on **XC20**, as in the Philips procedure. A short menu shows the test number and counts down; press to go to the next test, wait to start it, press again to stop it. The front-panel keys stay free, so they can be tested too.
- **Tests that run until you stop them.** A test repeats endlessly, so you can take your time with the probe or watch the display.
- **Two ways to check.** Some tests you check by eye: the display test lights every lamp and segment in turn, the key test shows which key you hold down. The others use signature analysis: an analyser on a pin shows a four-character signature, and the test page lists the signature each pin should give.

## The tests
| Test | What it checks | How you check | Philips |
| - | - | - | - |
| [0](Test00.md) | The CPU: internal RAM and timer, then port P1 | Display (pass or error), then analyser | Test 0 |
| [1](Test01.md) | Every lamp, digit and decimal point on the display unit N2 | By eye | Test 1 |
| [2](Test02.md) | The outputs of the N2 expanders D201 and D202 | Analyser | Test 2 |
| [3](Test03.md) | The keys of the N2 keyboard | Display shows the key you hold; analyser optional | Test 3 |
| [4](Test04.md) | The motherboard expanders D1701-D1703 and the lines to the relays and option cards | Analyser | Test 4 |
| [5](Test05.md) | The mains sync, the watchdog and the ADC TEST switch | Display (bars) | Test 5 |
| [6](Test06.md) | The interrupt controller: watchdog, key and external-start interrupts | Display (bars) | Test 6 |
| [7](Test07.md) | The galvanic separation N30: latches, optocouplers and their speed, device select | Display (bars, with a wire link), then analyser | Test 7 |
| [8](Test08.md) | The START DVM input of the BCD output N34 | Display (bars, with a piece of wire) | Test 8 |
| [9](Test09.md) | The outputs of the BCD output N34 | Display (pin number, with a piece of wire), then analyser | Test 9 |
| [10](Test10.md) | The analog output N31 | Voltmeter, then analyser | Test 10 |
| [99](Test99.md) | The address lines of the CPU (free run) | Analyser | Free run |

## Signature analysis
Signature analysis writes fixed bit streams to the outputs and lets an analyser compress what it sees on a line into four characters. A correct signature means the line works from the CPU to the probe; a wrong one means the fault lies somewhere in between. With a few signatures along a signal path you can find the point where it goes wrong. All you need is a signature analyser, or a logic analyser with a signature decoder: for DSView we made one that works with the PM2528 directly. See [Signature analysis](SignatureAnalysis.md).

## The pages
| Page | Contents |
| - | - |
| [Manual](Manual.md) | What you need, preparing the meter, the trigger button, the test menu, connecting the analyser |
| [Test 0](Test00.md) … [Test 99](Test99.md) | One page per test: what it does, what you see or measure, the expected signatures |
| [Signature analysis](SignatureAnalysis.md) | Signature analysis in the PM2528 and the testrom: the scheme, the DSView decoder, the patterns, the data format, reading a signature |
| [Internals](Internals.md) | How the firmware works: program flow, the test state machine, the SA engine, the two ROM banks, memory map and building |

---
dIAG28 Testrom › **Overview** · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
