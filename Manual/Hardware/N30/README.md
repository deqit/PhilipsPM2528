# Galvanic Separation (Expansionboard N30)
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · **N30** · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N30:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->

This expansion board connects the CPU to the option boards on the "outguard" side: the IEC (GPIB) interface [N32](../N32/README.md) or the BCD output [N34](../N34/README.md), and the analog output [N31](../N31/README.md). The measuring circuit floats with the input terminals, so these connections have to be isolated. N30 does that with optocouplers.

## Functions
- Turning CPU bus writes and reads into a serial interface (**DA0**, **CLOCK**)
- Selecting one of three serial devices (**DLEN1**, **DLEN2**, **DLEN3**)
- Isolating all lines with optocouplers (CNX35)
- Reading back the serial data from the option boards (**DA1**)
- Reading an option strap

## Signal flow
N30 sits on the CPU bus on one side and drives the isolated option boards on the other. All its signals go through its socket X30 on the motherboard: N31 has its own socket X31, N32 or N34 is connected by a flat cable to header X1901.

```mermaid
flowchart LR
    subgraph N1["Motherboard"]
        CPU["CPU (8035)"]
        X30["Socket X30"]
        X31["Socket X31"]
        X1901["Header X1901"]
    end
    subgraph N30["Expansionboard N30"]
        GS["Galvanic Separation"]
    end
    subgraph OG["Outguard (isolated)"]
        N31["N31<br/>Analog Output"]
        N32["N32<br/>IEC Interface"]
        N34["N34<br/>BCD Output"]
    end
    CPU <-. "both ways: D6, D7<br/>to N30: A3, A4, /WR, READ" .-> X30
    X30 <-. "both ways: D6, D7<br/>to N30: A3, A4, /WR, READ, DA1<br/>from N30: DA0, CLOCK, DLEN1, DLEN2, DLEN3" .-> GS
    X30 -. "DA0, CLOCK, DLEN1" .-> X31
    X31 -. "DA0, CLOCK, DLEN1" .-> N31
    X30 <-. "to N32/N34: DA0, CLOCK, DLEN2, DLEN3<br/>from N32/N34: DA1" .-> X1901
    X1901 <-. "flat cable<br/>to N32: DA0, CLOCK, DLEN2, DLEN3<br/>from N32: DA1" .-> N32
    X1901 <-. "flat cable<br/>to N34: DA0, CLOCK, DLEN2, DLEN3<br/>from N34: DA1" .-> N34
    style N30 fill:#fff3a0,color:#000
```

## Edge connector

🟦 signal · 🟧 supply / zero · ⬛ not connected

▽1 = measuring zero, ▽2 = supply zero (Philips numbering). "▽2 via ▽4" means the card's own zero ▽4, which N1 joins to ▽2. See [Measuring zero and supply zero](../../../Deepdive/Overview/README.md#measuring-zero-and-supply-zero).

| Pin | Name | I/O | Description | Connected to | Testpoint |
| -: | - | :-: | - | - | - |
| 1 | 🟦 **DA0** | O | Serial data to the option boards (outguard) | N31; N32 or N34 via X1901 |  |
| 2 | 🟦 **DA1** | I | Serial data from the option boards (outguard) | N32 or N34 via X1901 |  |
| 3 | 🟦 **CLOCK** | O | Serial clock (outguard) | N31; N32 or N34 via X1901 |  |
| 4 | 🟦 **DLEN3** | O | Device select 3 (outguard) | N32 or N34 via X1901 |  |
| 5 | 🟦 **DLEN2** | O | Device select 2 (outguard) | N32 or N34 via X1901 |  |
| 6 | 🟦 **DLEN1** | O | Device select 1 (outguard) | N31 |  |
| 7 | 🟧 **+5V outguard** |  | Outguard supply | Mainboard |  |
| 8 | 🟧 **Outguard zero** |  | GNDOG | Mainboard |  |
| 9 | ⬛ - |  | Not connected |  |  |
| 10 | ⬛ - |  | Not connected |  |  |
| 11 | 🟧 **Supply zero** |  | ▽2 | Mainboard |  |
| 12 | 🟧 **-5V** |  | Supply | Mainboard |  |
| 13 | ⬛ - |  | Not connected |  |  |
| 14 | 🟦 **D7** | I/O | CPU data bus bit 7 | CPU |  |
| 15 | 🟦 **/WR** | I | CPU write strobe | CPU |  |
| 16 | 🟦 **D6** | I/O | CPU data bus bit 6 | CPU |  |
| 17 | 🟦 **A4** | I | CPU address bit 4 | CPU |  |
| 18 | 🟦 **READ** | I | I/O read strobe (IORD) | Mainboard |  |
| 19 | 🟦 **A3** | I | CPU address bit 3 | CPU |  |

> [!NOTE]
> The Philips drawing shows **DA0** and **DA1** both on pin 2; this is still to be verified on a card.

_N30 has no relays or analog switches._

## Testing
- [Test 7](../../CustomFirmware/dIAG28/Test07.md) (dIAG28): the serial lines, the optocouplers and the option strap
- [DSView decoder PM2528 N30](../../../Deepdive/Tools/DSView.md#pm2528-n30): the serial lines decoded from the CPU bus, also without the card

---
<!-- menu: made by a script, do not edit -->
**N30:** **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->
