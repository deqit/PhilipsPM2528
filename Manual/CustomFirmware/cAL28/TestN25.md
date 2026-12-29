# cAL28 Testrom · Test N25
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [dIAG28 Testrom](../dIAG28/README.md) · [**cAL28 Testrom**](README.md)<br>
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · **Test N25** · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->

Test N25 checks and adjusts the [RMS Converter](../../Hardware/N25/README.md): its offsets, scale and balance, the ÷10 output divider, and how fast it responds. Run the tests of [N20](TestN20.md) and [N21](TestN21.md) first: this test measures with the ADC.

## Setup
Use **cAL28-2**. All cards in, S1801A at 50 Hz, the switch S2501 on N25 in its normal position (SLOW). Let the meter warm up with the cover on before you adjust anything. What goes on the V/Ω and 0 sockets depends on the step:

| Step | On the input | Instruments |
| - | - | - |
| 1: hold still | A short | DMM |
| 2: scale | 1 V rms, 1 kHz sine | Function generator, reference DMM (true rms) |
| 3: balance | +1 V DC, then the same voltage with the wires swapped | DC source, reference DMM |
| 4: small signal | 0.1 V rms, 1 kHz sine | Function generator, reference DMM (true rms) |
| 5: divider | 1 V rms, 1 kHz sine. Anything from 0.55 to 1.25 V will do | Function generator |
| 6: response time | The same as step 5 | Function generator |

The signal reaches N25 through N24. So put the reference DMM on **TP2505**, the input of N25, against **TP2506** (0V), and not on the sockets: that keeps the gain of N24 out of the measurement. The voltage has to be stable and within 10 % of the value in the table.

> [!NOTE]
> Set the offset of N24 first ([test N24](TestN24.md), step 1), and the gains of N24 (steps 2 to 5 of that test) after N25.

## What it does
The relays are set as the original firmware does it for the 2 V range of V AC. Step 3 uses V DC+AC, because V AC blocks DC. The LED in the V AC key is on, or the one in the V DC+AC key in step 3. They return to the start state when you go back to the menu.

| Step | What it does | Trimmers | New result every |
| - | - | - | - |
| 1: hold still | Nothing: no conversions and no relays that switch | R2504 (**Voff 1**), R2514 (**Voff 2**) | - |
| 2: scale | Measures the output of N25 | R2517 (**Cal 1**), jumpers A to D | 4 s |
| 3: balance | The same, with DC | R2510 (**Cal 2**) | 4 s |
| 4: small signal | The same, compared with 0.1 V | R2504, R2514 | 4 s |
| 5: divider | Measures the output with K2501 open and closed, and works out the ratio | - | About 13 s; the relay clicks twice |
| 6: response time | Switches the signal off and on with K1401, and measures how far the output is after 50 ms | - | About 2 s; the relay clicks twice |

Steps 2 to 6 only use conversions in High Speed Mode (HSM), so the lamp in the HR key is on. In steps 2 to 5, each conversion is compared with measuring zero, and a result is the average of 8 (step 5: 8 for each position of the relay).

## Keys
| Key | Steps | What it does |
| - | - | - |
| INT | 2 to 5 | Stops the conversions: the display holds its value, and auto-zero goes on. Again: starts them, with a new average |

UP, DOWN and AUTO work as in every test: see [The menu](Manual.md#the-menu).

## What to expect
The display shows `25.A.` and three digits; A is the step.

### Step 1: hold still
The three digits stay blank and the INT LED is off: nothing is measured. Measure the virtual ground of the rectifier on TP2501 and the output on TP2503, both against TP2506. Both should be close to 0 V. See [N25 Schematics](../../Hardware/N25/Schematics.md).

### Steps 2 to 4
The first result is on its way when low bars appear: `_`, `__`, `___`.

| Display | Meaning |
| - | - |
| `000` to `999` with + or - | How far the output is from 1 V (step 4: 0.1 V), in 0.01 %: `015` with + is 0.15 % too high |
| `---` with ▲ or ▼ | More than 10 % too high (▲) or too low (▼) |
| `---` | No usable conversion: far too much input voltage, or a fault |

- **Step 2:** adjust **Cal 1** until the display shows the deviation of the voltage on TP2505. With 1.002 V there, that is `020` with +. If the trimmer runs out of range, use the jumpers A to D ([Scale](../../Hardware/N25/Schematics.md#scale)).
- **Step 3:** both polarities should give the same deviation from the voltage on TP2505. If not, adjust **Cal 2**. Measure TP2505 again after swapping the wires: an offset of N24 makes one polarity larger and the other smaller, which looks just like a bad balance.
- **Step 4:** the offsets hardly matter at 1 V, but they do at 0.1 V. If step 2 is right and step 4 isn't, look at **Voff 1** and **Voff 2**. One clock pulse of the ADC is 0.05 % here, so the last digit says little.

After a change on the input, wait for the second result: N25 needs time to settle, and in step 3 the slow offset servo of N24 does too.

> [!NOTE]
> Step 2 is also a check of the RMS conversion itself: a square wave, a triangle or a pulse with the same RMS value should give the same result as the sine.

### Step 5: divider
One low bar means that the first half is done.

| Display | Meaning |
| - | - |
| `000` to `999` with + or - | How far the ratio is from 10, in 0.01 %. This is good to about 0.05 % |
| A value with a decimal point, such as `8.52` | The ratio itself: it's 10 % or more too low |
| `---` with ▲ | The ratio is 11 or more |
| `---` with ▼ | The output hardly changes when K2501 closes |
| `---` | The input voltage is too low or too high, or there was no usable conversion |

There's no trimmer for this: the divider is part of the thin-film network R2501.

### Step 6: response time
K1401 disconnects the V/Ω socket from N24 for a second, and connects it again. A conversion of 20 ms starts 50 ms later, and another one a second after that, when N25 has settled. The display shows the first as a part of the second. One low bar means that the first conversion is done.

| Display | Meaning |
| - | - |
| About `0.52` | S2501 at SLOW, and the capacitors are good. 10 % more capacitance gives `0.47`, 10 % less `0.57` |
| About `0.61` | C2506 has lost half of its value |
| `0.68` to `0.76` | C2506, C2515 or C2516 is open, or a contact of S2501 |
| `1.00` | S2501 at FAST: the output has settled already |
| `---` | The input voltage is too low or too high, or there was no usable conversion |

These values are calculated with an ideal converter ([Averaging](../../Hardware/N25/Operation.md#averaging)) and a relay that closes at once. Each millisecond that K1401 needs takes off about 0.01. The step tells that something is wrong with the filter, but not which capacitor it is.

There's no trimmer for this either.

## When something is wrong
| Symptom | Look at |
| - | - |
| Steps 2 and 4: `---` with ▼, whatever the input | Is the signal on TP2505? If not: N24 and relay K1401. If it is: N25 |
| Step 3: `---` with ▼, step 2 is good | Relay K1402 on the motherboard |
| Step 3: one polarity is far too low | The rectifier: A2501, V2501 to V2503, V2508, V2509 |
| Steps 2 and 3 are off by the same amount | **Cal 1**, and the ADC ([test N21](TestN21.md)) |
| Step 5: `---` with ▼, or no click | Relay K2501, or **/DIV10** |
| Step 6: `1.00` | Switch S2501 is at FAST |
| Step 6: 0.6 or more, but not `1.00` | Switch S2501 (both contacts), then C2506, C2515 and C2516 |
| Step 6: `1.00` with S2501 at SLOW | Relay K1401 stays closed, or both contacts of S2501 are open |

> [!NOTE]
> This table is worked out from the schematics.

---
<!-- menu: made by a script, do not edit -->
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · **Test N25** · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · [Internals](Internals.md)
<!-- /menu -->
