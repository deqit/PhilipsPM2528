# cAL28 Testrom · Manual
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [dIAG28 Testrom](../dIAG28/README.md) · [**cAL28 Testrom**](README.md)<br>
**cAL28 Testrom:** [Overview](README.md) · **Manual** · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->

How to use the cAL28 Testrom: preparing the meter and working the menu. How the firmware works inside is on the [Internals](Internals.md) page.

## What you need
- Two 2716 EPROMs (2 KB each) for cAL28-1, cAL28-2 or cAL28-3, programmed with the files from `Firmware/Custom/cAL28` (see [Building](Internals.md#building)). Always use two files with the same number:

  | Socket | Replaces | cAL28-1: N20 to N23 | cAL28-2: N24, N25 and N1 | cAL28-3: the relays |
  | - | - | - | - | - |
  | D1810 | 2514.5 | `cal28-1_lo.bin` | `cal28-2_lo.bin` | `cal28-3_lo.bin` |
  | D1813 | 2515.6 | `cal28-1_hi.bin` | `cal28-2_hi.bin` | `cal28-3_hi.bin` |

  Or a single [One ROM](../../Tools/Equipment/OneRom.md) that serves both files, wired as for the [dIAG28 Testrom](../dIAG28/Manual.md#what-you-need). `Firmware/PM2528OneromConfig.json` holds all five firmwares. The image select jumpers of the One ROM choose one of them:

  | Firmware | SEL_A | SEL_B | SEL_C |
  | - | :-: | :-: | :-: |
  | Philips |  |  |  |
  | dIAG28 Testrom | ● |  |  |
  | cAL28-1 |  | ● |  |
  | cAL28-2 | ● | ● |  |
  | cAL28-3 |  |  | ● |

  SEL_C has no ground pin opposite it, as SEL_A and SEL_B have: on most boards the pin above it is BOOTSEL, so a jumper in the same direction is wrong there. `onerom inspect header` draws the pins of the board that is connected. Without jumpers, `Firmware/FlashFirmware.ps1` can set the firmware to start: choice 5 is cAL28-3.
- Test N20 needs nothing else, except a scope for step 4. To set the references in test N21 you need a reference DMM (6½ digits), and for test N22 a scope and a stable voltage of about 0.15 V. Test N23 needs resistors of 100 Ω, 1 kΩ, 10 kΩ, 100 kΩ and 1 MΩ, and tests N24 and N25 a function generator, a scope and a true rms DMM. Test N25 also needs a stable DC voltage of 1 V, and test N1 needs 10 V and 30 V DC, and currents from 1 µA to 1 A. The relay test only needs a DMM.

## Preparing the meter
1. Switch the meter off and pull the mains plug.
2. Take both Philips EPROMs out of their sockets on the motherboard, 2514.5 from **D1810** and 2515.6 from **D1813**, and put the `lo` file in D1810 and the `hi` file in D1813. With a One ROM, only D1810 is filled.
3. Leave all cards in, N20 too. If you used the dIAG28 Testrom before: remove its trigger button and put N20 back.
4. Set the mains frequency switch S1801A to **50 Hz**. The testrom doesn't support the 60 Hz position: all times are for the 2 MHz clock.
5. Take everything off the input sockets.
6. Switch on.

## The menu
After switching on, `PHILIPS 2528` runs in from the right, followed by the name: `cAL281` (cAL28-1), `cAL282` (cAL28-2) or `cAL283` (cAL28-3). The name stays for 2 s. After about 6 s in all, the display shows the menu with the first card: `cAL.n20` or `cAL.n24`, or `cAL.rEL` for the relay test. The menu waits for you, there's no countdown.

| Key | In the menu | During a test |
| - | - | - |
| UP | Next card. cAL28-1: N20 → N21 → N22 → N23 → N20. cAL28-2: N24 → N25 → N1 → N24. cAL28-3 has one item, the relays (`cAL.rEL`) | Next step |
| DOWN | Previous card | Previous step |
| AUTO | Starts the test | Hold for 1 s: back to the menu, same card |

Every test has extra keys. The link leads to the details on the page of the test:

| Test | INT | HR | OFFSET |
| - | - | - | - |
| [N20](TestN20.md#keys) | All steps | Step 4: HSM on or off | Step 4: the other input |
| [N21](TestN21.md#keys) | All steps | Steps 1, 4 and 5: HSM on or off | - |
| [N22](TestN22.md#keys) | Steps 2 and 3 | - | - |
| [N23](TestN23.md#keys) | All steps | - | - |
| [N24](TestN24.md#keys) | Steps 2 to 5 | - | Steps 2 to 5: show the deviation from the last result; again: back to the normal reading |
| [N25](TestN25.md#keys) | Steps 2 to 5 | - | - |
| [N1](TestN01.md#keys) | All steps | - | - |
| [Relays](TestRelays.md#keys) | Runs through the relays | - | The meter measures the contacts itself; again: back to listening |

- In the relay test, INT starts and stops the run, and MAN switches the relay on and off. The points below are about the other tests.
- INT stops the conversions, and pressing it again starts them. While stopped, the LED in the key is off, the display holds the last result and auto-zero goes on. After the start a new average begins, so a result never mixes values from before and after the stop. UP and DOWN also start the conversions again, in the next or previous step.
- INT does nothing in steps without conversions, or in step 6 of test N25, which has its own timing.
- The LED in the HR key is on while HSM is on, in every test: also where the test switches HSM itself and the key does nothing.
- The LED in the OFFSET key is used in test N24, where it's on while the display shows the deviation, and in the relay test.
- MAN, EXT and the function keys do nothing. The LEDs of the function keys show how the relays are set: see [Reading the display](#reading-the-display).

Every time the menu appears, the relays and lamps return to their start state (V DC, highest range, all lamps off), and HSM is off.

**High Speed Mode (HSM)** is a mode of the ADC with a shorter conversion: a ramp-up of 40 000 clocks (20 ms) instead of 200 000 (100 ms). The original firmware uses it for quick readings and for autoranging.

## Reading the display
| Display | Meaning |
| - | - |
| `cAL281`, `cAL282` or `cAL283` | Start-up, and which of the three versions this is |
| `cAL.n20` | Menu, card N20 selected |
| `cAL.rEL` | Menu, [relay test](TestRelays.md) selected |
| `20.1.` and three digits | The test of N20 is running, step 1 (`01.` for N1); the meaning of the digits is on the page of the test |

The LED in a function key shows which function the relays are set for, and so what to connect: V DC, V AC, V DC+AC, Ω2W or A DC. Tests N20 and N21 only measure inside the meter, so there all function LEDs are off. The unit lamps stay off as well, except mV in step 5 of test N23.

The LED in the INT key is on while a step measures by itself, again and again. It's off in the menu, after a stop with the INT key, and in the "hold still" steps, where the meter does nothing and you adjust with a scope or a DMM. The LED in the HR key means HSM. That's the opposite of what HR stands for in the original firmware: with HSM the conversions are shorter, not more accurate.

Many results are bars, as in the dIAG28 Testrom: a digit uses only its three horizontal segments, and each bar is one check. All three lit (≡) means good. A test that measures a polarity also uses the + and - signs on the display. The tests from N21 on show values: three digits, with the sign lamp for + or -.

When there's no value to show, the digits are `---`. The arrows of Vpeak, ▲ and ▼, then tell why:

| Display | Meaning |
| - | - |
| `---` with ▲ | Too high to show |
| `---` with ▼ | Too low to show |
| `---` without an arrow | No usable conversion, or in some steps an input voltage that the step can't use |

The limits are on the page of each test. So + and - always belong to a value or a polarity, and an arrow always means out of range. [Test 1](../dIAG28/Test01.md) of the dIAG28 Testrom checks the arrows themselves.

## Troubleshooting
| Symptom | Check |
| - | - |
| Nothing on the display | The `lo` file in D1810 (notch, pins), the clock and **/RESET** |
| The meter stops or restarts when you start a test | The `hi` file in D1813: is it from the same version and the same build as the `lo` file? |
| A card isn't in the menu | It's in the other version, see [The tests](README.md#the-tests) |
| The menu doesn't react to the keys | The keys OFFSET, UP, DOWN and AUTO share one column of the keyboard: check them with [test 3](../dIAG28/Test03.md) of the dIAG28 Testrom |

---
<!-- menu: made by a script, do not edit -->
**cAL28 Testrom:** [Overview](README.md) · **Manual** · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->
