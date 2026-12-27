# IEC-Bus Interface (Expansionboard N32) · Operation
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [**N32**](README.md) · [N34](../N34/README.md)<br>
**N32:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The reference unit doesn't have this board. The description below is based on the schematics, the data sheets, the firmware and the programming manual. The firmware side is on the [Firmware: IEC](../../PhilipsFirmware/IEC.md) page.

## Block diagram
```mermaid
flowchart LR
    N30["N30<br/>Galvanic separation"] -- "DLEN3, DA0, CLOCK" --> D3208["SAA1060 D3208<br/>data + control"]
    D3208 -- "DIO1-7 out" --> DRV["Transceivers<br/>MC3441 x4"]
    D3208 -- "rsv, nba, rdy, ENDS" --> HEF["HEF4738V<br/>IEC interface"]
    SW["Address switches<br/>D3209, D3210"] -- "Isr" --> HEF
    OSC["Oscillator<br/>D3216"] -- "CP" --> HEF
    OSC --> SW
    HEF <-- "handshake,<br/>ATN, IFC, REN, SRQ" --> DRV
    DRV <--> BUS(["IEC bus"])
    DRV -- "DIO1-7 in" --> D3206["HEF4021 D3206<br/>received byte"]
    HEF -- "dvd, TACS, SP, LOC, TRG" --> D3207["HEF4021 D3207<br/>status"]
    D3207 -- "DA1" --> N30
    D3206 --> D3207
    HEF --> INT["Interrupt logic<br/>D3212-D3215"] -- "REM_Start" --> B1801(["B1801 on N1<br/>→ /INT0"])
```

## How it works
### The HEF4738V
The HEF4738V holds the complete interface logic of an IEC/IEEE device: source and acceptor handshake, talker (with serial poll and talk-only), listener, service request, remote/local, parallel poll, device clear and device trigger. It decodes the addresses and commands on the bus by itself, so the CPU only sees the data bytes and the state of the interface.

The bus lines reach it through the MC3441 transceivers, which invert: the chip's bus inputs (/IDIO1-7, /IDAV, /IATN, ...) are active low. Data bytes going out don't pass through the HEF4738V: they go straight from the SAA1060 to the DIO drivers, and the chip only runs the handshake for them.

### The address loop
The HEF4738V has no pins for the address. It reads its settings serially on Isr, from an external parallel-in, serial-out shift register, all the time:
- D3216 (three inverters with R3204 and C3203) is a free-running oscillator of roughly 1.4 MHz. It clocks the HEF4738V (CP) and the shift registers D3209 and D3210. The data sheet allows up to 2 MHz.
- When Ored is high, D3209 and D3210 (HEF4014B, 16 stages in a row) load their inputs. When it's low, they shift them out of D3210 into Isr.
- The order on Isr is A1, A2, A3, A4, A5, ton, lon, lt, rsv, rtl, ist (the data sheet lists them the other way round, in the order they end up in the chip).

| Register input | Signal | Source |
| - | - | - |
| D3210 D7-D3 | A1-A5 | Address switches, 10k pull-downs (R3212) |
| D3210 D2 | ton | Talk-only switch |
| D3210 D1 | lon | Tied low: no listen-only |
| D3210 D0 | lt | Tied high: talker and listener exclude each other |
| D3209 D7 | rsv | rsv' from D3208, grounded by the SRQ off switch (S3201, seventh switch) |
| D3209 D6 | rtl | Tied low |
| D3209 D5 | ist | Tied low |
| D3209 D4-D0 | - | Tied low, unused stages |

So the address and TON always come from the back panel, and the CPU requests service by setting rsv in its control word.

### Power-on reset
The HEF4738V is reset by a high pulse on Ipon. C3202 charges through R3203 after power-up; until it's above the threshold, the output of inverter D3216A stays high. With 10k and 10 µF that's about 100 ms. V3201 (OA95) empties C3202 quickly when the supply drops. When the inverter output goes low, D3211B (with R3216 and C3220) makes a pulse of about 7 µs from it, roughly 10 oscillator clocks. That pulse is Ipon, and through D3213C it also resets latch 2 in D3212.

### Interrupts
The interrupt doesn't pass through N30. INT (from the latches in D3212) switches on V3202 (BC559B), which drives **REM_Start** into the optocoupler B1801 on the motherboard, the same one the EXT START input uses. B1801 sets **/INT0** on the CPU. The interrupt handler reads the status and clears the latch with `clear sense`. See [Firmware: Interrupts](../../PhilipsFirmware/Interrupts.md#iec-board-events).

### Serial poll
When the meter has set rsv, the HEF4738V pulls **SRQ**. The controller then polls: the chip reports SP (serial poll active) and TACS together, and the CPU answers with the status byte, using the same talker handshake.

## A command from the controller
This is the listener side, for example when the controller sends `F00`:
1. The controller sends the meter's listen address with **ATN** true. The HEF4738V recognises its address and becomes listener.
2. A data byte arrives with the **DAV** handshake. The HEF4738V holds **NDAC** and sets **dvd** (data valid) high.
3. dvd sets the interrupt latch in D3212; V3202 drives **REM_Start** and the CPU is interrupted through B1801.
4. The CPU pulses **DLEN2**: D3207 and D3206 load the status and the byte, and the CPU clocks them out on **DA1** (16 bits, status first).
5. The CPU takes the byte and accepts it: it sets **/rdy** high in its control word (**DLEN3**). The HEF4738V completes the handshake.
6. When dvd falls, the CPU sets /rdy low again for the next byte.

## A reading to the controller
This is the talker side, after the controller has sent the meter's talk address:
1. The HEF4738V sets **TACS** (talker active). That reaches the CPU in the status, and through D3213/D3216 it enables the DIO drivers (DBOE).
2. For each character the CPU puts the byte on D3208 Q1-Q8 and pulls **/nba** (new byte available) low.
3. The HEF4738V runs the source handshake on **DAV**, **NRFD** and **NDAC**. When the byte has been taken, the HS latch in D3212 is set (by **O/DAV**).
4. The CPU sees HS, releases /nba (which clears HS) and sends the next character.
5. With the last character (ETX) the CPU also sets **ENDS**, so it goes out with **EOI**.

## Status and control words
The CPU writes an 18-bit word to the SAA1060 D3208 (**DLEN3**) and reads 16 bits from the HEF4021 registers (**DLEN2**). Byte 1 of the write word goes to DIO1-8 (Q8 to DIO8); byte 2 holds the control lines. Each SAA1060 output follows its data bit (open collector with a 10k pull-up), so a 1 is high.

| Byte 2 | SAA1060 output | Signal | Goes to |
| - | - | - | - |
| `....:...1` | Q9 | `rsv'` | D3209 (rsv, via the address loop); SRQ off grounds it |
| `....:..1.` | Q10 | `/nba` | HEF4738V /Inba; resets HS |
| `....:.1..` | Q11 | `/rdy` | HEF4738V /Irdy |
| `....:1...` | Q12 | `ENDS` | EOI driver |
| `...1:....` | Q13 | `clear sense` | Resets the interrupt latch (D3212) |
| `..1.:....` | Q14 | `TE` | Not used by the firmware, only by [test 11](../../CustomFirmware/dIAG28/Test11.md) |
| `.1..:....` | Q15 | `clear trigger` | Resets the trigger latch (D3212) |
| `1...:....` | Q16 | `atn` | Not used by the firmware, only by [test 11](../../CustomFirmware/dIAG28/Test11.md) |

The status register D3207 is clocked out first, MSB first:

| Status | D3207 input | Signal | Meaning |
| - | - | - | - |
| `1...:....` | P7 | `HS` | Byte taken by the bus (talker handshake) |
| `.1..:....` | P6 | `ENDR` | EOI received (10k pull-up R3208) |
| `..1.:....` | P5 | `TACS` | Talker active |
| `...1:....` | P4 | `SP` | Serial poll active |
| `....:1...` | P3 | `ATNR` | ATN received (10k pull-up R3209) |
| `....:.1..` | P2 | `LOC` | 1 = local, 0 = remote |
| `....:..1.` | P1 | `TRG` | Device trigger (GET) received, latched |
| `....:...1` | P0 | `dvd` | Received byte waiting |

D3206 follows with the received byte: its top input is tied to +5 V and the others take DIO7-DIO1 from the receivers. DIO8 has no receiver, which is why the firmware masks the byte to 7 bits.

> [!NOTE]
> Open points:
> - The NOR latch D3214 (with **DLEN2** and **REM_Start**) gates **DA1**. It probably lets the CPU tell a back panel start (EXT START) from a board event.
> - D3208 pin 13 (Q8) drives DIO8, and rtl in the address loop is tied low. To be checked on a real board.
> - The order of the address switches (A1 first on Isr) is probably reversed in the KiCad schematic: the signatures Philips printed only fit with A5 first, as in the data sheet. See [Test 11](../../CustomFirmware/dIAG28/Test11.md#the-address-switches-with-an-analyser). To be checked on a real board.

---
<!-- menu: made by a script, do not edit -->
**N32:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->
