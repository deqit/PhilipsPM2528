# HF Unit (Expansionboard N26) · Switching
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; N26 › [Overview](README.md) · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · **Switching**

N26 has five relays on three drive lines. They connect the HF probe loop in Vhf, and quieten the probe socket when it carries the Pt100 / 4-wire lines. The CPU drives them from port expander D1702 on the mainboard, through the ULN2003 D1704 (port bit 1 = on); the port map is on [Firmware › Ports](../Firmware/Ports.md#expander-ports-8243).

## Relays
| Relay | Driven by | Switches |
| - | - | - |
| **K2601** | **/SUM_ZERO** (pin 9), D1702 P73 | Shorts the sum node (R2602/R2603) to zero |
| **K2602** | **/VHF** (pin 7), D1702 P72, with K2603 | Ties the data hold line J (DataHold, pin 14) to zero |
| **K2603** | **/VHF**, with K2602 | Connects HFA (pin 12) to HFB (pin 13): in Vhf the carrier also goes to pin 12 and so to the measuring path. Otherwise pin 12 belongs to N22's output (K1610) |
| **K2604** | **/INTEGRATE** (pin 6), D1702 P71, with K2605 | Feeds the sum through R2609 to N22 (DCAmpIn, pin 10), which then works as integrator |
| **K2605** | **/INTEGRATE**, with K2604 | Connects N22's output (DCAmpOut, pin 11) through R2630 to the control node, which closes the loop. Not on the Philips drawing; taken from the board layout (page 54) and the firmware |

## Per function and range
● = energised (closed) · blank = released (open)

| Function | Range | K2601 | K2602<br>+K2603 | K2604<br>+K2605 |
| - | - | :-: | :-: | :-: |
| Ω 4-wire | all | ● |  |  |
| °C |  | ● |  |  |
| Vhf | 200 mV, 2000 mV |  | ● | ● |
| All other functions |  |  |  |  |

Why each relay is needed is explained on the [Operation](Operation.md) page.

_Source: the relay routine in the firmware, run in an emulator, with the expander wiring of Fig 7.6 of the service manual._

---
N26 › [Overview](README.md) · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · **Switching**
