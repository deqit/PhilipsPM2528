# The instrument
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · **Instrument** · [Hardware](../Hardware/README.md) · [Philips firmware](../PhilipsFirmware/README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Instrument:** **Overview** · [Introduction](Introduction.md) · [Glossary](Glossary.md)
<!-- /menu -->

This part introduces the PM2528: what it measures, how it is built up, and which documents Philips made for it. Read it first if you're new to the meter.

## Contents
| Chapter | What you find there |
| - | - |
| [Introduction](Introduction.md) | The measuring functions and ranges, the four functional blocks, and the zeros (measuring zero, supply zero, outguard zero) |
| [Glossary](Glossary.md) | The terms, signal names and part numbers used in this manual |

## Block diagram
The diagram follows a measurement from the input to the display. The four functional blocks are described in the [Introduction](Introduction.md#system-overview-four-functional-blocks).

```mermaid
flowchart TB
    subgraph AFE["Analog front-end"]
        CS["Current source<br/>N23"]
        IN(["Input terminals<br/>V/Ω, A, 0"])
        PROBE(["Probe socket"])
        REL["Input circuits<br/>relays, divider, shunts<br/>N1"]
        DCA["DC amplifier<br/>N22"]
        HF["HF unit<br/>N26"]
        ACA["AC amplifier<br/>N24"]
        RMS["RMS converter<br/>N25"]
        PEAK["Peak detector<br/>N27"]
        MUX["ADC input multiplexer<br/>N1"]
    end
    ADC["Analog-to-digital converter<br/>N21, N20 and the counter on N1"]
    CPU["Control logic<br/>CPU 8035 and firmware<br/>N1"]
    DU["Display and user interface<br/>digits, lamps, keys<br/>N2"]
    SEP["Galvanic separation<br/>N30"]
    subgraph OG["Outguard (isolated)"]
        AO["Analog output<br/>N31"]
        DIG["IEC bus N32<br/>or BCD output N34"]
    end
    CS -- "Ω, °C" --> REL
    IN <--> REL
    PROBE <-- "Ω 4-wire, °C" --> REL
    PROBE <-- "Vhf" --> HF
    REL -- "Ω, °C" --> MUX
    REL -- "V DC, A DC,<br/>A DC+AC" --> DCA
    REL -- "V AC, V DC+AC,<br/>Vpeak" --> ACA
    DCA -- "A DC+AC" --> ACA
    HF -- "Vhf" --> ACA
    DCA -- "V DC, A DC" --> MUX
    ACA --> RMS
    ACA -- "Vpeak" --> PEAK
    RMS --> MUX
    PEAK --> MUX
    MUX --> ADC
    ADC --> CPU
    CPU <--> DU
    CPU <--> SEP
    SEP --> AO
    SEP <--> DIG
    classDef option stroke-dasharray: 5 4
    class PEAK,HF,SEP,AO,DIG option
```

- **Dashed boxes** are options.
- **DC voltage and current** go through the DC amplifier N22 straight to the ADC.
- **AC voltage and current** go through the AC amplifier N24. The RMS converter N25 turns them into a DC voltage; current passes N22 first.
- **Resistance and temperature:** the current source N23 sends a known current through the resistor, and the ADC measures the voltage across it.
- **Control:** the CPU sets the relays and the multiplexer for the chosen function and range. These lines are left out of the diagram.

The boards are not wired to each other directly: all signals run over the motherboard N1. Its [Overview](../Hardware/N1/README.md#signal-flow) shows the sockets, and the [Hardware](../Hardware/README.md) part describes each board.

## Philips documentation
These documents are in this repository, as scans. The rest of this manual builds on them.

| Document | Use it for |
| - | - |
| [Owner's manual](<../../Data/Documentation/Philips/pm2528_Owners Manual_EN-DE-FR.pdf>) (English, German, French) | Operating the meter |
| [Service manual](../../Data/Documentation/Philips/pm2528-2_compressed.pdf) | The original drawings, parts lists and adjustments |
| [Programming manual](<../../Data/Documentation/Philips/PM2528 Programming Manual.pdf>) | Controlling the meter over the IEC bus |
| [Signature analysis](../../Data/Documentation/Philips/PM2528_SignatureAnalysis.pdf) | The Philips test procedure with a signature analyser |

The data sheets of the components are in `Data/Documentation/Components`.

## Terms
A **reference unit** or **reference card** in this manual is the PM2528 that was examined and measured for it, or a card of that unit. All other terms are in the [Glossary](Glossary.md).

---
<!-- menu: made by a script, do not edit -->
**Instrument:** **Overview** · [Introduction](Introduction.md) · [Glossary](Glossary.md)
<!-- /menu -->
