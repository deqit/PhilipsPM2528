# cAL28 Testrom · Test N20
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; cAL28 Testrom › [Overview](README.md) · [Manual](Manual.md) · **Test N20** · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Internals](Internals.md)

Test N20 checks the [ADC Control](../N20/README.md): the logic that starts and ends a conversion, times the ramp-up and passes the clock pulses to the counter. N20 has no trimmers, so there's nothing to adjust: this test shows whether the ADC can be trusted before you go on with the other cards.

## Setup
Use **cAL28-1**. All cards in, S1801A at 50 Hz, nothing on the input sockets. You need no instruments.

The test needs N21 and the counter D1806 on N1 as well: N20 can't finish a conversion without them. The table under [When a bar is missing](#when-a-bar-is-missing) helps to tell them apart.

## What it does
The CPU sees four things of N20: **AZ**, **POL**, the **XC20** pulses, and, through the counter, the **CPC** pulses. The test has two steps, which differ in the input of the ADC:

| Step | ADC input | Multiplexer D1101 |
| - | - | - |
| 1: control and timing | Measuring zero, so the ramp-down is over at once and the conversion takes as long as the ramp-up | Y0 (ADC TEST) |
| 2: counting | The +2 V reference, so the ramp-down takes as long as the ramp-up | Y5 (**VREF_2V**), which the original firmware never uses |

Within a step the test repeats its conversions endlessly, with 200 ms of auto-zero in between, and updates the display after each one. Both steps do one round without HSM and one with HSM in turn, so the lamp in the EXT key goes on and off.

| Key | What it does |
| - | - |
| UP, DOWN | The other step |
| AUTO, 1 s | Back to the menu |

## What to expect
The display shows `20.`, the step with a decimal point, and three result digits A, B and C. A bar is lit while its check is good.

### Step 1: control and timing
A good meter shows `20.1.≡≡≡`, after about 1.5 s.

| Digit | Top bar | Middle bar | Bottom bar |
| - | - | - | - |
| A: control | **SAZ** breaks off a running conversion and sets **AZ** | **SRUP** clears **AZ** | The conversion ends by itself (without HSM) |
| B: timing without HSM | The ramp-up takes 100 ms (97-104 ms accepted) | No **XC20** pulses during ramp-up, and the counter restarts for the ramp-down | The ramp-up time is still right when the counter starts above 10.000 |
| C: timing with HSM | The ramp-up takes 20 ms (18-22 ms accepted) | As B | As B |

The bottom bar of B and C needs some explanation. The conversion starts with **RC**, which clears the counter. When the counter stands at 10.000 or more, that makes **C20000** rise, just like a real overflow. N20 ignores this edge because **SRUP** is still high (see [Counter overflow gate](../N20/Schematics.md#counter-overflow-gate)). If that fails, the ramp-up is one overflow short: 90 ms, or 10 ms with HSM. In normal use you'd see that as readings that are wrong now and then, depending on the reading before. The test breaks off a conversion after 6.6 ms, when the counter is at about 13.200, and measures the next one.

### Step 2: counting
A good meter shows `20.2.≡≡≡` and the - sign, after about 1 s.

| Digit | Top bar | Middle bar | Bottom bar |
| - | - | - | - |
| A: conversion | It ends by itself, without HSM | It ends by itself, with HSM | The polarity is right: **POL** is logic 0, a negative input |
| B: counting without HSM | 200.000 counts (± 2 %) | The conversion takes 200 ms (196-204 ms) | The counter stands still after the conversion |
| C: counting with HSM | 40.000 counts (± 2 %) | The conversion takes 40 ms (39-41 ms) | As B |

The sign lamp shows what **POL** is: - for logic 0, + for logic 1. It's off when the conversion didn't end.

The input of N21 is normally inverted, but the +2 V reference comes in directly. So to the ADC it's a negative input, and the - sign is right.

The input is +2VRef, and a negative input ramps down with -2VRef. So the count shows the ratio of the two references, and the limit of 2 % leaves room for a meter that isn't adjusted yet. The ± 2 % is not a Philips value; it was chosen for this test.

The top and middle bar look at the same ramp-down in two ways: the top bar with the counter, the middle bar with the time measured by the CPU. If only the counting is wrong, the middle bar stays on.

## When a bar is missing
| Symptom | Look at |
| - | - |
| Step 1: A, B and C all blank | **AZ** never goes low: the clock **CP** (TP2001 on N20), **SRUP** (TP1004 on N1), D2009B, or N20 isn't in its socket |
| Step 1: A has no top bar | **SAZ** doesn't reach D2009B. The bottom bars of B and C are then off too, because the test can't stop the counter |
| Step 1: A has no bottom bar, B and C blank | The conversion doesn't end. Follow **COMP** (TP2006) and **RDY** (TP2002): D2006B, D2003B, or N21 |
| Step 1: B has no top and no bottom bar | Ramp-up time: the overflow counter D2002B, D2004A, D2008A. Is S1801A at 50 Hz? |
| Step 1: C has no top and no bottom bar, B is good | **HSM** doesn't reach D2004A |
| Step 1: B and C have no middle bar | **XC20** pulses get through during ramp-up (D2007A, D2007B, R2002, C2008), or **RC** doesn't restart the counter (D2005A, D2004B) |
| Step 1: only the bottom bars of B and C are off | The overflow pulse isn't blocked during **SRUP**: D2006D, D2001B. Look at step 2 first: a counter that keeps running can also switch bars of B and C off |
| Step 2: B and C have no top bar, but the middle one is on | The time is right, the count isn't: **CPC** (TP2011), the counter D1806, or **XC20** on its way to the CPU |
| Step 2: B and C have no top and no middle bar | The ramp-down takes too long or too short: the references on N21 (TP2101 and TP2102), or the integrator |
| Step 2: B and C have no bottom bar | The counter keeps running after the conversion: the gate D2005B, D2010C, or **RDY** |
| Step 2: only C is wrong | **HSM** doesn't reach D2004A |
| Step 2: A has no top and no middle bar | The conversion doesn't end: see step 1 |
| Step 2: A has no bottom bar, with the + sign | **POL**: D2001A, or **COMP** from N21 |

The middle bar of C in step 2 is coarse: its steps are 1 ms, or 2.5 % of the conversion. A reference that is a few percent off can then leave the middle bar on. Judge the references by B.

> [!NOTE]
> This table is worked out from the schematics. In the emulator nine faults were simulated, among them a dead **SAZ**, a missing **HSM**, leaking **XC20** pulses and a counter that doesn't stop; each showed up as described.

---
cAL28 Testrom › [Overview](README.md) · [Manual](Manual.md) · **Test N20** · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Internals](Internals.md)
