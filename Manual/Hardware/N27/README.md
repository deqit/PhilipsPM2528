# Peak Detector (Expansionboard N27)
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · **N27** · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N27:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

This expansion board captures the highest or lowest value of the AC signal (function Vpeak). It is an option.

## Functions
- Scaling the signal from N24 (×1 or ×0.1)
- Selecting the high peak (Û) or the low peak (Ǔ)
- Holding the peak on a capacitor, with a reset by the CPU
- Telling the CPU when a peak is captured and stable (**/BSY**, **/STADC**)

## Signal flow
N27 takes the output of the AC amplifier and hands the held peak to the ADC. The CPU controls it and waits for its status lines. All its signals go through its socket X27 on the motherboard.

```mermaid
flowchart LR
    N24["N24<br/>AC Amplifier"]
    subgraph N27["Expansionboard N27"]
        PK["Peak Detector"]
    end
    subgraph N1["Motherboard"]
        EXP["Port expander<br/>D1703"]
        MUX["ADC input mux<br/>D1101"]
        X24["Socket X24"]
        X27["Socket X27"]
    end
    N24 -. "OUT" .-> X24
    X24 -. "OUT" .-> X27
    EXP <-. "to N27: /X1, SEL, /RESET<br/>from N27: /BSY, /STADC" .-> X27
    X27 -. "OUT" .-> MUX
    X27 <-. "to N27: OUT (N24), /X1, SEL, /RESET<br/>from N27: /BSY, /STADC, OUT" .-> PK
    style N27 fill:#fff3a0,color:#000
```

## Edge connector

🟦 signal · 🟧 supply / zero · ⬛ not connected

▽1 = measuring zero, ▽2 = supply zero (Philips numbering). "▽2 via ▽4" means the card's own zero ▽4, which N1 joins to ▽2. See [Measuring zero and supply zero](../../Instrument/Zeros.md#measuring-zero-and-supply-zero).

| Pin | Name | I/O | Description | Connected to | Testpoint |
| -: | - | :-: | - | - | - |
| 1 | 🟧 **Supply zero** |  | ▽2 via ▽3 | Motherboard |  |
| 2 | 🟧 **-5V** |  | Supply | Motherboard |  |
| 3 | 🟧 **-15V** |  | Supply | Motherboard |  |
| 4 | 🟧 **+15V** |  | Supply | Motherboard |  |
| 5 | 🟧 **+5V** |  | Supply | Motherboard |  |
| 6 | 🟧 **Measuring zero** |  | ▽1 via ▽4 | Motherboard |  |
| 7 | 🟦 **IN** | I | AC signal | N24 (OUT) |  |
| 8 | 🟧 **Measuring zero** |  | ▽1 via ▽4 | Motherboard |  |
| 9 | 🟦 **/X1** | I | Relay K2701: shorts the ÷10 divider | CPU (D1703 P73) |  |
| 10 | 🟧 **Supply zero** |  | ▽2 via ▽6 | Motherboard |  |
| 11 | 🟦 **SEL** | I | Peak select: 0 = high peak (Û), 1 = low peak (Ǔ) | CPU (D1703 P50) |  |
| 12 | 🟦 **OUT** | O | Held peak value | ADC input selector | TP2703 |
| 13 | ⬛ - |  | Not connected |  |  |
| 14 | 🟦 **/RESET** | I | Discharges the hold capacitor (low pulse before each reading) | CPU (D1703 P53) |  |
| 15 | 🟦 **/BSY** | O | Busy: the comparator is still active | CPU (D1703 P41) |  |
| 16 | 🟦 **/STADC** | O | Start ADC: the peak is captured and stable | CPU (D1703 P42) |  |
| 17 | ⬛ - |  | Not connected |  |  |
| 18 | ⬛ - |  | Not connected |  |  |
| 19 | 🟧 **Measuring zero** |  | ▽1 via ▽5 | Motherboard | TP2702 |

## Testing
There is no test for the card itself.

- [Test 4](../../CustomFirmware/dIAG28/Test04.md) (dIAG28): only the control lines to the card
- [Relay test](../../CustomFirmware/cAL28/TestRelays.md) (cAL28): K2701

---
<!-- menu: made by a script, do not edit -->
**N27:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
