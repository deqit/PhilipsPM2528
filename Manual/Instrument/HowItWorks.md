# The instrument · How it works
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [**Instrument**](README.md) · [Hardware](../Hardware/README.md) · [Philips firmware](../PhilipsFirmware/README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Instrument:** [Overview](README.md) · **How it works** · [Zeros](Zeros.md) · [Glossary](Glossary.md)
<!-- /menu -->

This page follows a measurement through the meter, from the input to the display. The [Hardware](../Hardware/README.md) part describes each board.

## Block diagram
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

The dashed boxes are options. The boards are not wired to each other directly: all signals run over the motherboard N1. Its [Overview](../Hardware/N1/README.md#signal-flow) shows the sockets.

## The path of a measurement
- **DC voltage and current** go through the DC amplifier N22 straight to the ADC.
- **AC voltage and current** go through the AC amplifier N24. The RMS converter N25 turns them into a DC voltage; current passes N22 first.
- **Resistance and temperature:** the current source N23 sends a known current through the resistor, and the ADC measures the voltage across it.
- **Control:** the CPU sets the relays and the multiplexer for the chosen function and range. These lines are left out of the diagram.
- **Outguard:** the CPU also sends each reading through the galvanic separation N30 to the options N31, N32 or N34. See [Outguard zero](Zeros.md#outguard-zero).

## The four functional blocks
### Analog Front-End

All measurements begin here. The analog section accepts voltage, current, resistance, or temperature inputs and scales them down to normalized voltage levels. These conditioned signals are then routed to the ADC for digitization. The analog input circuits also include protection circuitry and signal routing via relays, depending on the selected function and range.

### Analog-to-Digital Converter (ADC)
At the heart of the PM2528 is a dual-slope integrating ADC, a method widely used in precision multimeters of this era for its excellent noise rejection and accuracy. Unlike modern designs that use a single-chip ADC, the PM2528 implements this function across two full circuit boards.

### Control Logic and CPU

The PM2528 is controlled by an Intel 8035 microcontroller running at 6 MHz. It has 64 bytes of internal RAM and no on-chip ROM. The firmware lives in two external 2 KB EPROMs.

This microcontroller handles sequencing of measurement operations, display updates, user inputs, and communication over GPIB. Inputs to the CPU include front panel controls, GPIB interface, ADC conversion results and external trigger signals. Outputs are sent to a 7-segment display,  LEDs, Relay drivers and some external interfaces.

### Display and User Interface

The user interacts with the multimeter through a combination of buttons and a display: A 6-digit 7-segment LED array shows readings and units, LEDs (in fact: small lamps) indicate selected modes and functions, and function-keys allow measurement mode selection, ranging, and triggering.

---
<!-- menu: made by a script, do not edit -->
**Instrument:** [Overview](README.md) · **How it works** · [Zeros](Zeros.md) · [Glossary](Glossary.md)
<!-- /menu -->
