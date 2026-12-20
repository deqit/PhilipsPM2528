# IEC-Bus Interface (Expansionboard N32)
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; N32 › **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)

This expansion board connects the PM2528 to the IEC bus (IEC 625, the European version of IEEE-488/GPIB). A controller on the bus can set the function and range, start a measurement and read the result. The board does the bus protocol in hardware with the Philips HEF4738V; the CPU only exchanges short serial words with it. Philips sold it as option PM9291, together with the galvanic separation N30.

## Functions
- Receiving data and control bits from the CPU over the serial bus (**DA0**, **CLOCK**, **DLEN3**) in an SAA1060 latch
- Returning the bus status and a received character to the CPU over **DA1** (**DLEN2**), through two HEF4021 shift registers
- The IEC bus protocol in the HEF4738V: handshakes, addressing, talker and listener, serial poll, remote/local, device clear and device trigger
- Driving and receiving the bus lines with four MC3441 bus transceivers
- Reading the address and talk-only switches on the back panel, through two HEF4014 shift registers
- An interrupt to the CPU when something happens on the bus (**REM_Start**)
- Its own clock oscillator and power-on reset for the HEF4738V

The board sits on the outguard side: its data, clock and supply come through the galvanic separation (N30), so the IEC bus floats with the outguard ground, not with the input terminals. Its logic runs between outguard zero (logic 0) and +5 V outguard (logic 1), not between -5 V and 0 V like the inguard cards (see [Outguard zero](../Overview/README.md#outguard-zero)).

## Signal flow
N32 talks to the CPU through N30 and to the controller over the IEC bus. The interrupt takes its own route back to the CPU. Its flat cable goes to header X1901 on the motherboard, which is wired to the N30 socket X30 and to the optocoupler B1801.

```mermaid
flowchart LR
    subgraph N1["Motherboard"]
        CPU["CPU (8035)"]
        B1801["Optocoupler B1801<br/>(shared with EXT START)"]
        X30["Socket X30"]
        X1901["Header X1901"]
    end
    N30["N30<br/>Galvanic Separation"]
    subgraph N32["Expansionboard N32"]
        IEC["IEC Interface"]
    end
    BUS(["IEC bus<br/>controller and other devices"])
    CPU -. "bus" .-> X30
    X30 <-. "to N30: bus, DA1<br/>from N30: DA0, CLOCK, DLEN2, DLEN3" .-> N30
    X30 <-. "to N32: DA0, CLOCK, DLEN2, DLEN3<br/>from N32: DA1" .-> X1901
    X1901 <-. "flat cable<br/>to N32: DA0, CLOCK, DLEN2, DLEN3<br/>from N32: DA1, REM_Start" .-> IEC
    X1901 -. "REM_Start" .-> B1801
    B1801 -. "/INT0" .-> CPU
    IEC <-. "both ways: DIO1-8, DAV, NRFD, NDAC, EOI<br/>to the bus: SRQ<br/>from the bus: ATN, IFC, REN" .-> BUS
    style N32 fill:#fff3a0,color:#000
```

## Connectors
N32 has no edge connector. It's connected by a 10-way flat cable (X3202), and the IEC bus socket (X3201) is mounted on the board itself.

🟦 signal · 🟧 supply / zero · ⬛ not connected

### X3202: flat cable to the motherboard (X1901)
The flat cable goes to X1901 on the motherboard, which is wired to the option bus of the N30 socket. The BCD board N34 uses the same cable and pin numbering; the two boards are alternatives: PM9291 (IEC) or PM9292 (BCD).

| Pin | Name | I/O | Description | Connected to |
| -: | - | :-: | - | - |
| 1 | 🟦 **DA1** | O | Serial data to the CPU: status and received character | N30 (via X1901) |
| 2 | 🟦 **DLEN3** | I | Selects the SAA1060 D3208 (CPU to board) | N30 (via X1901) |
| 3 | 🟦 **DA0** | I | Serial data from the CPU | N30 (via X1901) |
| 4 | 🟦 **DLEN2** | I | Loads the status registers D3206/D3207 (board to CPU) | N30 (via X1901) |
| 5 | 🟦 **CLOCK** | I | Serial clock | N30 (via X1901) |
| 6 | ⬛ - |  | Not connected |  |
| 7 | ⬛ - |  | Not connected |  |
| 8 | 🟦 **REM_Start** | O | Interrupt request: drives the LED of optocoupler B1801 (STDO in the Philips drawings) | Mainboard: B1801 pin 1 (shared with EXT START) |
| 9 | 🟧 **Outguard zero** |  | GNDOG | Mainboard |
| 10 | 🟧 **+5V** |  | Outguard supply (+5VOG) | Mainboard |

### X3201: IEC bus socket
25-way D-sub with the IEC 625 pin layout, which differs from the 24-way IEEE-488 connector. The bus uses negative logic: a low line is a true signal. The pin numbers come from the Philips drawing.

| Pin | Name | I/O | Description | Transceiver |
| -: | - | :-: | - | - |
| 1-4 | 🟦 **DIO1-DIO4** | I/O | Data lines 1-4 | D3201 |
| 14-17 | 🟦 **DIO5-DIO8** | I/O | Data lines 5-8 (DIO8 only sent) | D3203 |
| 5 | 🟦 **REN** | I | Remote enable | D3204 |
| 6 | 🟦 **EOI** | I/O | End or identify: marks the last byte | D3202 |
| 7 | 🟦 **DAV** | I/O | Data valid (handshake) | D3202 |
| 8 | 🟦 **NRFD** | I/O | Not ready for data (handshake) | D3202 |
| 9 | 🟦 **NDAC** | I/O | No data accepted (handshake) | D3202 |
| 10 | 🟦 **IFC** | I | Interface clear | D3204 |
| 11 | 🟦 **SRQ** | O | Service request | D3204 |
| 12 | 🟦 **ATN** | I | Attention: the bytes on DIO are commands | D3204 |
| 13 | 🟧 **Shield** |  | Cable shield |  |
| 18-25 | 🟧 **Logic ground** |  | Outguard zero |  |

> [!NOTE]
> The Philips parts list has no number for the flat cable connector; I call it X3202. The IEC bus socket is X3201, as in the list.
> One Philips page shows this line (STDO there) on X1901 pin 7 instead of 8; the N32 drawing and my motherboard sheet use pin 8.

## Back panel switches
One 7-way DIP switch at the back (S3201) sets the bus address (switches 1-5: A5-A1, 0 to 31), talk-only (switch 6, TON: the meter sends its readings without a controller) and SRQ off (switch 7: blocks service requests). The HEF4738V reads them all the time, so a change takes effect at once. The firmware can't read them.

## More about this board
- [Operation](Operation.md): the address loop, a command from the controller, a reading to the controller, interrupts
- [Schematics](Schematics.md): the full schematic, local signals and a description of each section
- [PCB](PCB.md): the board layout and a 3D view (tracks not drawn)
- [Firmware: IEC](../Firmware/IEC.md): the commands, the output format and the serial words from the CPU's side

_N32 has no relays or analog switches._

---
N32 › **Overview** · [Operation](Operation.md) · [Schematics](Schematics.md) · [PCB](PCB.md)
