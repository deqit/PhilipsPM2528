# Galvanic Separation (Expansionboard N30) · Operation
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; N30 › [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md)

> [!NOTE]
> I don't have this board. The description below is based on the schematics, the Philips documentation and the firmware.

## Block diagram
```mermaid
flowchart LR
    CPU(["CPU bus<br/>/WR, READ, A3, A4, D6, D7"]) --> DEC["Decoding + latches<br/>D3002, D3003, D3004"]
    DEC --> ONE["One-shot<br/>~15 µs"]
    DEC -- "DA0" --> OPTO["Optocouplers<br/>B3001-B3004"]
    ONE -- "CLOCK" --> OPTO
    DEC -- "select A0/A1" --> OPTO
    OPTO --> DLEN["Decoder D3007<br/>DLEN1-3"]
    OPTO --> OUT(["DA0, CLOCK<br/>(outguard)"])
    DLEN --> OUT2(["DLEN1 → N31<br/>DLEN2, DLEN3 → N32 or N34"])
    DA1(["DA1 (from N32 or N34)"]) --> B3005["Optocoupler B3005"] --> BUF["Bus buffer D3005"] --> CPU
```

## How it works
The CPU sees N30 as two I/O addresses:

| Address | Read | Write |
| - | - | - |
| 0x08 | D7 = DA1 (data from the option board), D6 = option strap | D7 = DA0 (data to the option board) |
| 0x10 | - | D7, D6 = device select |

| Value written to 0x10 | Selects |
| - | - |
| 0x00 | DLEN1 (N31 analog output) |
| 0x80 | DLEN2 (N32: board to CPU; N34: low digits) |
| 0x40 | DLEN3 (N32: CPU to board; N34: high digits and codes) |
| 0xC0 | none |

### A serial transfer
1. The CPU writes the device select to 0x10. D3004A/B latch D7 and D6, the optocouplers B3003/B3004 pass them to the outguard side, and the decoder D3007 (HEF4555) raises one DLEN line.
2. For each bit, the CPU writes the bit (D7) to 0x08, or reads 0x08. D3003A latches the data bit, which goes through B3001 to **DA0**.
3. Every access to 0x08, read or write, fires a one-shot of about 15 µs (D3003B with R3001/C3006). At its end, a **CLOCK** pulse goes through B3002 to the outguard side. So the data is stable before the clock edge.
4. On a read, the data from the option board (**DA1**) comes back through B3005, and the bus buffer D3005B puts it on D7.

### Option strap
The strap X3010 is read as D6 at address 0x08. One link has to be fitted, otherwise the input floats:
- X3010-X3011: D6 = 1, no effect.
- X3010-X3012: D6 = 0, the firmware forces High Speed Mode (HSM): it switches **HSM** on for every conversion.

The firmware reads the strap in the routine at ROM address 0x0a02.

## Testing
[Test 7](../dIAG28/Test07.md) of the dIAG28 Testrom checks this card. With a piece of wire it checks **DA0**, **DA1**, **DLEN1**-**DLEN3** and the speed of the optocouplers, and shows the result on the display. For the latches and the signals in between there are signatures.

---
N30 › [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md)
