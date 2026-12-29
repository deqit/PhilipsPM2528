# cAL28 Testrom
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [dIAG28 Testrom](../dIAG28/README.md) · **cAL28 Testrom**<br>
**cAL28 Testrom:** **Overview** · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->

The cAL28 Testrom is calibration firmware for the PM2528, developed for this project as the companion of the [dIAG28 Testrom](../dIAG28/README.md). It takes the place of the two original EPROMs, 2514.5 in socket D1810 and 2515.6 in D1813, and helps to check and adjust the analog side of the instrument: the expansion boards N20 to N25 and the motherboard N1. It is a new program, not a modified copy of the original firmware.

The tests don't fit in one pair of EPROMs, so there are three versions: **cAL28-1** for N20 to N23, **cAL28-2** for N24, N25 and N1, and **cAL28-3** for the relays. They look and work the same; only the menu differs. Each test page says which one to use.

The cAL28 Testrom relies on the digital part: the CPU, the display, the keys and the relay drivers must work. If you're not sure of that, run the dIAG28 Testrom first. The [Custom firmware](../README.md#which-one-to-use) page compares the cAL28 Testrom with the dIAG28 Testrom and the original firmware.

## The idea
- **One test per card.** The menu shows the card: `cAL.n20` for N20, and so on. While a test runs, the display shows the card number, the step and the result, with a decimal point between them: `20.1.` and three digits.
- **No wires, no button.** With N20 in place, **XC20** belongs to the ADC again. The digital part is known to be good, so the front keys can do the work.
- **The meter measures itself.** The ADC input multiplexer can connect measuring zero and the +2 V reference to the ADC. That is enough to check the ADC without anything on the input sockets.
- **Fixed states.** The original firmware changes ranges and restarts measurements by itself. Here the relays and the multiplexer stay as the test sets them.

The testrom can't calibrate the meter by itself: the PM2528 stores no calibration values, everything is set with trimmers and jumpers.

## The tests
| Menu | Card | Status | Use |
| - | - | - | - |
| `cAL.n20` | [ADC Control](../../Hardware/N20/README.md) | [Control, timing and counting, and a scope loop](TestN20.md) | cAL28-1 |
| `cAL.n21` | [ADC Analog](../../Hardware/N21/README.md) | [Noise, fixed error, references and auto-zero](TestN21.md) | cAL28-1 |
| `cAL.n22` | [DC Amplifier](../../Hardware/N22/README.md) | [Chopper, zero and gain](TestN22.md) | cAL28-1 |
| `cAL.n23` | [Current Source](../../Hardware/N23/README.md) | [Currents and MΩ ranges](TestN23.md) | cAL28-1 |
| `cAL.n24` | [AC Amplifier](../../Hardware/N24/README.md) | [Offset, gain, frequency response and crest factor](TestN24.md) | cAL28-2 |
| `cAL.n25` | [RMS Converter](../../Hardware/N25/README.md) | [Offsets, scale, balance, divider and response time](TestN25.md) | cAL28-2 |
| `cAL.n01` | [Motherboard](../../Hardware/N1/README.md) | [DC input divider and current ranges](TestN01.md) | cAL28-2 |
| `cAL.rEL` | All relays | [Switches the relays one by one, and measures most of them](TestRelays.md) | cAL28-3 |

The AC trimmers on N1 are part of test N24. The options N26 and N27 have no test of their own, because the reference unit doesn't have these cards; the relay test does switch their relays.

## The pages
| Page | Contents |
| - | - |
| [Manual](Manual.md) | What you need, preparing the meter, the menu and the keys |
| [Test N20](TestN20.md) | The ADC Control: what the test does, what you see, where to look when a bar is missing, and a loop for the scope |
| [Test N21](TestN21.md) | The ADC Analog: noise, fixed error, setting the two references, single conversions, and the recovery of auto-zero |
| [Test N22](TestN22.md) | The DC Amplifier: hold still for the scope, zero and gain |
| [Test N23](TestN23.md) | The Current Source: the four currents, and the voltage on the MΩ ranges |
| [Test N24](TestN24.md) | The AC Amplifier: hold still for the scope, the gain and the frequency response on four ranges, and the crest factor detector |
| [Test N25](TestN25.md) | The RMS Converter: hold still for the DMM, scale, balance, a small signal, the output divider and the response time |
| [Test N1](TestN01.md) | The motherboard: the DC input divider and the current ranges |
| [Relay test](TestRelays.md) | All relays one by one: listen, measure at the contact, or let the meter measure |
| [Internals](Internals.md) | How the firmware works: program flow, keys, conversions, memory map and building |

---
<!-- menu: made by a script, do not edit -->
**cAL28 Testrom:** **Overview** · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->
