# RMS Converter (Expansionboard N25)
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · **N25** · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N25:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

This expansion board turns the amplified AC signal from N24 into a DC voltage equal to its true RMS value. The ADC then measures that DC voltage.

## Functions
- Full-wave rectifying the signal (absolute value)
- Computing the RMS value with a log/antilog circuit
- Averaging, with a FAST or SLOW setting (S2501)
- Dividing the output by 10 in the 2000 V range (K2501)

## Signal flow
N25 converts the output of the AC amplifier into a DC voltage for the ADC. All its signals go through its socket X25 on the motherboard.

```mermaid
flowchart LR
    N24["N24<br/>AC Amplifier"]
    subgraph N1["Motherboard"]
        EXP["Port expander<br/>D1703"]
        MUX["ADC input mux<br/>D1101"]
        X24["Socket X24"]
        X25["Socket X25"]
    end
    subgraph N25["Expansionboard N25"]
        RMS["RMS Converter"]
    end
    N24 -. "OUT" .-> X24
    X24 -. "OUT" .-> X25
    EXP -. "/DIV10" .-> X25
    X25 -. "OUT (RMS_OUT)" .-> MUX
    X25 <-. "to N25: OUT (N24), /DIV10<br/>from N25: OUT (RMS_OUT)" .-> RMS
    style N25 fill:#fff3a0,color:#000
```

## Edge connector

🟦 signal · 🟧 supply / zero · ⬛ not connected

▽1 = measuring zero, ▽2 = supply zero (Philips numbering). "▽2 via ▽4" means the card's own zero ▽4, which N1 joins to ▽2. See [Measuring zero and supply zero](../../Instrument/Zeros.md#measuring-zero-and-supply-zero).

| Pin | Name | I/O | Description | Connected to | Testpoint |
| -: | - | :-: | - | - | - |
| 1 | 🟧 **Supply zero** |  | ▽2 via ▽3 | Motherboard |  |
| 2 | ⬛ - |  | Not connected |  |  |
| 3 | 🟧 **-15V** |  | Supply | Motherboard |  |
| 4 | 🟧 **+15V** |  | Supply | Motherboard |  |
| 5 | 🟧 **+5V** |  | Supply (output clamp) | Motherboard |  |
| 6 | ⬛ - |  | Not connected |  |  |
| 7 | 🟦 **IN** | I | AC signal | N24 (OUT) | TP2505 |
| 8 | 🟧 **Measuring zero** |  | ▽1 via ▽4 | Motherboard | TP2506 |
| 9 | ⬛ - |  | Not connected |  |  |
| 10 | ⬛ - |  | Not connected |  |  |
| 11 | 🟧 **Measuring zero** |  | ▽1 via ▽5 | Motherboard |  |
| 12 | 🟧 **Measuring zero** |  | ▽1 via ▽4 | Motherboard |  |
| 13 | 🟦 **OUT** | O | DC voltage = RMS value of IN | ADC input selector (D1101) | TP2503 |
| 14 | 🟧 **Supply zero** |  | ▽2 via ▽6 (relay) | Motherboard |  |
| 15 | 🟦 **/DIV10** | I | Relay K2501 (÷10) | CPU (D1703) |  |
| 16 | ⬛ - |  | Not connected |  |  |
| 17 | ⬛ - |  | Not connected |  |  |
| 18 | ⬛ - |  | Not connected |  |  |
| 19 | ⬛ - |  | Not connected |  |  |

## Testing
- [Test N25](../../CustomFirmware/cAL28/TestN25.md) (cAL28): scale, balance, small signals, output divider and response time
- [Relay test](../../CustomFirmware/cAL28/TestRelays.md) (cAL28): K2501

---
<!-- menu: made by a script, do not edit -->
**N25:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
