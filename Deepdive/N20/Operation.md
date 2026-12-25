# ADC Control (Expansionboard N20) · Operation
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; N20 › [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md)

> [!NOTE]
> The description below is based on the schematics, the Philips documentation, the firmware and scope traces of the reference card.

This page describes in detail how N20 conducts a measurement.

## Block diagram
The blocks are the sections on the [Schematics](Schematics.md#sections) page.

```mermaid
flowchart LR
    CPU(["SRUP, SAZ, CP, HSM<br/>from the CPU"])
    CIN(["C20000<br/>from the Counter"])
    CMPI(["COMP<br/>from N21"])
    INV["Invert counterpulses"]
    CC["Counter-control"]
    UA["RampUp / AutoZero"]
    PR["Polarity / RampDown"]
    GO["Gated counter-overflow"]
    EU["End of RampUp"]
    IS["Local signals"]
    CPU -- "CP" --> INV
    INV -- "x/CP" --> CC
    INV -- "x/CP" --> UA
    INV -- "x/CP" --> IS
    CPU -- "SRUP, SAZ, CP" --> CC
    CPU -- "SRUP, SAZ, CP" --> UA
    CPU -- "HSM" --> EU
    CC -- "RC, CPC" --> CNT(["Counter"])
    CIN --> GO
    CC -- "xECP" --> GO
    UA -- "x/UP" --> GO
    GO -- "XC20" --> CPUO(["CPU"])
    GO -- "xXC20, xERD" --> EU
    EU -- "xENC20" --> GO
    GO -- "xEC20: end of RampUp" --> UA
    GO -- "xEC20" --> PR
    GO -- "xEC20" --> CC
    UA -- "UP, AZ" --> ANA(["N21"])
    UA -- "AZ" --> CPUO
    CMPI --> PR
    CMPI --> IS
    PR -- "POL" --> IS
    IS -- "xRD" --> PR
    PR -- "DN+, DN-" --> ANA
    PR -- "POL" --> CPUO
    IS -- "xSTD, xRDY" --> CC
    IS -- "xRDY, x/RD" --> UA
```

## Scope traces
In the scope-screendumps, you'll also see these signals:

| Trace | Description | Measuring point |
| - | - | - |
| **yellow** | Input into ADC Integrator | N21.TP2105 |
| **purple** | ADC Integrator voltage | N21.TP2106 |

> [!NOTE]
> The scope ground was on the -5 V rail (logic 0), so logic swings 0–5 V on screen and analog 0 V appears at +5 V.

## A measurement cycle from the ADC Control's perspective
The next image shows an overview, including the most important signals.

![N20 MeasurementCycle](assets/N20_MeasurementCycle.png "N20 - A complete measurement-cycle")

### @0ms: start of the cycle
![N20 Start RampUp](assets/N20_RampUp.png "N20 Start RampUp")
- The measurement starts with a **SRUP**-pulse from the CPU
- The ADC Control resets the counter via **RC**. The counter resets and sets the **C20000** signal high (it's active low)
- The ADC Control opens the gate that lets the **CP** pulses through to the Counter as **CPC**.
- The ADC Control raises the **UP** signal, which instructs the ADC Analog to select the input-signal (reverse polarity).
- The **AZ** signal is set low by the ADC-control, indicating there's no auto-zeroing going on.
- **COMP** goes high because the integrator on N21 rises (positive input).

### @0-100ms: Ramp-up phase
See the first image in this section for reference.
- The Counter is busy counting, clocked by the **CPC** pulses.
- The Counter sends the **C20000** pulses to indicate it overflows. As the Ramp-Up phase is a fixed time phase, the ADC Control swallows them.
- The clock pulses (**CP**) keep running.
- The integrator on N21 (**purple trace**) is integrating.

### @100ms: The fixed-time Ramp-Up phase is finished, starting the Ramp-Down phase
(please add 100ms to the time in the image)
![N20 Start RampDown](assets/N20_RampDown.png "N20 Start RampDown")
- The ADC Control detects that the Ramp-Up phase has finished: the counter has overflowed 10 times, which is 200.000 **CP** pulses.
- The ADC Control resets **UP** to signal the ADC Analog Ramp-Up is finished.
- The ADC Control sets **DN+** to tell the ADC Analog that the Ramp-Down phase starts. The ADC Analog selects the positive reference for de-integrating. For a negative input, the ADC Control would set **DN-** instead (not pictured).
- The ADC Control resets the counter via **RC**. The counter resets and sets/keeps the **C20000** signal high (it's active low).

> [!NOTE]
> **CPC** pauses for about 4.5 µs around the **RC** pulse while **DN+** is already active, so about 9 clock pulses are not counted. On N21, the comparator trims this back (**DBZ**, see [N21 Comparator](../N21/Schematics.md#comparator)).

### @100-170ms: Ramp-down phase
See the first image in this section for reference.
- The integrator on N21 (**purple trace**) keeps draining.
- For every counter overflow (rising edge of **C20000**), the ADC Control sends a pulse to the CPU (**XC20**).

### @170ms: Measurement ready
![N20 Measurement Finished](assets/N20_Finished.png "N20 Measurement Finished")
- The ADC Analog signals that de-integrating is ready: **COMP** goes low.
- The ADC Control then resets **DN+**.
- The ADC Control closes the gate for the **CPC** signal, stopping the Counter.
- The ADC Control sets **AZ**. That tells the CPU the conversion is done, and the ADC Analog switches its input to measuring zero (**yellow trace**).

The CPU now has everything it needs to calculate the input voltage:
- Ramp-up phase = 200.000 counts (fixed)
- Ramp-down phase = the number of **XC20** pulses × 20.000, plus the value left in the Counter. Here 135.100 counts (6 × 20.000 + 15.100), the same as the number of **CPC** pulses
- Reference voltage = 2000 mV

> Vin = (Tdown / Tup) × Vref = (135.100 / 200.000) × 2000 mV = 1351 mV

## Testing
[Test N20](../cAL28/TestN20.md) of the cAL28 Testrom checks this card with its own conversions: the control signals, the ramp-up time and the counting, and shows the result on the display. Its step 4 repeats one conversion with a fixed period, to look at these signals with a scope.

---
N20 › [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md)
