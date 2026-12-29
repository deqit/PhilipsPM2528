# cAL28 Testrom · Test N21
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [dIAG28 Testrom](../dIAG28/README.md) · [**cAL28 Testrom**](README.md)<br>
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · **Test N21** · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->

Test N21 checks and adjusts the [ADC Analog](../../Hardware/N21/README.md): the integrator, the comparator and the two references. Run [test N20](TestN20.md) first: this test relies on its timing and counting.

## Setup
Use **cAL28-1**. All cards in, S1801A at 50 Hz, nothing on the input sockets. Let the meter warm up with the cover on before you adjust anything.

Steps 1, 2, 4 and 5 need no instruments. Step 3 needs a reference DMM (6½ digits) on **TP2102** (**-2VRef**), against **TP2103** (measuring zero).

> [!WARNING]
> The references set the gain of the whole meter. Write down the positions of **CAL-** (R2121) and **CAL+** (R2118) before you turn them.

## What it does
The input of the ADC is the +2 V reference (multiplexer Y5, **VREF_2V**) in all steps. To the ADC that's a negative input, so it ramps down with **-2VRef**. Between two conversions there are 200 ms of auto-zero, except in step 5. Every conversion starts on a mains edge, so hum has the same effect each time.

| Step | What it shows | Trimmers | New result every |
| - | - | - | - |
| 1: noise | The difference between the highest and the lowest of 16 conversions | - | 6.7 s (High Speed Mode, HSM: 4 s) |
| 2: fixed error | The clock pulses that every conversion counts too many or too few | R2115, R2104 (see [below](#step-2-fixed-error)) | 11 s |
| 3: references | How much **+2VRef** differs from **-2VRef** | **CAL-**, **CAL+** | 2.8 s |
| 4: single conversions | How far each conversion is from its nominal count | - | 0.4 s (HSM: 0.25 s) |
| 5: recovery | The error that builds up when conversions follow each other quickly | - | 13.4 s (HSM: 11.8 s) |

## Keys
| Key | Steps | What it does |
| - | - | - |
| INT | All | Stops the conversions: the display holds its value, and auto-zero goes on. Again: starts them, with a new average (step 5: a new round) |
| HR | 1, 4 and 5 | HSM on or off; the step starts again |

Steps 2 and 3 switch HSM themselves, so the lamp in the HR key goes on and off.

UP, DOWN and AUTO work as in every test: see [The menu](Manual.md#the-menu).

## What to expect
The display shows `21.A.` and a value of three digits; A is the step. The sign lamp shows + or -. The unit is **one clock pulse**: 0.5 µs, or 10 µV on the 2 V range. That's a tenth of the last digit in normal use. Steps 4 and 5 use a unit that is ten times larger.

| Display | Meaning |
| - | - |
| `_`, `__`, `___` | The first result is on its way: one bar per quarter. In step 5: per quarter of the pause |
| `000` to `999` | The result |
| `---` | No usable conversion: it didn't end, the polarity is wrong, or the count is more than 5 % off (in step 2 also with HSM) |
| `---` with ▲ or ▼ | The value is too large to show: above +999 (▲) or below -999 (▼). In step 1 only ▲ |

### Step 1: noise
A low value is good, and it should stay about the same. With HSM on, one clock pulse is 50 µV instead of 10 µV.

The step can't tell noise from drift: a reading that slowly moves one way gives a high value too. Step 3 shows the difference, because its results follow each other faster.

There is no Philips value for this. The step shows how far the values of the next steps can be trusted.

### Step 2: fixed error
Some errors are the same in every conversion, whatever the input: the comparator offset, and the clock pulses that N20 doesn't count at the start of the ramp-down (see [Comparator](../../Hardware/N21/Schematics.md#comparator)). The step finds them by measuring the same voltage with and without HSM. The normal ramp-up is exactly five times as long, so the count is five times as high, but a fixed error stays the same size:

> Fixed error = (5 × count with HSM - normal count) / 4

The value of the reference drops out. A + means too many counts, a - too few. Ideally the result is `000`.

> [!NOTE]
> This method isn't a Philips procedure. The step only measures a negative input, and there the comparator offset (R2115) and the count correction (R2104) come out as one number. Don't adjust them with this step alone: that also takes a measurement with a positive input.

### Step 3: references
The step compares the two references, and leaves out the fixed error of step 2: that is the same with and without HSM, so it drops out of the difference. A + means that **+2VRef** is too high, a - that it's too low.

1. Turn **CAL-** (R2121) until the DMM on TP2102 reads -2.00000 V.
2. Turn **CAL+** (R2118) until the display shows `000`. The sign lamp tells the direction.
3. Check TP2102 again, and repeat if needed: the current through the zener depends a little on **+2VRef**.

The full travel of **CAL+** is about 430 clock pulses (4.3 mV). If it runs out, look at jumper D (see [Voltage reference](../../Hardware/N21/Schematics.md#voltage-reference)).

### Step 4: single conversions
This step doesn't average or compare anything: every conversion shows how far its count is from 200 000, or from 40 000 with HSM. The unit is ten clock pulses: 100 µV, or 500 µV with HSM. So the range is ten times larger than in the other steps, up to 5 % off (25 % with HSM).

Use it when the other steps show `---` or a high value:
- **The values move steadily one way:** drift. Press INT, wait about ten seconds and press INT again. If the first value after that is back where it started, the 200 ms of auto-zero are too short: look at V2102 and C2104.
- **The values jump up and down:** noise, or an integrator that reaches its limits.
- **Compare with HSM:** a difference between the references gives five times as high a value without HSM as with HSM. If the value without HSM is much further off than that, counts are lost in long conversions: look at the integrator.

### Step 5: recovery
After every conversion, auto-zero has to remove the error that is left on C2104. If it's too slow, or if C2104 can't hold its voltage, a bit of error stays behind each time, and a row of conversions drifts away. After a long pause it's gone. This step measures how much that is:

| Phase | What happens | Time |
| - | - | - |
| 1 | Auto-zero, without conversions | 10 s |
| 2 | One conversion: the rested value | 0.2 s |
| 3 | Nine conversions with only 0.1 s of auto-zero in between, about as short as with the INT trigger of the original firmware. The last one is the tired value | 2.7 s |

The display shows the tired value minus the rested one, in the unit of step 4: 100 µV, or 500 µV with HSM. A good ADC gives `000`, or close to it. A high value means that the reading drifts in continuous measurement, and is right again after a pause.

- **INT** stops the round, and pressing it again starts a new one, with the pause of 10 s first. HR also starts a new round. The other keys don't, except UP and DOWN, which go to another step. If a key breaks off a conversion, the step only repeats the part that it spoiled.
- **Compare with HSM.** One count is then worth five times as much, so the same error in mV gives a value five times as low. If it drops much further than that, the error arises during the ramps, and those are five times shorter with HSM: think of a leak at C2104 or V2102.
- **An error that's already in the first conversion** isn't in the result. Step 4 shows that one.
- **`---`** also appears when a conversion is more than 5 % off (100 mV).

There is no Philips value for this step.

To see on a scope what auto-zero does, use [step 4 of test N20](TestN20.md#step-4-scope-loop): it repeats one conversion with a fixed period, and the page shows the traces to expect.

## When something is wrong
| Symptom | Look at |
| - | - |
| `---` in all steps | Run [test N20](TestN20.md), step 2: it shows whether the conversion ends, the count and the polarity |
| `---` in steps 2 and 3 only | HSM: run test N20 with HSM on |
| Step 1: a high value (step 4 shows more) | Noise on a reference (TP2101, TP2102) or the supplies, the integrator, or a leaking auto-zero switch V2102 or C2104 |
| Step 5: a high value | The auto-zero circuit: the switch V2102 and its drive, C2104, R2111 |
| Step 3: `---` with ▲ or ▼ | A reference is far off: measure TP2101 and TP2102, and check the jumpers |

> [!NOTE]
> This table is worked out from the schematics.

---
<!-- menu: made by a script, do not edit -->
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · **Test N21** · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->
