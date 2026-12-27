# HF Unit (Expansionboard N26)
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · **N26** · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N26:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

This expansion board, together with the HF probe PM9211, measures high-frequency AC voltages (function Vhf). It is an option.

## Functions
- Making a 100 kHz carrier with an adjustable level
- Balancing that carrier against the HF signal, using N22 as an integrator
- Handing the carrier to N24/N25, which measure its RMS value
- Switching the probe lines with relays

## Signal flow
N26 runs a control loop through the HF probe, with N22 as integrator. Its 100 kHz carrier goes to the AC amplifier N24 and on to the RMS converter. All its signals go through its socket X26 on the motherboard; the probe plugs into socket X1.

```mermaid
flowchart LR
    PROBE(["HF probe"])
    subgraph N26["Expansionboard N26"]
        HF["HF Unit"]
    end
    N22["N22<br/>DC Amplifier"]
    subgraph N1["Motherboard"]
        EXP["Port expander<br/>D1702"]
        NET["N24 input network<br/>(via V1401)"]
        DH["Data hold<br/>V1805"]
        X1["Probe socket X1"]
        X22["Socket X22"]
        X26["Socket X26"]
    end
    PROBE <-. "from probe: +VDC, -VDC<br/>to probe: HF B (100 kHz)" .-> X1
    X1 <-. "to N26: +VDC, -VDC<br/>from N26: HF B (100 kHz)" .-> X26
    X26 <-. "to N26: +VDC, -VDC, DC AMPL OUTPUT, /SUM_ZERO, /VHF, /INTEGRATE<br/>from N26: HF B, DC AMPL INPUT, HF A<br/>Data hold (J)" .-> HF
    X26 <-. "to N22: DC AMPL INPUT<br/>from N22: DC AMPL OUTPUT" .-> X22
    X22 <-. "to N22: DC AMPL INPUT<br/>from N22: DC AMPL OUTPUT" .-> N22
    X26 -. "HF A" .-> NET
    EXP -. "/SUM_ZERO, /VHF, /INTEGRATE" .-> X26
    X26 -. "Data hold (J)" .- DH
    style N26 fill:#fff3a0,color:#000
```

## Edge connector

🟦 signal · 🟧 supply / zero · ⬛ not connected

▽1 = measuring zero, ▽2 = supply zero (Philips numbering). "▽2 via ▽4" means the card's own zero ▽4, which N1 joins to ▽2. See [Measuring zero and supply zero](../../../Deepdive/Overview/README.md#measuring-zero-and-supply-zero).

| Pin | Name | I/O | Description | Connected to | Testpoint |
| -: | - | :-: | - | - | - |
| 1 | 🟧 **Supply zero** |  | ▽2 via ▽5 | Mainboard |  |
| 2 | ⬛ - |  | Not connected |  |  |
| 3 | 🟧 **-15V** |  | Supply | Mainboard |  |
| 4 | 🟧 **+15V** |  | Supply | Mainboard |  |
| 5 | ⬛ - |  | Not connected |  |  |
| 6 | 🟦 **/INTEGRATE** | I | Relays K2604 + K2605 | CPU (D1702) | TP2607 |
| 7 | 🟦 **/VHF** | I | Relays K2602 + K2603 | CPU (D1702) | TP2606 |
| 8 | ⬛ - |  | Not connected |  |  |
| 9 | 🟦 **/SUM_ZERO** | I | Relay K2601 | CPU (D1702) | TP2605 |
| 10 | 🟦 **DC AMPL INPUT** | O | To the input of N22 | N22 (HI) |  |
| 11 | 🟦 **DC AMPL OUTPUT** | I | From the output of N22 | N22 (HIOUT1) |  |
| 12 | 🟦 **HF A** | O | 100 kHz sinewave, only in Vhf (K2603) | N24 input network (K1610/R1614 junction) |  |
| 13 | 🟦 **HF B** | O | 100 kHz sinewave | Probe socket (pin 2); in Ω4W/°C also the Pt100 current from N23 (K1301) |  |
| 14 | 🟦 **Data hold (J)** | I/O | Data hold line J of the probe | Probe socket; DATA HOLD FET V1805 |  |
| 15 | 🟦 **-VDC** | I | Rectified signal from the probe | Probe socket |  |
| 16 | 🟦 **+VDC** | I | Rectified signal from the probe | Probe socket |  |
| 17 | 🟧 **0V probe** |  | Probe zero | Probe socket |  |
| 18 | 🟧 **Measuring zero** |  | ▽1 via ▽3 | Mainboard | TP2604 |
| 19 | 🟧 **Supply zero** |  | ▽2 via ▽4 (relay) | Mainboard |  |

> [!NOTE]
> The edge connector is called K1 in the KiCad schematic, X2601 on the mainboard.

## Testing
There is no test for the card itself.

- [Test 4](../../CustomFirmware/dIAG28/Test04.md) (dIAG28): only the relay lines to the card

---
<!-- menu: made by a script, do not edit -->
**N26:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
