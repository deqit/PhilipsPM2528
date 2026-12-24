# cAL28 Testrom · Test N1
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; cAL28 Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · **Test N1** · [Internals](Internals.md)

Test N1 checks the [DC input divider](../N1/MainSheet.md#vω-input-and-divider) and the [current shunts](../N1/MainSheet.md#current-shunts) on the motherboard. Run the tests of [N20](TestN20.md), [N21](TestN21.md) and [N22](TestN22.md) first: this test measures with the ADC, and through N22.

> [!NOTE]
> Work in progress: test N1 is new and hasn't been verified on a meter yet.

## Setup
Use **cAL28-2**. All cards in, S1801A at 50 Hz. Let the meter warm up with the cover on before you adjust anything. Steps 1 and 2 use the V/Ω and 0 sockets, all others the A and 0 sockets:

| Step | Range | On the input | Sockets |
| - | - | - | - |
| 1 | VDC 20 V | 10 V DC | V/Ω and 0 |
| 2 | VDC 200 V | 10 V DC | V/Ω and 0 |
| 3 | 20 mA | 10 mA DC | A and 0 |
| 4 | 200 mA | 100 mA DC | A and 0 |
| 5 | 2000 mA | 1 A DC | A and 0 |
| 6 | 2000 µA | 1 mA DC | A and 0 |
| 7 | 200 µA | 100 µA DC | A and 0 |
| 8 | 20 µA | 10 µA DC | A and 0 |
| 9 | 2 µA | 1 µA DC | A and 0 |

The value has to be stable and within 10 % of the one in the table. The polarity doesn't matter. Put a reference DMM across the source for steps 1 and 2, and in series with it for the currents.

- **The source must float** in steps 1 to 5: N22 drives the 0 socket there, so no other connection between the source and the meter or earth.
- **Small currents** can come from a voltage and a resistor: 10 V and 100 kΩ, 1 MΩ or 10 MΩ for steps 7, 8 and 9. The A socket itself adds about 100 Ω in steps 6 to 9.
- **Large currents:** use a lab supply with a load resistor in series, such as 10 Ω (at least 10 W) for 1 A, and set its current limit just above the test current.

> [!CAUTION]
> Switch the current source off before you go to another step, and set the new current before you switch it on again. A current that's too high for the range fires the protection triac, and can blow the fuse F1601.

## What it does
The relays are set as the original firmware does it for these ranges. The LED in the V DC key is on in steps 1 and 2, and the one in the A DC key in steps 3 to 9. They return to the start state when you go back to the menu.

| Step | What is measured | Trimmer |
| - | - | - |
| 1 | Divider ÷10 | R1202 |
| 2 | Divider ÷100 | R1203 |
| 3 to 5 | The voltage across 10 Ω, 1 Ω and 0.1 Ω of the shunt R1604, amplified ×10 by N22 | - |
| 6 to 9 | The output of N22, with 1 kΩ, 10 kΩ, 100 kΩ and 1 MΩ of R1608 to R1614 as its feedback | - |

The output of N22 is 1 V in every step, except 0.1 V in step 2. The test only uses conversions with HSM, so the lamp in the EXT key is on. Each conversion is compared with measuring zero, and a result is the average of 8: a new one every 4 seconds.

| Key | What it does |
| - | - |
| UP, DOWN | Next or previous step |
| AUTO, 1 s | Back to the menu |

## What to expect
The display shows `01.A.` and three digits; A is the step. The first result is on its way when low bars appear: `_`, `__`, `___`.

| Display | Meaning |
| - | - |
| `000` to `999` with + or - | How far the reading is from the value in the table under Setup, in 0.01 %: `015` with + is 0.15 % too high |
| `---` with + or - | More than 10 % too high or too low. With - too when nothing is connected |
| `---` | No usable conversion: far too much on the input, or a fault |

- Compare the result with the reference DMM: with 10.02 V on the input, `020` with + is right.
- **Steps 1 and 2:** adjust **R1202** and **R1203**. In step 2, one clock pulse of the ADC is 0.05 %, so the last digit says little.
- **Steps 3 to 9** have no trimmers. Steps 3 to 5 depend on the ×10 gain of N22 ([test N22](TestN22.md), step 3).

After a change on the input, wait for the second result.

> [!NOTE]
> Not in this test: **R1204** (VDC 2000 V) and **R1419** (VAC 200 V), because they need a high voltage. The other AC trimmers are in [test N24](TestN24.md), and the front-panel trimmer **R1207** (I offset) is under [test N22](TestN22.md#i-offset).

## When something is wrong
| Symptom | Look at |
| - | - |
| All steps are off by the same amount | The ADC ([test N21](TestN21.md)) |
| Step 1 or 2: `---` with - | Relay K1202 (step 1) or K1203 (step 2), or the divider R1201 |
| Steps 3 to 9: `---` with - | The fuse F1601 |
| Steps 3 to 5: `---` with -, steps 6 to 9 are good | K1604; or K1303, which makes the gain of N22 about 8.5 |
| One of steps 3 to 5: `---` with - | K1603 (step 3), K1602 (step 4) or K1601 (step 5), or the shunt R1604 |
| Steps 6 to 9: `---`, steps 3 to 5 are good | K1605 or K1609 |
| One of steps 6 to 9: `---` | K1606 (step 6), K1607 (step 7), K1608 (step 8) or K1610 (step 9) |
| Steps 6 to 9: wrong from one step on | The resistors are in series, so look at the first one that's added: R1608 (step 6), R1609 and R1610 (step 7), R1611 and R1612 (step 8), R1613 and R1614 (step 9) |

> [!NOTE]
> This table is worked out from the schematics.

---
cAL28 Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · **Test N1** · [Internals](Internals.md)
