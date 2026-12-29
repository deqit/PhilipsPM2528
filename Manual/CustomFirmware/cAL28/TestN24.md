# cAL28 Testrom · Test N24
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [dIAG28 Testrom](../dIAG28/README.md) · [**cAL28 Testrom**](README.md)<br>
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · **Test N24** · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->

Test N24 checks and adjusts the [AC Amplifier](../../Hardware/N24/README.md), together with its feedback networks on the [motherboard](../../Hardware/N1/MainSheet.md): the offset servo, the gain on four ranges and the crest factor detector. Run the tests of [N20](TestN20.md) and [N21](TestN21.md) first: this test measures with the ADC.

## Setup
Use **cAL28-2**. All cards in, S1801A at 50 Hz. Let the meter warm up with the cover on before you adjust anything. What goes on the V/Ω and 0 sockets depends on the step:

| Step | V AC range | On the input | Instruments |
| - | - | - | - |
| 1: hold still | 2 V | A short | Scope, DMM |
| 2: gain | 200 mV | 0.1 V rms, 1 kHz sine | Function generator, reference DMM (true rms) |
| 3: gain | 2 V | 1 V rms, 1 kHz sine | The same |
| 4: gain | 20 V | 5 V rms, 1 kHz sine | The same |
| 5: gain | 200 V | 10 V rms, 1 kHz sine | The same |
| 6: crest factor | 2 V | A 1 kHz sine that you slowly turn up | Function generator, scope |

The voltage doesn't have to be exact, but it has to be stable, within 10 % of the value in the table, and measured with the reference DMM on the sockets.

## What it does
The relays are set as the original firmware does it for V AC. The LED in the V AC key is on. They return to the start state when you go back to the menu.

N24 has no connection of its own to the ADC. Its output goes to the ADC through the [RMS Converter](../../Hardware/N25/README.md) (N25), so steps 2 to 5 measure N24, its feedback network and N25 together.

| Step | What it does | Trimmers |
| - | - | - |
| 1: hold still | Nothing: no conversions and no relays that switch | On N24: R2415 (**Spike**), R2406 (**Voff**), R2422 (**Ioff**) |
| 2: gain | Measures the output of N25, average of 8 conversions | On N1: R1410 |
| 3: gain | The same | On N1: R1413 |
| 4: gain | The same | On N1: R1416 |
| 5: gain | The same | On N1: R1419 |
| 6: crest factor | Reads the crest factor latch on the motherboard (**/CFI**), and clears it again | - |

Steps 2 to 5 only use conversions in High Speed Mode (HSM), so the lamp in the HR key is on. Each conversion is compared with measuring zero. There's a new result about every 4 seconds.

> [!WARNING]
> Step 5 uses the 200 V range, but it only needs 10 V. Don't connect a high voltage: the relays switch between the ranges as you go through the steps.

## Keys
| Key | Steps | What it does |
| - | - | - |
| INT | 2 to 5 | Stops the conversions: the display holds its value, and auto-zero goes on. Again: starts them, with a new average |
| OFFSET | 2 to 5 | Shows the deviation from the last result, for the [frequency response](#frequency-response). The lamp in the key is on. Again: back to the normal reading |

UP, DOWN and AUTO work as in every test: see [The menu](Manual.md#the-menu).

## What to expect
The display shows `24.A.` and three digits; A is the step.

### Step 1: hold still
The three digits stay blank and the INT LED is off: nothing is measured. Use this step to adjust the offset servo: the chopper clock **xChopper** is on TP2401 (about 27 Hz), the demodulator on TP2402, the chopper amplifier on TP2406 and the output on TP2407, all against TP2405 (0V). Set **Spike** first, because it also moves the offset. After a change, wait a minute before you judge the offset: the servo is slow. See [N24 Schematics](../../Hardware/N24/Schematics.md).

### Steps 2 to 5: the gain
The first result is on its way when low bars appear: `_`, `__`, `___`.

| Display | Meaning |
| - | - |
| `000` to `999` with + or - | How far the measured value is from the voltage in the table, in 0.01 %: `015` with + is 0.15 % too high |
| `---` with ▲ or ▼ | More than 10 % too high (▲) or too low (▼) |
| `---` | No usable conversion: far too much input voltage, or a fault |

Adjust the trimmer until the display shows the deviation of your own voltage. With 1.002 V that is `020` with +, not `000`.

> [!NOTE]
> - Set the 200 mV range first. Its feedback network stays connected on the other ranges, so R1410 also shifts those a little.
> - The scale of N25 (R2517, **Cal 1**) is part of every result, so set that first, with [test N25](TestN25.md). If all ranges are off by the same amount, look at N25 and the references of N21, not at these trimmers.
> - In step 4 the result is twice as coarse, because N25 only gets 0.5 V.
> - In step 5 N25 only gets 0.1 V. One count is then 0.05 %, so the last digit isn't reliable, and an offset of 0.1 mV in N25 already gives 0.1 %. So run step 4 of [test N25](TestN25.md) first, which measures at the same level, and subtract its result from this one. Do this step last.

### Frequency response
Steps 2 to 5 also show how flat a range is:

1. Set the generator to 1 kHz, and wait for a result.
2. Press **OFFSET**. The result becomes the reference: the display goes to `000` and the lamp in the key lights.
3. Change the frequency, but not the voltage. The display now shows the deviation from the reference in 0.01 %, with + or -. Wait for the second result after a change: the first one can still contain readings of the old frequency.
4. Press OFFSET again, or go to another step, for the normal reading.

Each range has its own trimmer capacitor on N1:

| Step | Range | Trimmer capacitor |
| - | - | - |
| 2 | 200 mV | C1406 |
| 3 | 2 V | C1412 |
| 4 | 20 V | C1418 |
| 5 | 200 V | C1428 |

More capacitance gives more feedback, so less gain at high frequencies. Adjust with a square wave of about 1 kHz and a scope on TP2407: flat tops without overshoot or rounded corners. Then check the result with these steps.

The owner's manual (section 2.1.2) gives these limits for the error of the reading:

| Frequency | 200 mV and 2 V range | 20 V and 200 V range |
| - | - | - |
| 30 Hz to 20 kHz | 0.2 % of the reading + 0.07 % of the range | 0.1 % + 0.05 % |
| 20 to 100 kHz | 0.4 % + 0.07 % | 0.3 % + 0.05 % |

> [!NOTE]
> - The output of the generator can change with the frequency as well. Check it with the reference DMM, as far as that one is accurate at that frequency.
> - N25 is part of every result. If all ranges drop by the same amount at high frequencies, look at N25 or the generator, not at the capacitors.

### Step 6: crest factor
The three digits are blank as long as the detector is quiet. When it trips, the last digit shows the crest factor mark of the original firmware: a small `c` in the upper half of the digit (see [Display Unit](../../Hardware/N2/Operation.md#codes)). The mark stays for half a second after the last peak. By calculation, the detector trips at a peak of about 9 V on the output of N24, which on the 2 V range is also about 9 V on the input.

## When something is wrong
| Symptom | Look at |
| - | - |
| Steps 2 to 5: `---` with ▼, whatever the input | Relay K1401 on the motherboard, the [AC amplifier input](../../Hardware/N1/MainSheet.md#ac-amplifier-input), N24, N25 |
| One range is not flat, the others are | Its trimmer capacitor, see [Frequency response](#frequency-response) |
| Only step 2 is good | Relay K1403: without it, N24 always has a gain of 10 |
| Step 3, 4 or 5 is far too high | Relay K1404 (step 3), K1405 (step 4) or K1406 (step 5) |
| All four are off by the same amount | N25 (**Cal 1**), and the ADC ([test N21](TestN21.md)) |
| Step 6: the mark is always there | A2402 on N24, V1808 and the latch D1801 on N1 |
| Step 6: the mark never appears | The same, or the generator doesn't reach 9 V peak |

> [!NOTE]
> This table is worked out from the schematics.

---
<!-- menu: made by a script, do not edit -->
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · **Test N24** · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->
