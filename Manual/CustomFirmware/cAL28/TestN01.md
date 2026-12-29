# cAL28 Testrom · Test N1
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [dIAG28 Testrom](../dIAG28/README.md) · [**cAL28 Testrom**](README.md)<br>
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · **Test N1** · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->

Test N1 checks the [DC input divider](../../Hardware/N1/MainSheet.md#vω-input-and-divider) and the [current shunts](../../Hardware/N1/MainSheet.md#current-shunts) on the motherboard. Run the tests of [N20](TestN20.md), [N21](TestN21.md) and [N22](TestN22.md) first: this test measures with the ADC, and through N22.

## Setup
Use **cAL28-2**. All cards in, S1801A at 50 Hz. Let the meter warm up with the cover on before you adjust anything. Steps 1 to 3 use the V/Ω and 0 sockets, all others the A and 0 sockets:

| Step | Range | On the input | Sockets |
| - | - | - | - |
| 1 | V DC 20 V | 10 V DC | V/Ω and 0 |
| 2 | V DC 200 V | 10 V DC | V/Ω and 0 |
| 3 | V DC 2000 V | 30 V DC | V/Ω and 0 |
| 4 | 20 mA | 10 mA DC | A and 0 |
| 5 | 200 mA | 100 mA DC | A and 0 |
| 6 | 2000 mA | 1 A DC | A and 0 |
| 7 | 2000 µA | 1 mA DC | A and 0 |
| 8 | 200 µA | 100 µA DC | A and 0 |
| 9 | 20 µA | 10 µA DC | A and 0 |
| A (10) | 2 µA | 1 µA DC | A and 0 |

The value has to be stable and within 10 % of the one in the table. The polarity doesn't matter. Put a reference DMM across the source for steps 1 to 3, and in series with it for the currents.

- **The source must float** in steps 1 to 6: N22 drives the 0 socket there, so no other connection between the source and the meter or earth.
- **Small currents** can come from a voltage and a resistor: 10 V and 100 kΩ, 1 MΩ or 10 MΩ for steps 8, 9 and A. The A socket itself adds about 100 Ω in steps 7 to A.
- **Large currents:** use a lab supply with a load resistor in series, such as 10 Ω (at least 10 W) for 1 A, and set its current limit just above the test current.

> [!WARNING]
> Step 3 uses the 2000 V range, but it only needs 30 V. Don't connect a high voltage: the relays switch between the ranges as you go through the steps.

> [!CAUTION]
> Switch the current source off before you go to another step, and set the new current before you switch it on again. A current that's too high for the range fires the protection triac, and can blow the fuse F1601.

## What it does
The relays are set as the original firmware does it for these ranges. The LED in the V DC key is on in steps 1 to 3, and the one in the A DC key in steps 4 to A. They return to the start state when you go back to the menu.

| Step | What is measured | Trimmer |
| - | - | - |
| 1 | Divider ÷10 | R1202 |
| 2 | Divider ÷100 | R1203 |
| 3 | Divider ÷1000, and the zero of N22 | R1204 |
| 4 to 6 | The voltage across 10 Ω, 1 Ω and 0.1 Ω of the shunt R1604, amplified ×10 by N22 | - |
| 7 to A | The output of N22, with 1 kΩ, 10 kΩ, 100 kΩ and 1 MΩ of R1608 to R1614 as its feedback | - |

The output of N22 is 1 V in every step, except 0.1 V in step 2 and 30 mV in step 3. All steps but step 3 only use conversions in High Speed Mode (HSM), so the lamp in the HR key is on. Each conversion is compared with measuring zero, and a result is the average of 8: a new one every 4 seconds.

**Step 3** works differently, because 30 mV is so little:
- It converts without HSM. One count is then 10 µV, or 0.03 %, and the result is the average of 8.
- It also measures the zero of N22, and subtracts it. For that, K1604 connects N22 to the shunt R1604, while K1601 to K1603 stay open: no current flows there, whatever is connected to the A socket.
- The relays click twice per result, and a new result comes about every 7 seconds.

## Keys
| Key | Steps | What it does |
| - | - | - |
| INT | All | Stops the conversions: the display holds its value, and auto-zero goes on. Again: starts them, with a new average |

UP, DOWN and AUTO work as in every test: see [The menu](Manual.md#the-menu).

## What to expect
The display shows `01.A.` and three digits; A is the step; the display shows step 10 as `A`. The first result is on its way when low bars appear: `_`, `__`, `___`.

| Display | Meaning |
| - | - |
| `000` to `999` with + or - | How far the reading is from the value in the table under Setup, in 0.01 %: `015` with + is 0.15 % too high |
| `---` with ▲ or ▼ | More than 10 % too high (▲) or too low (▼). Also ▼ when nothing is connected |
| `---` | No usable conversion: far too much on the input, or a fault |

- Compare the result with the reference DMM: with 10.02 V on the input, `020` with + is right.
- **Steps 1 and 2:** adjust **R1202** and **R1203**. In step 2, one clock pulse of the ADC is 0.05 %, so the last digit says little.
- **Step 3:** adjust **R1204**. It covers about 1 %. Expect the value to vary by a few hundredths of a percent. This step needs an ADC that is stable without HSM: check that first with [test N21](TestN21.md), steps 1 and 5.
- **Steps 4 to A** have no trimmers. Steps 4 to 6 depend on the ×10 gain of N22 ([test N22](TestN22.md), step 3).

After a change on the input, wait for the second result.

> [!NOTE]
> Not in this test: the AC trimmers, which are in [test N24](TestN24.md). The front-panel trimmer **R1207** (I offset) is under [test N22](TestN22.md#i-offset).

## When something is wrong
| Symptom | Look at |
| - | - |
| All steps are off by the same amount | The ADC ([test N21](TestN21.md)) |
| Step 1, 2 or 3: `---` with ▼ | Relay K1202 (step 1), K1203 (step 2) or K1204 (step 3), or the divider R1201 |
| Step 3: `---` with ▲ at 30 V, steps 1 and 2 are good | The 2000 V tap doesn't reach N22, so its input floats: the contact of K1204, the wiper of R1204, or a solder joint |
| Step 3: `---` without an arrow, steps 1 and 2 are good | The measurement of the zero fails: K1604, or the zero of N22 or the ADC without HSM is more than 5 mV off |
| Steps 4 to A: `---` with ▼ | The fuse F1601 |
| Steps 4 to 6: `---` with ▼, steps 7 to A are good | K1604; or K1303, which makes the gain of N22 about 8.5 |
| One of steps 4 to 6: `---` with ▼ | K1603 (step 4), K1602 (step 5) or K1601 (step 6), or the shunt R1604 |
| Steps 7 to A: `---`, steps 4 to 6 are good | K1605 or K1609 |
| One of steps 7 to A: `---` | K1606 (step 7), K1607 (step 8), K1608 (step 9) or K1610 (step A) |
| Steps 7 to A: wrong from one step on | The resistors are in series, so look at the first one that's added: R1608 (step 7), R1609 and R1610 (step 8), R1611 and R1612 (step 9), R1613 and R1614 (step A) |

> [!NOTE]
> This table is worked out from the schematics.

---
<!-- menu: made by a script, do not edit -->
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · **Test N1** · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->
