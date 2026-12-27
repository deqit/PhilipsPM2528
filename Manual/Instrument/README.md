# The instrument
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · **Instrument** · [Hardware](../Hardware/README.md) · [Philips firmware](../PhilipsFirmware/README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Instrument:** **Overview** · [How it works](HowItWorks.md) · [Zeros](Zeros.md) · [Glossary](Glossary.md)
<!-- /menu -->

This part introduces the PM2528: what it measures, how it is built up, and which documents Philips made for it. Read it first if you're new to the meter.

## A multimeter with a microprocessor soul
Unlike modern instruments that rely on integrated chips, the PM2528 is built with a mixture of analog and logic-level circuits driven by an Intel 8035 microcontroller. It has four functional blocks:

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

- **Analog front-end:** turns every input signal into a voltage that suits the converter.
- **Analog-to-digital converter (ADC):** turns that voltage into a count.
- **Control logic and CPU:** calculates the reading from the count, and sets the function and range.
- **Display and user interface:** shows the reading and passes on the keys.

[How it works](HowItWorks.md) follows a measurement through these blocks, board by board.

## Measuring functions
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

## Contents
| Chapter | What you find there |
| - | - |
| [How it works](HowItWorks.md) | The block diagram with all boards, the path of each kind of measurement, and the four functional blocks |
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
**Instrument:** **Overview** · [How it works](HowItWorks.md) · [Zeros](Zeros.md) · [Glossary](Glossary.md)
<!-- /menu -->
