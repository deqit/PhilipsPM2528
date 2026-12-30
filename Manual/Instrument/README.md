# The instrument
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · **Instrument** · [Hardware](../Hardware/README.md) · [Philips firmware](../PhilipsFirmware/README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Instrument:** **Overview** · [How it works](HowItWorks.md) · [ADC](ADC.md) · [Zeros](Zeros.md) · [Glossary](Glossary.md)
<!-- /menu -->

This part introduces the PM2528: what it measures, how it is built up, and which documents Philips made for it. Read it first if you're new to the meter.

## A multimeter with a microprocessor soul
Unlike modern instruments that rely on integrated chips, the PM2528 is built with a mixture of analog and logic-level circuits driven by an Intel 8035 microcontroller. It has four functional blocks, and an isolated side for the options, the outguard:

```mermaid
flowchart LR
    IN(["Input"])
    AFE["Analog<br/>front-end"]
    ADC["Analog-to-digital<br/>converter"]
    CPU["Control logic<br/>and CPU"]
    UI["Display and<br/>user interface"]
    OG["Outguard<br/>(options)"]
    IN --> AFE
    AFE -- "scaled<br/>voltage" --> ADC
    ADC -- "count" --> CPU
    CPU -- "reading" --> UI
    UI -- "keys" --> CPU
    CPU <-- "isolated" --> OG
    CPU -. "function, range" .-> AFE
    style OG stroke-dasharray: 5 4
```

### Analog front-end
All measurements begin here. The front-end accepts voltage, current, resistance and temperature, and turns each of them into a voltage that suits the converter. Relays choose the path for the function and range, and protection circuits guard the inputs.

### Analog-to-digital converter (ADC)
The converter turns the voltage into a count. It is a dual-slope integrating ADC, a method widely used in precision multimeters of this era for its noise rejection and accuracy. Modern meters use a single chip for this; the PM2528 needs two full circuit boards.

### Control logic and CPU
An Intel 8035 microcontroller runs the meter. It works at 6 MHz, with 64 bytes of internal RAM and the firmware in two external EPROMs of 2 KB each. The CPU:
- sets the relays for the chosen function and range,
- starts each conversion, and calculates the reading from the count,
- updates the display,
- responds to the keys, the external trigger and the IEC bus.

### Display and user interface
Six 7-segment digits show the reading, and LEDs and small lamps show the function, the unit, the sign and the trigger mode. The keys select the function, the range and the way of triggering.

### Outguard
The outguard holds the connections to other equipment, as options: an analog output, and the IEC bus for remote control or a BCD output. The measuring circuit floats with the input terminals. The outguard side is separated from it and has its own supply, so that other equipment is not connected to the voltage being measured.

[How it works](HowItWorks.md) follows a measurement through these blocks, with all the boards.

## Measuring functions
The PM2528 supports a broad range of measurements, including:
- **V DC** (DC voltage): 200 mV to 2000 V (max 1000 V continuous)
- **V AC** (AC voltage, RMS): 200 mV to 2000 V (600 Vrms max)
- **V DC+AC** (DC and AC voltage together, RMS): 200 mV to 2000 V (600 Vrms / 900 V peak max)
- **A DC** (direct current): 2 µA to 2000 mA (2500 mA max)
- **A DC+AC** (direct and alternating current together, RMS): 2 µA to 2000 mA (2500 mA max)
- **Ω 2-wire** (resistance): 200 Ω to 2000 MΩ
- **Ω 4-wire** (resistance): 200 Ω to 2000 kΩ
- **°C** (temperature, with an external Pt100 sensor): –220 °C to +850 °C
- Optional features (not present in the reference unit):
  - **Vpeak** (highest voltage, lowest voltage, or the difference between them)
  - **Vhf** (high-frequency AC voltage, with a probe)

## Contents
| Chapter | What you find there |
| - | - |
| [How it works](HowItWorks.md) | The block diagram with all boards, the path per function, and an example that follows one measurement from input to display |
| [ADC](ADC.md) | How the dual-slope converter works, over N20, N21, the CPU and the counter, with scope traces |
| [Zeros](Zeros.md) | Measuring zero, supply zero, the zeros on the cards and outguard zero |
| [Glossary](Glossary.md) | The terms, signal names and part numbers used in this manual |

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
**Instrument:** **Overview** · [How it works](HowItWorks.md) · [ADC](ADC.md) · [Zeros](Zeros.md) · [Glossary](Glossary.md)
<!-- /menu -->
