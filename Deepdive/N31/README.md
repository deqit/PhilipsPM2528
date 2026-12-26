# Analog Output (Expansionboard N31)
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; N31 › **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)

This expansion board turns the displayed reading into a DC voltage, for example to drive a chart recorder.

## Functions
- Receiving the reading from the CPU over the serial **DLEN1** bus
- Selecting which digits of the reading go to the output (DIGIT SELECT switch)
- Converting these digits into a voltage with a PWM DAC
- Filtering and buffering the result to the **HI**/**LO** output

The board sits on the outguard side: it gets its data, clock and supply through the galvanic separation (N30). Its logic runs between outguard zero (logic 0) and +5 V outguard (logic 1), not between -5 V and 0 V like the inguard cards (see [Outguard zero](../Overview/README.md#outguard-zero)).

## Signal flow
N31 receives the reading from the CPU through the galvanic separation N30 and turns it into a voltage on the back panel. N30 and N31 each sit in their own socket on the motherboard, which carries the signals between them and the output to the back-panel connector.

```mermaid
flowchart LR
    subgraph N1["Motherboard"]
        CPU["CPU (8035)"]
        X30["Socket X30"]
        X31["Socket X31"]
        X1003["Connector X1003"]
    end
    N30["N30<br/>Galvanic Separation"]
    subgraph N31["Expansionboard N31"]
        AO["Analog Output"]
    end
    OUT(["Back panel<br/>HI, LO"])
    CPU -. "bus" .-> X30
    X30 <-. "to N30: bus<br/>from N30: DA0, CLOCK, DLEN1" .-> N30
    X30 -. "DA0, CLOCK, DLEN1" .-> X31
    X31 <-. "to N31: DA0, CLOCK, DLEN1<br/>from N31: HI, LO" .-> AO
    X31 -. "HI, LO" .-> X1003
    X1003 -. "HI, LO" .-> OUT
    style N31 fill:#fff3a0,color:#000
```

## Edge connector

🟦 signal · 🟧 supply / zero · ⬛ not connected

| Pin | Name | I/O | Description | Connected to | Testpoint |
| -: | - | :-: | - | - | - |
| 1 | 🟧 **Outguard zero** |  | GNDOG | Mainboard | TP3101 |
| 2 | ⬛ - |  | Not connected |  |  |
| 3 | ⬛ - |  | Not connected |  |  |
| 4 | ⬛ - |  | Not connected |  |  |
| 5 | 🟧 **+5V** |  | Outguard supply | Mainboard |  |
| 6 | ⬛ - |  | Not connected |  |  |
| 7 | ⬛ - |  | Not connected |  |  |
| 8 | ⬛ - |  | Not connected |  |  |
| 9 | ⬛ - |  | Not connected |  |  |
| 10 | ⬛ - |  | Not connected |  |  |
| 11 | ⬛ - |  | Not connected |  |  |
| 12 | ⬛ - |  | Not connected |  |  |
| 13 | ⬛ - |  | Not connected |  |  |
| 14 | 🟦 **LO** | O | Output ground (= outguard 0 V) | Back panel | TP3101 |
| 15 | 🟦 **HI** | O | Analog output, 0 to about 1 V | Back panel | TP3102 |
| 16 | ⬛ - |  | Not connected |  |  |
| 17 | 🟦 **DLEN1** | I | Data enable: high while the CPU shifts the reading out | CPU (via N30) |  |
| 18 | 🟦 **DA0** | I | Serial data, LSB first | CPU (via N30) |  |
| 19 | 🟦 **CLOCK** | I | Serial clock, 24 pulses per transfer | CPU (via N30) |  |

_N31 has no relays. Its PWM switch is described on the Schematics page._

## Testing
- [Test 10](../dIAG28/Test10.md) (dIAG28): the output voltage, the receiver and the counters
- [DSView decoder PM2528 N31](../Tools/DSView.md#pm2528-n31): the reading and the output voltage decoded from the CPU bus, also without the card

---
N31 › **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)
