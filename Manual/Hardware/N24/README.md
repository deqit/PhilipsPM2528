# AC Amplifier (Expansionboard N24)
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · **N24** · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N24:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->

This expansion board is the wideband amplifier for the AC functions. Its output feeds the RMS converter (N25) and the peak detector (N27).

## Functions
- Amplifying the AC input signal over a wide frequency range
- Keeping its own DC offset at zero with a slow chopper servo
- Detecting signals with a crest factor that is too high (**CFI**)

N24 has no relays: the gain is set by the input network on the motherboard, and the firmware doesn't touch this board.

## Signal flow
N24 gets its input and feedback networks from the motherboard and feeds the RMS converter and the peak detector. All its signals go through its socket X24 on the motherboard.

```mermaid
flowchart LR
    subgraph N1["Motherboard"]
        NET["Input and feedback networks<br/>K1401-K1406"]
        CFL["CFI latch<br/>D1801"]
        X24["Socket X24"]
        X25["Socket X25"]
        X26["Socket X26"]
        X27["Socket X27"]
    end
    subgraph N24["Expansionboard N24"]
        AC["AC Amplifier"]
    end
    N25["N25<br/>RMS Converter"]
    N27["N27<br/>Peak Detector"]
    N26["N26<br/>HF Unit"]
    NET <-. "to N24: IN<br/>from N24: OUT (feedback, K1403)" .-> X24
    X24 <-. "to N24: IN<br/>from N24: OUT, CFI" .-> AC
    X24 -. "CFI" .-> CFL
    X24 -. "OUT" .-> X25
    X25 -. "OUT" .-> N25
    X24 -. "OUT" .-> X27
    X27 -. "OUT" .-> N27
    N26 -. "HF A" .-> X26
    X26 -. "HF A (Vhf, via V1401)" .-> NET
    style N24 fill:#fff3a0,color:#000
```

## Edge connector

🟦 signal · 🟧 supply / zero · ⬛ not connected

▽1 = measuring zero, ▽2 = supply zero (Philips numbering). "▽2 via ▽4" means the card's own zero ▽4, which N1 joins to ▽2. See [Measuring zero and supply zero](../../Instrument/Zeros.md#measuring-zero-and-supply-zero).

| Pin | Name | I/O | Description | Connected to | Testpoint |
| -: | - | :-: | - | - | - |
| 1 | 🟧 **Supply zero** |  | ▽2 via ▽6 | Motherboard | TP2405 |
| 2 | 🟧 **-5V** |  | Supply | Motherboard |  |
| 3 | 🟧 **-15V** |  | Supply | Motherboard |  |
| 4 | 🟧 **+15V** |  | Supply | Motherboard |  |
| 5 | 🟧 **+5V** |  | Supply (not used on the card) | Motherboard |  |
| 6 | 🟧 **Supply zero** |  | ▽2 via ▽3 | Motherboard |  |
| 7 | ⬛ - |  | Not connected |  |  |
| 8 | ⬛ - |  | Not connected |  |  |
| 9 | 🟧 **Supply zero** |  | ▽2 via ▽4 | Motherboard |  |
| 10 | 🟦 **IN** | I | AC input signal, from the input network | Motherboard (K1404-K1406) |  |
| 11 | 🟧 **Supply zero** |  | ▽2 via ▽4 | Motherboard |  |
| 12 | ⬛ - |  | Not connected |  |  |
| 13 | 🟧 **Supply zero** |  | ▽2 via ▽5 | Motherboard |  |
| 14 | 🟦 **CFI** | O | Crest Factor Indicator: 0 V at rest, pulled towards -15 V when the signal is too high | CFI latch D1801 (CPU) |  |
| 15 | ⬛ - |  | Not connected |  |  |
| 16 | ⬛ - |  | Not connected |  |  |
| 17 | 🟦 **OUT** | O | Amplified AC signal | N25 (IN), N27 (IN), K1403 | TP2407 |
| 18 | ⬛ - |  | Not connected |  |  |
| 19 | 🟧 **Supply zero** |  | ▽2 via ▽6 | Motherboard |  |

_N24 has no relays. Its only switches are the chopper FETs of the offset servo, described under Operation._

## Testing
- [Test N24](../../CustomFirmware/cAL28/TestN24.md) (cAL28): gain, frequency response and crest factor detector

---
<!-- menu: made by a script, do not edit -->
**N24:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->
