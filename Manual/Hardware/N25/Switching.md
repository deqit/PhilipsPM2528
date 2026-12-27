# RMS Converter (Expansionboard N25) · Switching
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [**N25**](README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N25:** [Overview](README.md) · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · **Switching**
<!-- /menu -->

N25 has one relay. It divides the output by 10 in the highest voltage range, on top of the ×0.01 of the AC amplifier. The CPU drives it from D1703 P52; the port map is on [Firmware › Ports](../../PhilipsFirmware/Ports.md#expander-ports-8243).

## Relay
| Relay | Driven by | Switches |
| - | - | - |
| **K2501** | **/DIV10** (pin 15), D1703 P52 on the motherboard (port bit 0 = on) | Ties the foot of the output divider (R2501 pin 9) to zero: OUT = ÷10 |

## Per function and range
● = energised (closed) · blank = released (open)

| Function | Range | K2501 |
| - | - | :-: |
| V AC, V DC+AC | 200 mV – 200 V |  |
| V AC, V DC+AC | 2000 V | ● |
| Vpeak high, low, ampl | 2000 mV – 200 V |  |
| Vpeak high, low, ampl | 2000 V | ● |
| All other functions |  |  |

The A DC+AC and Vhf functions also use N25, but never with K2501.

_Source: the relay routine in the firmware, run in an emulator, with the expander wiring of Fig 7.6 of the service manual._

---
<!-- menu: made by a script, do not edit -->
**N25:** [Overview](README.md) · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · **Switching**
<!-- /menu -->
