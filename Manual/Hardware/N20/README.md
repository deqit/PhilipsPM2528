# ADC Control (Expansionboard N20)
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · **N20** · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N20:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->

This expansion board is the digital control of the dual-slope ADC. It sits between the CPU, the ADC Analog (N21) and the Counter on the mainboard.

## Functions
- Running the Ramp-Up and Ramp-Down phases of a conversion
- Switching the ADC Analog between input, reference and zero at the right clock pulse
- Resetting the Counter and gating its clock pulses
- Reporting the polarity, the overflows and the end of the conversion to the CPU

## Signal flow
N20 is the conductor of the ADC: it steers the ADC Analog (N21) and the counter, and reports to the CPU. All its signals go through its socket X20 on the motherboard; the ones for N21 continue through socket X21.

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
    style N20 fill:#fff3a0,color:#000
```

## Edge connector
🟦 signal · 🟧 supply / zero · ⬛ not connected

▽1 = measuring zero, ▽2 = supply zero (Philips numbering). "▽2 via ▽4" means the card's own zero ▽4, which N1 joins to ▽2. See [Measuring zero and supply zero](../../../Deepdive/Overview/README.md#measuring-zero-and-supply-zero).

| Pin | Name | I/O | Description | Connected to | Testpoint |
| -: | - | :-: | - | - | - |
| 1 | 🟧 **Supply zero** |  | ▽2, logic 1 | Mainboard | TP2013 |
| 2 | 🟧 **-5V** |  | Supply, logic 0 | Mainboard | TP2012 |
| 3 | 🟦 **RC** | O | Reset Counter | Counter | TP2003 |
| 4 | 🟦 **CPC** | O | ClockPulses for Counter | Counter | TP2011 |
| 5 | 🟦 **C20000** | I | Counter overflow (20.000 counts) | Counter |  |
| 6 | 🟦 **POL** | O | Polarity of the input | CPU |  |
| 7 | 🟦 **HSM** | I | High Speed Mode: RampUp of 40.000 counts instead of 200.000 | CPU |  |
| 8 | 🟦 **SRUP** | I | Start Ramp-Up | CPU |  |
| 9 | 🟦 **SAZ** | I | Set Auto Zero | CPU |  |
| 10 | ⬛ - |  | Not connected |  |  |
| 11 | 🟦 **DN-** | O | RampDown phase, for -pol input signals | ADC Analog | TP2010 |
| 12 | 🟦 **AZ** | O | AutoZero active (through R2003, 1 kΩ) | ADC Analog, CPU | TP2009 (before R2003) |
| 13 | 🟦 **DN+** | O | RampDown phase, for +pol input signals | ADC Analog | TP2008 |
| 14 | 🟦 **UP** | O | RampUp phase | ADC Analog | TP2007 |
| 15 | 🟦 **XC20** | O | Counter overflow (20.000 counts) during RampDown | CPU.T1 |  |
| 16 | 🟦 **CP** | I | Clock Pulses (2 MHz) | CPU.T0 | TP2001 |
| 17 | ⬛ - |  | Not connected |  |  |
| 18 | ⬛ - |  | Not connected |  |  |
| 19 | 🟦 **COMP** | I | COMParator output (sign of the integrator on N21) | ADC Analog | TP2006 |

The logic runs between -5 V (logic 0) and supply zero (logic 1), see [Logic levels](Schematics.md#logic-levels).

_N20 is pure CMOS logic: it has no relays or analog switches._

## Testing
- [Test N20](../../CustomFirmware/cAL28/TestN20.md) (cAL28): control signals, ramp-up time and counting, and a loop for the scope

---
<!-- menu: made by a script, do not edit -->
**N20:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->
