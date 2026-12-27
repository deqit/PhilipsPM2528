# dIAG28 Testrom
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · **dIAG28 Testrom** · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** **Overview** · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

The dIAG28 Testrom is test firmware for the PM2528, developed for this project. It takes the place of the two original EPROMs, 2514.5 in socket D1810 and 2515.6 in D1813, and turns the meter into its own test set: it checks the digital side of the instrument, from the CPU through the display unit to the expanders that drive the relays, so a fault can be traced to a card, a chip or a single line. It builds on the analysis of the original firmware (see [Philips firmware](../../PhilipsFirmware/README.md)), but it is a new program, not a modified copy. For the analog side there is a companion, the [cAL28 Testrom](../cAL28/README.md); the [Custom firmware](../README.md#which-one-to-use) page compares the two with the original firmware.

![PM2528 front panel showing dIAG28](assets/Testrom_Splashscreen.jpg "The PM2528 with the dIAG28 Testrom: the start-up screen")

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## Why a testrom
The Philips service documentation describes a diagnostic procedure with a separate test ROM: you put it in the meter, select a test, and measure the lines with a signature analyser. That ROM can't be found any more. The dIAG28 Testrom fills that gap. It follows the Philips test numbers, so a test checks the same part of the instrument as the Philips test with that number, but the patterns and the expected signatures belong to the dIAG28 Testrom, all computed in advance. Tests 9 and 10 are the exception: they send the original Philips data, so the signatures printed in the Philips manual apply.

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
| [11](Test11.md) | The IEC bus interface N32, and its address switches | Display (number of the first wrong check, and the address), then analyser | Test 11 |
| [12](Test12.md) | The address lines of the CPU (free run) | Analyser | Free run |
| [99](Test99.md) | Nothing special: a demo of the 7-segment display and the button LEDs | By eye | - |

## Two ROM images, 4 KB
The testrom now fills two ROM images of 2 KB each, 4 KB in total. That's all the program memory the PM2528 has, and the same layout as the original firmware:

| Image | Socket | Takes the place of | Contents |
| - | - | - | - |
| `diag28_lo.bin` | D1810 | 2514.5 | The start-up, the menu, the shared routines, tests 0-4, 12 and 99 |
| `diag28_hi.bin` | D1813 | 2515.6 | Tests 5-11 and a part of test 99 |

**Why two.** The testrom started as a single image, in D1810 only. With the tests of the CPU, the display, the relays and the interrupts, those 2 KB were full, and there was no room for the option cards. The meter has a second EPROM socket anyway, so using it needs no change to the hardware.

**What it adds.**
- **All Philips tests are covered.** The second image made room for tests 7 to 11: the galvanic separation N30, the BCD output N34, the analog output N31 and the IEC bus interface N32. Every Philips test from 0 to 11 now has a counterpart.
- **More than signatures.** The option-card tests don't only send patterns for the analyser. Most of them also check the card themselves and show the result on the display, so you can often find a fault without an analyser.
- **Both images are needed.** They belong together: always fit both, from the same build. If tests 0-4 work but tests 5-11 crash, look at the EPROM in D1813, its socket and its select line.

The price is that the two images belong together: always program both from the same build, and always replace both EPROMs. One [One ROM](../../../Deepdive/Tools/README.md#one-rom) can also serve both images (see [What you need](Manual.md#what-you-need)). How the program jumps between the two is on the [Internals](Internals.md#two-rom-banks) page.

## Signature analysis
Signature analysis writes fixed bit streams to the outputs and lets an analyser compress what it sees on a line into four characters. A correct signature means the line works from the CPU to the probe; a wrong one means the fault lies somewhere in between. With a few signatures along a signal path you can find the point where it goes wrong. All you need is a signature analyser, or a logic analyser with a signature decoder: for DSView this repository has one that works with the PM2528 directly. See [Signature analysis](SignatureAnalysis.md).

## The pages
| Page | Contents |
| - | - |
| [Manual](Manual.md) | What you need, preparing the meter, the trigger button, the test menu, connecting the analyser |
| [Test 0](Test00.md) … [Test 99](Test99.md) | One page per test: what it does, what you see or measure, the expected signatures |
| [Signature analysis](SignatureAnalysis.md) | Signature analysis in the PM2528 and the testrom: the scheme, the DSView decoder, the patterns, the data format, reading a signature |
| [Internals](Internals.md) | How the firmware works: program flow, the test state machine, the SA engine, the two ROM banks, memory map and building |

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** **Overview** · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
