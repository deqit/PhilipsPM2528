# cAL28 Testrom
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; cAL28 Testrom › **Overview** · [Manual](Manual.md) · [Test N20](TestN20.md) · [Internals](Internals.md)

The cAL28 Testrom is calibration firmware for the PM2528, developed for this project as the companion of the [dIAG28 Testrom](../dIAG28_Testrom/README.md). It takes the place of the two original EPROMs, 2514.5 in socket D1810 and 2515.6 in D1813, and helps to check and adjust the analog side of the instrument: the expansion boards N20 to N25 and the motherboard N1. It is a new program, not a modified copy of the original firmware.

cAL28 relies on the digital part: the CPU, the display, the keys and the relay drivers must work. If you're not sure of that, run dIAG28 first. The [Deepdive index](../README.md#firmware) compares cAL28 with dIAG28 and the original firmware.

## The idea
- **One test per card.** The menu shows the card: `cAL.n20` for N20, and so on. While a test runs, the card number stays on the display (`20.`) and the other four digits show the result.
- **No wires, no button.** With N20 in place, **XC20** belongs to the ADC again. The digital part is known to be good, so the front keys can do the work.
- **The meter measures itself.** The ADC input multiplexer can connect measuring zero and the +2 V reference to the ADC. That is enough to check the ADC without anything on the input sockets.
- **Fixed states.** The original firmware changes ranges and restarts measurements by itself. Here the relays and the multiplexer stay as the test sets them.

The testrom can't calibrate the meter by itself: the PM2528 stores no calibration values, everything is set with trimmers and jumpers.

## The tests
| Menu | Card | Status |
| - | - | - |
| `cAL.n20` | [ADC Control](../N20/README.md) | [Ready](TestN20.md) |
| `cAL.n21` | [ADC Analog](../N21/README.md) | Empty |
| `cAL.n22` | [DC Amplifier](../N22/README.md) | Empty |
| `cAL.n23` | [Current Source](../N23/README.md) | Empty |
| `cAL.n24` | [AC Amplifier](../N24/README.md) | Empty |
| `cAL.n25` | [RMS Converter](../N25/README.md) | Empty |
| `cAL.n01` | [Motherboard](../N1/README.md) | Empty |

An empty test can be started, but only shows its card number. N1 comes last because its AC trimmers can only be set when N24 and N25 are right. The options N26 and N27 aren't in the list: I don't have these cards.

## The pages
| Page | Contents |
| - | - |
| [Manual](Manual.md) | What you need, preparing the meter, the menu and the keys |
| [Test N20](TestN20.md) | The ADC Control: what the test does, what you see, where to look when a bar is missing |
| [Internals](Internals.md) | How the firmware works: program flow, keys, conversions, memory map and building |

---
cAL28 Testrom › **Overview** · [Manual](Manual.md) · [Test N20](TestN20.md) · [Internals](Internals.md)
