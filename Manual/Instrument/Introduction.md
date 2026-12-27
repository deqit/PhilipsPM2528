# Introduction: A Multimeter with a Microprocessor Soul
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [**Instrument**](README.md) · [Hardware](../Hardware/README.md) · [Philips firmware](../PhilipsFirmware/README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Instrument:** [Overview](README.md) · **Introduction** · [Glossary](Glossary.md)
<!-- /menu -->

Unlike modern instruments that rely on integrated chips, the PM2528 is built with a mixture of analog and logic-level circuits driven by an Intel 8035 microcontroller.

> [!NOTE]
> The reference unit is the PM2528 that was examined and measured for this documentation; a reference card is a card of that unit.

## Measurement Capabilities
The PM2528 supports a broad range of measurements, including:
- DC Voltage: 200 mV to 2000 V (max 1000 V continuous)
- AC Voltage (RMS): 200 mV to 2000 V (600 Vrms max)
- AC + DC Voltage: 200 mV to 2000 V (600 Vrms / 900 V peak max)
- DC Current: 2 µA to 2000 mA (2500 mA max)
- AC + DC Current: 2 µA to 2000 mA (2500 mA max)
- Resistance (2-wire): 200 Ω to 2000 MΩ
- Resistance (4-wire): 200 Ω to 2000 kΩ
- Temperature (via external PT100 sensor): –220 °C to +850 °C
- Optional features (not present in the reference unit):
- Peak voltage capture
- High-frequency AC voltage measurement

## System Overview: Four Functional Blocks
The PM2528 is organized into four primary functional blocks, each with clearly defined responsibilities.

```mermaid
flowchart LR
    IN(["Input"])
    AFE["Analog<br/>front-end"]
    ADC["Analog-to-digital<br/>converter"]
    CPU["Control logic<br/>and CPU"]
    UI["Display and<br/>user interface"]
    IN --> AFE
    AFE -- "scaled<br/>voltage" --> ADC
    ADC -- "count" --> CPU
    CPU -- "reading" --> UI
    UI -- "keys" --> CPU
    CPU -. "function, range" .-> AFE
```

The [block diagram](README.md#block-diagram) on the Overview page shows the same in more detail, with all boards.

### Analog Front-End

All measurements begin here. The analog section accepts voltage, current, resistance, or temperature inputs and scales them down to normalized voltage levels. These conditioned signals are then routed to the ADC for digitization. The analog input circuits also include protection circuitry and signal routing via relays, depending on the selected function and range.

### Analog-to-Digital Converter (ADC)
At the heart of the PM2528 is a dual-slope integrating ADC, a method widely used in precision multimeters of this era for its excellent noise rejection and accuracy. Unlike modern designs that use a single-chip ADC, the PM2528 implements this function across two full circuit boards.

### Control Logic and CPU

The PM2528 is controlled by an Intel 8035 microcontroller running at 6 MHz. It has 64 bytes of internal RAM and no on-chip ROM. The firmware lives in two external 2 KB EPROMs.

This microcontroller handles sequencing of measurement operations, display updates, user inputs, and communication over GPIB. Inputs to the CPU include front panel controls, GPIB interface, ADC conversion results and external trigger signals. Outputs are sent to a 7-segment display,  LEDs, Relay drivers and some external interfaces.

### Display and User Interface

The user interacts with the multimeter through a combination of buttons and a display: A 6-digit 7-segment LED array shows readings and units, LEDs (in fact: small lamps) indicate selected modes and functions, and function-keys allow measurement mode selection, ranging, and triggering.

## Measuring zero and supply zero
Philips keeps two zeros apart in the PM2528 and numbers them on every drawing:

- **▽1 Measuring zero:** the reference the measured signal is taken against. The input dividers and shunts end on it (through K1303-K1305 on the motherboard), the ADC reads it during autozero (N21), and the amplifier cards (N22, N25, N26, N27) use it as their signal reference. It carries only small signal currents.
- **▽2 Supply zero:** the common of the ±15 V and ±5 V supplies. The logic (logic 1 = 0 V), the relay coils and all decoupling capacitors return their currents here.

The reason is the 200 mV range: a few mA of supply or relay current through shared copper would add millivolts to the reading. So the two are kept apart and only joined at a single point.

### Card-local zeros
Each card also has its own zero islands, numbered ▽3 and up. Each one leaves the card on its own edge pin(s), and the "ZERO CONNECTIONS" inset on the Philips drawing of the card shows whether the motherboard joins it to ▽1 or to ▽2. The edge-connector tables on the card pages write this as "▽1 via ▽3". The numbers are per card: ▽3 is measuring zero on N21 but supply zero on N23.

### Outguard zero
The outguard side (N30 behind its optocouplers, N31, the IEC board N32 or the BCD board N34) has its own isolated supply, +5 V outguard with **outguard zero** (GNDOG). It doesn't connect to ▽1 or ▽2.

The outguard logic runs between outguard zero and +5 V outguard: logic 0 = 0 V, logic 1 = +5 V, the usual sense. That's the opposite of the inguard logic, where 0 V is logic 1 (see [N1 › Power](../Hardware/N1/Power.md)). For scope work, put the probe ground on GNDOG (TP3101 on N31), not on ▽2.

> [!NOTE]
> The KiCad schematics keep ▽1 (GND1) and ▽2 (GND2) as separate nets. The point where they meet on the motherboard isn't drawn yet.

---
<!-- menu: made by a script, do not edit -->
**Instrument:** [Overview](README.md) · **Introduction** · [Glossary](Glossary.md)
<!-- /menu -->
