# DC Amplifier (Expansionboard N22)
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · **N22** · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N22:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

This expansion board is the high-impedance input amplifier for DC voltage, resistance and current. It sits between the input relays and the ADC.

## Functions
- Buffering the input signal with a very high input impedance
- Amplifying it ×1 or ×10, depending on the range
- Keeping the offset at µV level with a chopper-stabilised second channel
- Protecting itself against overvoltage with clamp diodes

## Signal flow
N22 sits between the input relays and the ADC. The CPU sets its gain; in Vhf, N26 borrows it as an integrator. All its signals go through its socket X22 on the motherboard.

```mermaid
flowchart LR
    subgraph N1["Motherboard"]
        RIN["Input relays<br/>K1202-K1204, K1307, K1605"]
        ROUT["Relays K1306,<br/>K1606-K1610"]
        MUX["ADC input mux<br/>D1101"]
        EXP["Port expander<br/>D1701"]
        ZERO(["Input socket '0'"])
        X22["Socket X22"]
        X23["Socket X23"]
        X26["Socket X26"]
    end
    subgraph N22["Expansionboard N22"]
        DCA["DC Amplifier"]
    end
    N23["N23<br/>Current Source"]
    N26["N26<br/>HF Unit"]
    RIN -. "HI" .-> X22
    EXP -. "/GAIN_X1" .-> X22
    X22 -. "HIOUT1" .-> ROUT
    X22 -. "HIOUT2 (DC_OUT)" .-> MUX
    X22 -. "LO" .-> ZERO
    X22 <-. "to N22: HI, /GAIN_X1<br/>from N22: HIOUT1, HIOUT2, LO" .-> DCA
    X22 -. "HIOUT2 (filter)" .-> X23
    X23 -. "HIOUT2 (filter)" .-> N23
    X26 <-. "to N22: DC AMPL INPUT (HI)<br/>from N22: HIOUT1" .-> X22
    N26 <-. "from N26: DC AMPL INPUT (HI)<br/>to N26: HIOUT1" .-> X26
    style N22 fill:#fff3a0,color:#000
```

## Edge connector

🟦 signal · 🟧 supply / zero · ⬛ not connected

▽1 = measuring zero, ▽2 = supply zero (Philips numbering). "▽2 via ▽4" means the card's own zero ▽4, which N1 joins to ▽2. See [Measuring zero and supply zero](../../Instrument/Zeros.md#measuring-zero-and-supply-zero).

| Pin | Name | I/O | Description | Connected to | Testpoint |
| -: | - | :-: | - | - | - |
| 1 | 🟧 **Supply zero** |  | ▽2 via ▽5 | Motherboard |  |
| 2 | ⬛ - |  | Not connected |  |  |
| 3 | 🟧 **-15V** |  | Supply | Motherboard |  |
| 4 | 🟧 **+15V** |  | Supply | Motherboard |  |
| 5 | ⬛ - |  | Not connected |  |  |
| 6 | ⬛ - |  | Not connected |  |  |
| 7 | 🟧 **Measuring zero** |  | ▽1 via ▽4 | Motherboard | TP2205 |
| 8 | 🟦 **LO** | O | Feedback divider foot, wired to the '0' input socket | Input socket '0' |  |
| 9 | 🟧 **Measuring zero** |  | ▽1 via ▽3 | Motherboard |  |
| 10 | 🟦 **HI** | I | Signal to amplify | Input relays (K1202-K1204, K1307), N26 |  |
| 11 | 🟧 **Measuring zero** |  | ▽1 via ▽6 | Motherboard |  |
| 12 | ⬛ - |  | Not connected |  |  |
| 13 | ⬛ - |  | Not connected |  |  |
| 14 | 🟦 **HIOUT1** | O | Amplifier output | Relays K1306, K1606-K1610, N26 | TP2204 |
| 15 | 🟦 **HIOUT2** | O | Amplifier output through R2235 (100 Ω) | ADC input selector (DC_OUT) |  |
| 16 | ⬛ - |  | Not connected |  |  |
| 17 | ⬛ - |  | Not connected |  |  |
| 18 | 🟦 **/GAIN_X1** | I | Drives the gain relays K2201/K2202 (energised = ×1) | CPU (port expander D1701) |  |
| 19 | 🟧 **Supply zero** |  | ▽2 via ▽7 | Motherboard |  |

## Testing
- [Test N22](../../CustomFirmware/cAL28/TestN22.md) (cAL28): zero and gain
- [Relay test](../../CustomFirmware/cAL28/TestRelays.md) (cAL28): K2201 and K2202

---
<!-- menu: made by a script, do not edit -->
**N22:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
