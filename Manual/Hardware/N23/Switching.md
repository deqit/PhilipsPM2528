# Current Source (Expansionboard N23) · Switching
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [**N23**](README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N23:** [Overview](README.md) · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · **Switching**
<!-- /menu -->

N23 has seven relays. They set the measuring current for the Ω ranges and °C. In all other functions they are all off. The CPU drives them directly from port expander D1701 on the motherboard (port bit 0 = on); the port map is on [Firmware › Ports](../../PhilipsFirmware/Ports.md#expander-ports-8243).

## Relays
| Relay | Driven by | Switches |
| - | - | - |
| **K2301** | **/I_10mA** (pin 10), D1701 P52 | Ladder tap with trimmer R2321 (200 Ω, 10 mA) to the common node (TP2303) |
| **K2302** | **/I_1mA** (pin 11), D1701 P51 | Ladder tap with trimmer R2317 (2000 Ω, 1 mA) to the common node |
| **K2303** | **/I_100uA** (pin 12), D1701 P43 | Ladder tap with trimmer R2313 (20 kΩ, 100 µA) to the common node |
| **K2304** | **/I_10uA** (pin 13), D1701 P42 | Ladder tap with trimmer R2309 (200 kΩ, 10 µA) to the common node |
| **K2305** | **/OUT_DIRECT** (pin 14), D1701 P41 | Connects the common node to V2309/C2305, so the current goes straight to the output: the low ranges |
| **K2306** | **/MOHM** (pin 15), D1701 P40 | Connects the common node to the MΩ shunt R2326 + R2327 and the 9.01 MΩ divider (TP2304) |
| **K2307** | **/DIV_1M** (pin 16), D1701 P50 | Puts the 1 MΩ divider (R2331 trimmer) in parallel with the 9.01 MΩ one |

## Per function and range
● = energised (closed) · blank = released (open)

| Function | Range | K2301 | K2302 | K2303 | K2304 | K2305 | K2306 | K2307 |
| - | - | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Ω 2-wire, Ω 4-wire | 200 Ω | ● |  |  |  | ● |  |  |
| Ω 2-wire, Ω 4-wire | 2000 Ω |  | ● |  |  | ● |  |  |
| Ω 2-wire, Ω 4-wire | 20 kΩ |  |  | ● |  | ● |  |  |
| Ω 2-wire, Ω 4-wire | 200 kΩ |  |  |  | ● | ● |  |  |
| Ω 2-wire, Ω 4-wire | 2000 kΩ |  | ● |  |  |  | ● | ● |
| Ω 2-wire | 20 MΩ |  |  | ● |  |  | ● | ● |
| Ω 2-wire | 200 MΩ |  |  | ● |  |  | ● |  |
| Ω 2-wire | 2000 MΩ |  |  |  | ● |  | ● |  |
| °C |  |  | ● |  |  | ● |  |  |
| All other functions |  |  |  |  |  |  |  |  |

°C uses the same relays as the 2000 Ω range (1 mA). The currents and full-scale voltages per range are on the [Operation](Operation.md) page.

_Source: the relay routine in the firmware, run in an emulator, with the expander wiring of Fig 7.6 of the service manual._

---
<!-- menu: made by a script, do not edit -->
**N23:** [Overview](README.md) · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · **Switching**
<!-- /menu -->
