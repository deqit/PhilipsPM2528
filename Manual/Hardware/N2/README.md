# Display Unit (N2)
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · **N2** · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N2:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->

The display unit is the front panel: six 7-segment digits, the indicator lamps and LEDs, and the 18 keys. It has no intelligence of its own; the CPU on the motherboard writes every segment and scans the keys.

## Functions
- Driving six 7-segment LED digits through shift registers
- Showing the function, the unit, the sign and the trigger mode with LEDs and small lamps
- Reading the keyboard, and interrupting the CPU when a key is pressed
- Making its own -5 V supply

## Signal flow
The display unit hangs on the CPU's expander bus. The peripheral select on the motherboard tells it whether the CPU talks to its I/O expanders or to the digit shift registers. It connects to the motherboard through connector X201.

```mermaid
flowchart LR
    subgraph N1["Motherboard"]
        CPU["CPU (8035)"]
        PS["Peripheral select<br/>D1803A"]
        INT["Interrupt controller"]
        X201["Connector X201"]
    end
    subgraph N2["Display Unit N2"]
        DU["Expanders, displays,<br/>indicators, keys"]
    end
    CPU <-. "both ways: P20-P23<br/>to N2: PROG, P24, P25" .-> X201
    CPU -. "P26, P27" .-> PS
    PS -. "/PS1, /PS2" .-> X201
    X201 -. "/INTX" .-> INT
    X201 <-. "both ways: P20-P23<br/>to N2: PROG, P24, P25, /PS1, /PS2<br/>from N2: /INTX" .-> DU
    style N2 fill:#fff3a0,color:#000
```

## Connector

🟦 signal · 🟧 supply / zero · ⬛ not connected

▽1 = measuring zero, ▽2 = supply zero (Philips numbering). "▽2 via ▽4" means the card's own zero ▽4, which N1 joins to ▽2. See [Measuring zero and supply zero](../../Instrument/Zeros.md#measuring-zero-and-supply-zero).

| Pin | Name | I/O | Description | Connected to |
| -: | - | :-: | - | - |
| 1 | 🟦 **/PS2** | I | Select the digit shift registers | Motherboard (D1803A) |
| 2 | 🟦 **/PS1** | I | Select the I/O expanders | Motherboard (D1803A) |
| 3 | 🟦 **PROG** | I | Expander strobe, also the shift clock | CPU |
| 4 | 🟦 **P22** | I/O | Expander bus bit 2 | CPU |
| 5 | 🟦 **P20** | I/O | Expander bus bit 0, also the serial segment data | CPU |
| 6 | 🟦 **/INTX** | O | Key pressed (interrupt) | Motherboard (interrupt controller) |
| 7 | ⬛ - |  | Not connected |  |
| 8 | 🟧 **-10VUNREG** |  | Unregulated supply | Motherboard |
| 9 | 🟧 **Supply zero** |  | ▽2 | Motherboard |
| 10 | ⬛ - |  | Not connected |  |
| 11 | 🟦 **P21** | I/O | Expander bus bit 1 | CPU |
| 12 | 🟦 **P23** | I/O | Expander bus bit 3 | CPU |
| 13 | 🟦 **P24** | I | Device select bit 0 | CPU |
| 14 | 🟦 **P25** | I | Device select bit 1 | CPU |

_N2 has no relays or analog switches._

## Testing
- [Test 1](../../CustomFirmware/dIAG28/Test01.md) (dIAG28): the lamps, digits and decimal points
- [Test 2](../../CustomFirmware/dIAG28/Test02.md) (dIAG28): the outputs of the port expanders
- [Test 3](../../CustomFirmware/dIAG28/Test03.md) (dIAG28): the keys

---
<!-- menu: made by a script, do not edit -->
**N2:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->
