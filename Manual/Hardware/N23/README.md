# Current Source (Expansionboard N23)
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · **N23** · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N23:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

This expansion board delivers the measuring current for the resistance and temperature functions.

## Functions
- Making a precise current from the 2 V reference
- Selecting the current with relays (10 mA down to 10 µA)
- Making a weak source for the MΩ ranges
- Protecting itself against voltage on the Ω input

## Signal flow
N23 takes its reference from N21 and feeds the measuring current to the input relays. The CPU selects the range with seven relay lines. All its signals go through its socket X23 on the motherboard.

```mermaid
flowchart LR
    N21["N21<br/>ADC Analog"]
    N22["N22<br/>DC Amplifier"]
    subgraph N1["Motherboard"]
        EXP["Port expander<br/>D1701"]
        REL["Input relays<br/>K1301, K1302"]
        X21["Socket X21"]
        X22["Socket X22"]
        X23["Socket X23"]
    end
    subgraph N23["Expansionboard N23"]
        CS["Current Source"]
    end
    N21 -. "+2VRef" .-> X21
    X21 -. "+2VRef" .-> X23
    N22 -. "HIOUT2" .-> X22
    X22 -. "HIOUT2 (filter)" .-> X23
    EXP -. "/I_10mA … /DIV_1M" .-> X23
    X23 -. "Iout" .-> REL
    X23 <-. "to N23: +2VRef, /I_10mA … /DIV_1M, HIOUT2 (filter)<br/>from N23: Iout" .-> CS
    style N23 fill:#fff3a0,color:#000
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
| 5 | ⬛ - |  | Not connected |  |  |
| 6 | ⬛ - |  | Not connected |  |  |
| 7 | 🟧 **Supply zero** |  | ▽2 via ▽4 | Motherboard |  |
| 8 | 🟧 **Measuring zero** |  | ▽1, reference zero (to N21 pin 8) | Motherboard | TP2306 |
| 9 | 🟦 **+2VRef** | I | 2 V reference | N21 | TP2307 |
| 10 | 🟦 **/I_10mA** | I | Relay K2301 (200 Ω tap) | CPU (D1701) |  |
| 11 | 🟦 **/I_1mA** | I | Relay K2302 (2000 Ω tap) | CPU (D1701) |  |
| 12 | 🟦 **/I_100uA** | I | Relay K2303 (20 kΩ tap) | CPU (D1701) |  |
| 13 | 🟦 **/I_10uA** | I | Relay K2304 (200 kΩ tap) | CPU (D1701) |  |
| 14 | 🟦 **/OUT_DIRECT** | I | Relay K2305 (current source direct to the output) | CPU (D1701) |  |
| 15 | 🟦 **/MOHM** | I | Relay K2306 (MΩ ranges: shunt and divider) | CPU (D1701) |  |
| 16 | 🟦 **/DIV_1M** | I | Relay K2307 (1 MΩ divider in parallel) | CPU (D1701) |  |
| 17 | 🟦 **Filter** | I | Filter return: C2305 (1.33 nF) from the output node to the DC amplifier output (Fig 7.22: "FILTER N22/15") | N22 pin 15 (HIOUT2) |  |
| 18 | 🟧 **Measuring zero** |  | ▽1 | Motherboard | TP2302 |
| 19 | 🟦 **Iout** | O | Measuring current to the Ω input | Input relays K1301/K1302 | TP2308 |

## Testing
- [Test N23](../../CustomFirmware/cAL28/TestN23.md) (cAL28): the currents and the MΩ ranges
- [Relay test](../../CustomFirmware/cAL28/TestRelays.md) (cAL28): K2301 to K2307

---
<!-- menu: made by a script, do not edit -->
**N23:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
