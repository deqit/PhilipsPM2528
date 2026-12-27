# ADC Analog (Expansionboard N21)
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [N1](../../../Deepdive/N1/README.md) · [N2](../../../Deepdive/N2/README.md) · [ADC](../../../Deepdive/ADC/README.md) · [N20](../../../Deepdive/N20/README.md) · **N21** · [N22](../../../Deepdive/N22/README.md) · [N23](../../../Deepdive/N23/README.md) · [N24](../../../Deepdive/N24/README.md) · [N25](../../../Deepdive/N25/README.md) · [N26](../../../Deepdive/N26/README.md) · [N27](../../../Deepdive/N27/README.md) · [N30](../../../Deepdive/N30/README.md) · [N31](../../../Deepdive/N31/README.md) · [N32](../../../Deepdive/N32/README.md) · [N34](../../../Deepdive/N34/README.md)<br>
**N21:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

This expansion board is the analog half of the dual-slope ADC: the integrator, the comparator and the voltage reference.

## Functions
- Making the ±2 V reference voltages
- Selecting the signal to integrate: input, reference or zero
- Integrating it, and detecting the zero crossing at the end of ramp-down
- Correcting its own offset during auto-zero

## Signal flow
N21 receives the conditioned input from the mainboard and is steered by the ADC Control (N20). The counter and the CPU on the mainboard turn the result into a reading. All its signals go through its socket X21 on the motherboard; the ones for N20 continue through socket X20.

```mermaid
flowchart LR
    subgraph N21["Expansionboard N21"]
        ANA["ADC Analog"]
    end
    subgraph N20["Expansionboard N20"]
        CTL["ADC Control"]
    end
    subgraph N1["Motherboard"]
        CPU["CPU (8035)"]
        CNT["Counter"]
        MUX["ADC input mux<br/>D1101"]
        X20["Socket X20"]
        X21["Socket X21"]
    end
    MUX -. "Input" .-> X21
    X21 <-. "to N21: Input, UP, DN+, DN-, AZ<br/>from N21: COMP" .-> ANA
    X20 <-. "to N21: UP, DN+, DN-, AZ<br/>from N21: COMP" .-> X21
    CTL <-. "from N20: UP, DN+, DN-, AZ, XC20, POL, CPC, RC<br/>to N20: COMP, SAZ, SRUP, CP, HSM, C20000" .-> X20
    X20 <-. "to CPU: AZ, XC20, POL<br/>from CPU: SAZ, SRUP, CP, HSM" .-> CPU
    X20 <-. "to counter: CPC, RC<br/>from counter: C20000" .-> CNT
    CNT -. "Count" .-> CPU
    style N21 fill:#fff3a0,color:#000
```

## Edge connector

🟦 signal · 🟧 supply / zero · ⬛ not connected

▽1 = measuring zero, ▽2 = supply zero (Philips numbering). "▽2 via ▽4" means the card's own zero ▽4, which N1 joins to ▽2. See [Measuring zero and supply zero](../../../Deepdive/Overview/README.md#measuring-zero-and-supply-zero).

| Pin | Name | I/O | Description | Connected to | Testpoint |
| -: | - | :-: | - | - | - |
| 1 | 🟧 **Supply zero** |  | ▽2 via ▽4 | Mainboard |  |
| 2 | 🟧 **-5V** |  | Supply | Mainboard |  |
| 3 | 🟧 **-15V** |  | Supply | Mainboard |  |
| 4 | 🟧 **+15V** |  | Supply | Mainboard |  |
| 5 | 🟧 **+5V** |  | Supply | Mainboard |  |
| 6 | 🟧 **Measuring zero** |  | ▽1 via ▽3 | Mainboard | TP2103 |
| 7 | 🟦 **+2VRef** | O | 2V Reference | Mainboard | TP2101 |
| 8 | 🟧 **Measuring zero** |  | ▽1 via ▽3 | Mainboard |  |
| 9 | 🟦 **INPUT** | I | Conditioned input-signal (inverted) | Mainboard | TP2108 |
| 10 | 🟧 **Measuring zero** |  | ▽1 via ▽3 | Mainboard |  |
| 11 | 🟦 **DN-** | I | RampDown phase, for -pol input signals | ADC Control |  |
| 12 | 🟦 **AZ** | I | AutoZero active | ADC Control |  |
| 13 | 🟦 **DN+** | I | RampDown phase, for +pol input signals | ADC Control |  |
| 14 | 🟦 **UP** | I | RampUp phase, select input | ADC Control |  |
| 15 | ⬛ - |  | Not connected |  |  |
| 16 | ⬛ - |  | Not connected |  |  |
| 17 | ⬛ - |  | Not connected |  |  |
| 18 | 🟧 **Supply zero** |  | ▽2 via ▽4 | Mainboard |  |
| 19 | 🟦 **COMP** | O | COMParator output (zero-crossing detector), 0/-5 V | ADC Control | TP2109 |

## Testing
- [Test N21](../../../Deepdive/cAL28/TestN21.md) (cAL28): noise, fixed error, references and auto-zero

---
<!-- menu: made by a script, do not edit -->
**N21:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
