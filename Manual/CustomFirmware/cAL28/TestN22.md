# cAL28 Testrom · Test N22
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [dIAG28 Testrom](../dIAG28/README.md) · [**cAL28 Testrom**](README.md)<br>
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · **Test N22** · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->

Test N22 checks and adjusts the [DC Amplifier](../../Hardware/N22/README.md): the chopper, the zero and the gain. Run [test N20](TestN20.md) and [test N21](TestN21.md) first, because this test measures with the ADC.

## Setup
Use **cAL28-1**. All cards in, S1801A at 50 Hz. Let the meter warm up with the cover on before you adjust anything. What goes on the V/Ω and 0 sockets depends on the step:

| Step | On the input | Instruments |
| - | - | - |
| 1: hold still | A short, or what the adjustment asks for | Scope, or a DMM |
| 2: zero | A short: a piece of copper wire straight across the sockets | - |
| 3: gain | A stable voltage of 0.10 to 0.15 V, either way round. The exact value doesn't matter | - |

> [!WARNING]
> - The source for step 3 must be **floating**, for example a battery with a resistor divider: N22 drives the 0 socket.
> - Don't connect more than 2 V. The input is connected straight to N22, without the divider, and nothing switches to a higher range.

## What it does
The relays are set as the original firmware does it for V DC 200 mV (gain ×10) and for V DC 2 V (gain ×1). The LED in the V DC key is on. They return to the start state when you go back to the menu.

| Step | What it does | Trimmers | New result every |
| - | - | - | - |
| 1: hold still | Gain ×10, and nothing else: no conversions and no relays that switch | R2216 (**Fchop**), R2209 (**Spike**), R2214 (**Ioff**) | - |
| 2: zero | Measures the output of N22 at gain ×10 | R2217 (**Voff**) | 4 s |
| 3: gain | Measures the same input at gain ×10 and at ×1, and works out the ratio | R2232 (**Gain ×10**) | 9.5 s; the relays click twice |

Steps 2 and 3 only use conversions in High Speed Mode (HSM), so the lamp in the HR key is on. Every conversion of N22 follows one of measuring zero, and only the difference counts.

## Keys
| Key | Steps | What it does |
| - | - | - |
| INT | 2 and 3 | Stops the conversions: the display holds its value, and auto-zero goes on. Again: starts them, with a new average |

UP, DOWN and AUTO work as in every test: see [The menu](Manual.md#the-menu).

## What to expect
The display shows `22.A.` and three digits; A is the step. The first result is on its way when low bars appear: `_`, `__`, `___`.

### Step 1: hold still
The three digits stay blank and the INT LED is off: nothing is measured. Use this step to adjust the chopper with a scope: **/Chopper** on TP2201, the demodulator on TP2202 and the chopper amplifier on TP2203, against TP2205 (measuring zero). See [N22 Schematics](../../Hardware/N22/Schematics.md).

### Step 2: zero
The value is the offset in **µV at the input**, with the sign lamp for + or -. Turn **Voff** (R2217) until it's as close to `000` as possible.

`---` with ▲ or ▼ means that the offset is too large to show: ▲ for a positive offset, ▼ for a negative one. Without an arrow there was no usable conversion.

> [!NOTE]
> With HSM, one clock pulse of the ADC is 5 µV at the input. If the ADC sees measuring zero as negative and the output of N22 as positive, or the other way round, its fixed error counts double: 10 µV per clock pulse. For the last few µV, use a DMM on TP2204 against TP2205: 50 µV there is 5 µV at the input.

### I offset
Step 2 can also be used to set the front-panel trimmer **R1207** (I offset), which cancels the input current of the DC amplifier. This isn't a step of its own:
1. Note the value with the input shorted.
2. Replace the short by a resistor of 10 MΩ, right on the sockets and shielded if possible.
3. Turn R1207 until the value is the same as with the short. The difference is 10 µV per pA of input current.

### Step 3: gain
| Display | Meaning |
| - | - |
| `000` to `999` with + or - | The ratio is less than 10 % away from 10. The value is the deviation in 0.01 %: `020` with + is a ratio of 10.02 |
| A value with a decimal point, such as `8.52` | The ratio itself: it's 10 % or more too low |
| `---` with ▲ | The ratio is 11 or more |
| `---` | The input voltage is too low or too high, or there was no usable conversion |

This step is a check: a fixed error of one clock pulse can already change the result by about 0.05 %. For the final setting of **Gain ×10** (R2232), compare the 200 mV range of the original firmware with a reference DMM.

> [!NOTE]
> The gain of 10 needs a resistor on the motherboard, which relay K1303 connects (see [N22 Operation](../../Hardware/N22/Operation.md#gain)). Without it the gain is about 8.5.

## When something is wrong
| Symptom | Look at |
| - | - |
| Step 2: `---` without an arrow | Run test N20 first. If that is good: is the input shorted, and does TP2204 stay near 0 V? |
| Step 2: a large value that **Voff** can't bring to zero | The trimmer only covers about ±30 µV. Check **Ioff** and the chopper first |
| Step 2: the value keeps moving | Draught, a short of another metal than copper, or the chopper |
| Step 3: about `8.5` | K1303 on the motherboard doesn't close, or R1201 |
| Step 3: `---` with a good input voltage | No clicks: the relays K2201 and K2202, or **/GAIN_X1**. Otherwise measure TP2204: about 10 × the input at gain ×10 |

> [!NOTE]
> This table is worked out from the schematics.

---
<!-- menu: made by a script, do not edit -->
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · **Test N22** · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->
