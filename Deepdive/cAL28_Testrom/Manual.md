# cAL28 Testrom · Manual
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; cAL28 Testrom › [Overview](README.md) · **Manual** · [Test N20](TestN20.md) · [Internals](Internals.md)

How to use the cAL28 Testrom: preparing the meter and working the menu. How the firmware works inside is on the [Internals](Internals.md) page.

## What you need
- Two 2716 EPROMs (2 KB each), programmed with the files from `Firmware/cAL28_Testrom/bin` (see [Building](Internals.md#building)):

  | File | Socket | Replaces |
  | - | - | - |
  | `cal28_lo.bin` | D1810 | 2514.5 |
  | `cal28_hi.bin` | D1813 | 2515.6 |

  Or a single [One ROM](../Tools/README.md#one-rom) that serves both files, wired as for the [dIAG28 Testrom](../dIAG28_Testrom/Manual.md#what-you-need). `Firmware/OneromSet.json` holds a set for cAL28, after the Philips firmware and dIAG28.
- Test N20 needs nothing else.

## Preparing the meter
1. Switch the meter off and pull the mains plug.
2. Take both Philips EPROMs out of their sockets on the motherboard, 2514.5 from **D1810** and 2515.6 from **D1813**, and put `cal28_lo.bin` in D1810 and `cal28_hi.bin` in D1813. With a One ROM, only D1810 is filled.
3. Leave all cards in, N20 too. If you used dIAG28 before: remove its trigger button and put N20 back.
4. Set the mains frequency switch S1801A to **50 Hz**. The testrom doesn't support the 60 Hz position: all times are for the 2 MHz clock.
5. Take everything off the input sockets.
6. Switch on.

## The menu
After switching on, the display shows `cAL28` for 2 s, and then the menu with the first card: `cAL.n20`. The menu waits for you, there's no countdown.

| Key | In the menu | During a test |
| - | - | - |
| UP | Next card: N20 → N21 → N22 → N23 → N24 → N25 → N1 → N20 | For the test, usually the next step |
| DOWN | Previous card | For the test, usually the previous step |
| AUTO | Starts the test | Hold for 1 s: back to the menu, same card |
| EXT | - | HSM on or off, in tests that use the ADC. The lamp in the key is lit while HSM is on |

The other keys do nothing.

Every time the menu appears, the relays and lamps return to their start state (VDC, highest range, all lamps off), and HSM is off.

**HSM** is the high-speed mode of the ADC: a ramp-up of 40.000 clocks (20 ms) instead of 200.000 (100 ms). The original firmware uses it for fast readings and for autoranging.

## Reading the display
| Display | Meaning |
| - | - |
| `cAL28` | Start-up |
| `cAL.n20` | Menu, card N20 selected |
| `20.` and four digits | The test of N20 is running (`01.` for N1); the meaning of the four digits is on the page of the test |

Many results are bars, as in dIAG28: a digit uses only its three horizontal segments, and each bar is one check. All three lit (≡) means good. A test that measures a polarity also uses the + and - signs on the display.

## Troubleshooting
| Symptom | Check |
| - | - |
| Nothing on the display | `cal28_lo.bin` in D1810 (notch, pins), the clock and **/RESET** |
| The menu doesn't react to the keys | The keys OFFSET, UP, DOWN and AUTO share one column of the keyboard: check them with [test 3](../dIAG28_Testrom/Test03.md) of dIAG28 |
| A test shows only the card number | That test is still empty |

---
cAL28 Testrom › [Overview](README.md) · **Manual** · [Test N20](TestN20.md) · [Internals](Internals.md)
