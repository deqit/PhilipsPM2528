# DC Amplifier (Expansionboard N22) · Switching
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [**N22**](README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N22:** [Overview](README.md) · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · **Switching**
<!-- /menu -->

N22 has two relays and two switching FETs. The relays set the gain of the amplifier per function and range. The FETs are part of the chopper and switch all the time, in every function.

## Relays
| Relay | Driven by | Switches | Energised in |
| - | - | - | - |
| **K2201** | **/GAIN_X1** (pin 18), from port expander D1701 P72 on the motherboard. Low = energised; V2215 is the flyback diode | Shorts **HIOUT1** (pin 14) to **LO** (pin 8), bypassing the feedback divider R2233/R2232: gain ×1 | V DC 2 V–2000 V, Ω 2-wire (all ranges), A DC+AC 20 mA–2000 mA |
| **K2202** | **/GAIN_X1**, in parallel with K2201 | Shorts **HIOUT2** (pin 15) to **LO** (pin 8), so R2235 is bypassed as well | Same as K2201 |

Both relays always switch together, so the table below shows them as one column.

## Per function and range
● = energised (closed) · blank = released (open)

| Function | Range | K2201 + K2202 | Gain |
| - | - | :-: | :-: |
| V DC | 200 mV |  | ×10 |
| V DC | 2 V – 2000 V | ● | ×1 |
| V AC, V DC+AC | all |  | — |
| Ω 2-wire | 200 Ω – 2000 MΩ | ● | ×1 |
| Ω 4-wire | 200 Ω – 2000 kΩ |  | — |
| °C | |  | — |
| A DC | 2 µA – 2000 mA |  | ×10 |
| A DC+AC | 2 µA – 2000 µA |  | ×10 |
| A DC+AC | 20 mA – 2000 mA | ● | ×1 |
| Vpeak (option N27) | all |  | — |
| Vhf (option N26) | all |  | — |

"—" means the reading doesn't use the N22 gain in that function.

_Source: the relay tables in the firmware. Not yet checked on the bench._

## Switching FETs
| FET | Type | Function | Driven by | Active in |
| - | - | - | - | - |
| **V2205** | BSV81 (MOSFET) | Chopper: shorts the input of the chopper channel to zero | D2201 (HEF4047), about 325 Hz | All functions |
| **V2212** | BFW13 (JFET) | Synchronous demodulator: turns the chopped signal back into DC | D2201, same clock | All functions |

See [Operation](Operation.md#the-chopper-channel) for how the chopper channel works.

---
<!-- menu: made by a script, do not edit -->
**N22:** [Overview](README.md) · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · **Switching**
<!-- /menu -->
