# cAL28 Testrom · Test N23
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [dIAG28 Testrom](../dIAG28/README.md) · [**cAL28 Testrom**](README.md)<br>
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · **Test N23** · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->

Test N23 checks and adjusts the [Current Source](../../Hardware/N23/README.md): the four currents for the resistance ranges, and the voltage on the MΩ ranges. Run the tests of [N20](TestN20.md), [N21](TestN21.md) and [N22](TestN22.md) first: this test measures with all three, and the current follows **+2VRef** of N21.

## Setup
Use **cAL28-1**. All cards in, S1801A at 50 Hz. Let the meter warm up with the cover on before you adjust anything. Connect one resistor to the V/Ω and 0 sockets, and nothing else:

| Step | Current | Range | Resistor | Trimmer |
| - | - | - | - | - |
| 1 | 10 mA | 200 Ω | 100 Ω | R2321 |
| 2 | 1 mA | 2000 Ω | 1 kΩ | R2317 |
| 3 | 100 µA | 20 kΩ | 10 kΩ | R2313 |
| 4 | 10 µA | 200 kΩ | 100 kΩ | R2309 |
| 5 | - | 2000 kΩ | 1 MΩ | None: only a measurement |

The resistor doesn't have to be exact, but it has to be stable, within 10 % of the value in the table, and measured with a reference DMM.

> [!WARNING]
> Never connect a voltage during this test.

## What it does
The relays are set as the original firmware does it for the 2-wire resistance ranges, with N22 at gain ×1. The LED in the Ω2W key is on. They return to the start state when you go back to the menu. The ADC measures the voltage on the 0 socket, which is the voltage across the resistor: 1 V in steps 1 to 4.

The test only uses conversions in High Speed Mode (HSM), so the lamp in the HR key is on. A result is the average of 8 conversions, each one compared with measuring zero. There's a new one about every 4 seconds.

## Keys
| Key | Steps | What it does |
| - | - | - |
| INT | All | Stops the conversions: the display holds its value, and auto-zero goes on. Again: starts them, with a new average |

UP, DOWN and AUTO work as in every test: see [The menu](Manual.md#the-menu).

## What to expect
The display shows `23.A.` and three digits; A is the step. In step 5 the mV lamp is on, because the value is a voltage. The first result is on its way when low bars appear: `_`, `__`, `___`.

### Steps 1 to 4: the currents
| Display | Meaning |
| - | - |
| `000` to `999` with + or - | How far the measured value is from the resistor value in the table, in 0.01 %: `015` with + is 0.15 % too high |
| `---` with ▲ or ▼ | More than 10 % too high (▲) or too low (▼) |
| `---` | No usable conversion, for example without a resistor |

Adjust the trimmer until the display shows the deviation of your own resistor. With a resistor of 100.12 Ω that is `012` with +, not `000`.

> [!NOTE]
> - This is a 2-wire measurement, so the test leads count. In step 1, 0.01 Ω is one digit. Put the resistor straight across the sockets, or measure it with the reference DMM including the leads.
> - The value also contains the errors of the ADC and of **+2VRef**. If all four steps are off by the same amount, look there first and leave the trimmers alone.
> - The offset of N22 counts as well: 100 µV is one digit.

### Step 5: the MΩ ranges
The value is the voltage across the resistor in **mV**, without its polarity. `---` with ▲ is 1 V or more; `---` without an arrow is no usable conversion, for example without a resistor.

By calculation, 1 MΩ gives about 474 mV. This step is meant to check that calculation; see the note on the [N23 Operation](../../Hardware/N23/Operation.md) page.

## When something is wrong
| Symptom | Look at |
| - | - |
| All steps: `---` | Is the resistor connected? Then test N22, relay K1302 on the motherboard, and **+2VRef** |
| One step: `---`, the others are good | The relay of that current: K2301 (step 1), K2302 (step 2), K2303 (step 3) or K2304 (step 4) |
| Steps 1 to 4: `---`, step 5 is good | Relay K2305 |
| All four currents are off by the same amount | **+2VRef** and the ADC ([test N21](TestN21.md)) |
| One current is off | The trimmer of that step |

> [!NOTE]
> This table is worked out from the schematics.

---
<!-- menu: made by a script, do not edit -->
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · **Test N23** · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->
