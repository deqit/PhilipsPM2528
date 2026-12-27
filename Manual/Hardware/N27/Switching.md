# Peak Detector (Expansionboard N27) · Switching
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [**N27**](README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N27:** [Overview](README.md) · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · **Switching**
<!-- /menu -->

N27 has one relay, which sets the input scale, and an analog switch D2701 (HEF4066), which selects the high or the low peak. Both are driven from D1703 on the motherboard; the port map is on [Firmware › Ports](../../PhilipsFirmware/Ports.md#expander-ports-8243).

● = energised / closed · blank = released / open

## Relay
| Relay | Driven by | Switches |
| - | - | - |
| **K2701** | **/X1** (pin 9), D1703 P73 on the motherboard (port bit 0 = on). The same line drives K1303 on the motherboard | Shorts R2705 of the input divider, so the input passes at full size (×1 instead of ÷10) |

| Function | Range | K2701 | Scale |
| - | - | :-: | :-: |
| Vpeak high, low, ampl | 2000 mV – 200 V | ● | ×1 |
| Vpeak high, low, ampl | 2000 V |  | ÷10 |

Because the drive line is shared with K1303, K2701 also switches in other functions (V DC 200 mV – 2000 mV, Ω, A DC 20 mA – 2000 mA and °C). N27's output isn't used there, so that has no effect. The full list is on the [N1 Switching](../N1/Switching.md#routing) page.

## Peak select D2701 (HEF4066)
The level shifter D2703 (HEF4104) turns **SEL** into two complementary control signals. Only two of the four switches are used; the other two have their inputs and controls tied to -5 V.

| Switch | Pins | Control | Connects to the peak detector (A2703 +, TP2701) | Closed when |
| - | - | - | - | - |
| A | 1–2 | pin 13, from D2703 /O0 | The inverting amplifier A2702 (through R2711, clamped by V2718): high peak Û | SEL = 0 |
| C | 8–9 | pin 6, from D2703 O0 | The amplifier A2701 (through R2709, clamped by V2717): low peak Ǔ | SEL = 1 |

| Function | SEL | Switch A (Û) | Switch C (Ǔ) |
| - | :-: | :-: | :-: |
| Vpeak high | 0 | ● |  |
| Vpeak low | 1 |  | ● |
| Vpeak ampl | both | ● | ● |

In the amplitude function (Û - Ǔ) the firmware measures both peaks, one after the other, so each switch is closed in turn.

_Source: the relay routine in the firmware, run in an emulator, with the expander wiring of Fig 7.6 of the service manual; SEL polarity from the HEF4104 data sheet._

---
<!-- menu: made by a script, do not edit -->
**N27:** [Overview](README.md) · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · **Switching**
<!-- /menu -->
