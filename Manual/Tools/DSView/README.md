# Tools · DSView decoders
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [Risercard](../Risercard/README.md) · [Reed relay](../ReedRelay/README.md) · **DSView decoders**<br>
**DSView decoders:** **Overview** · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · [PM2528 SA](SA.md) · [Problems](Problems.md)
<!-- /menu -->

This chapter describes the DSView decoders that were made for the PM2528: how to install and connect them, and what they show. [DSView](../Equipment/Bench.md#dslogic-plus-and-dsview) is the program of the DreamSourceLab logic analysers.

There are two groups. **PM2528 SA** is a signature analyser for the dIAG28 Testrom. The others show what the CPU sends to the option boards behind the galvanic separation, and most of them work without those boards.

## Overview
| Decoder | Shows | Stacked on | Boards needed |
| - | - | - | - |
| [PM2528 SA](SA.md) | Signatures of the dIAG28 Testrom | - | - |
| [PM2528 N30](N30.md) | The serial lines that the galvanic separation [N30](../../Hardware/N30/README.md) makes of the CPU bus | - | None |
| [PM2528 N31](N31.md) | The reading and the output voltage of the analog output [N31](../../Hardware/N31/README.md) | PM2528 N30 | None |
| [PM2528 N32](N32.md) | The traffic with the IEC bus interface [N32](../../Hardware/N32/README.md) | PM2528 N30 | N30 and N32 |
| [PM2528 N34](N34.md) | The reading, the codes and **PRINT** of the BCD output [N34](../../Hardware/N34/README.md) | PM2528 N30 | None |

## How the decoders relate to the cards
PM2528 N30 takes the place of the card N30: it reads the CPU bus on socket X30 and works out the serial lines that the card would make. The stacked decoders use those lines, as N31, N32 and N34 would. So the cards themselves (dashed) aren't needed, except for PM2528 N32: the firmware only uses the IEC protocol when it finds N30 and N32 at start-up.

```mermaid
flowchart LR
    subgraph N1["Motherboard"]
        CPU["CPU (8035)"]
        X30["Socket X30"]
    end
    subgraph DSV["DSView: decoders"]
        D30["PM2528 N30"]
        D31["PM2528 N31"]
        D32["PM2528 N32"]
        D34["PM2528 N34"]
    end
    subgraph CARDS["Expansion cards (not fitted)"]
        N30["N30<br/>Galvanic Separation"]
        N31["N31<br/>Analog Output"]
        N32["N32<br/>IEC Interface"]
        N34["N34<br/>BCD Output"]
    end
    CPU -- "CPU bus" --> X30
    X30 -- "Risercard + analyser<br/>A3, A4, D6, D7, /WR, READ" --> D30
    D30 -- "DA0, CLOCK, DLEN1" --> D31
    D30 -- "DA0, CLOCK, DLEN2, DLEN3, DA1" --> D32
    D30 -- "DA0, CLOCK, DLEN2, DLEN3" --> D34
    X30 -.- N30
    N30 -.- N31
    N30 -.- N32
    N30 -.- N34
    classDef absent fill:#eeeeee,stroke:#999999,stroke-dasharray:5 5,color:#666666
    class N30,N31,N32,N34 absent
    classDef decoder fill:#fff3a0,color:#000
    class D30,D31,D32,D34 decoder
```

- The card side is simplified: the lines from N30 go back through X30, and from there to N31, and to N32 or N34. The real wiring is on the [N30](../../Hardware/N30/README.md) page.
- N32 and N34 use the same header on the motherboard, so only one of them can be connected.
- PM2528 SA isn't in the diagram: it works on its own and doesn't use socket X30.

## Files
Everything is in `Data/DSView`: the decoders in `Decoders`, ready settings in `Configurations` and an example in `Captures`.

> [!NOTE]
> The decoders for N30, N31, N32 and N34 have not been compared with the real boards. PM2528 N32 has decoded readings on a meter without the cards, with a temporarily changed firmware; commands and serial polls have not been tested on the reference unit.

## Installing
1. Copy the folders from `Data/DSView/Decoders` into DSView's `decoders` folder (on Windows usually `C:\Program Files\DSView\decoders`). The stacked decoders also need `pm2528-N30`, from the same version of this repository.
2. Restart DSView.
3. Connect the analyser: see [Connecting to socket X30](Connecting.md), or for PM2528 SA the [dIAG28 manual](../../CustomFirmware/dIAG28/Manual.md#connecting-the-analyser).

---
<!-- menu: made by a script, do not edit -->
**DSView decoders:** **Overview** · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · [PM2528 SA](SA.md) · [Problems](Problems.md)
<!-- /menu -->
