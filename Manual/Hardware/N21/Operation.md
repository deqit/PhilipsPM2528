# ADC Analog (Expansionboard N21) · Operation
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [N1](../../../Deepdive/N1/README.md) · [N2](../../../Deepdive/N2/README.md) · [ADC](../../../Deepdive/ADC/README.md) · [N20](../../../Deepdive/N20/README.md) · [**N21**](README.md) · [N22](../../../Deepdive/N22/README.md) · [N23](../../../Deepdive/N23/README.md) · [N24](../../../Deepdive/N24/README.md) · [N25](../../../Deepdive/N25/README.md) · [N26](../../../Deepdive/N26/README.md) · [N27](../../../Deepdive/N27/README.md) · [N30](../../../Deepdive/N30/README.md) · [N31](../../../Deepdive/N31/README.md) · [N32](../../../Deepdive/N32/README.md) · [N34](../../../Deepdive/N34/README.md)<br>
**N21:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

> [!NOTE]
> The description below is based on the schematics, the Philips documentation, the firmware and scope traces of the reference card.

This page describes in detail what N21 does during a measurement.

## Block diagram
```mermaid
flowchart LR
    INP(["INPUT (pin 9)"]) --> SEL
    REF["Reference<br/>+2VRef / -2VRef"] -- "+2VRef, -2VRef" --> SEL
    REF --> VREF(["+2VRef (pin 7)"])
    ZERO(["Measuring zero"]) --> SEL
    CTRL(["UP, DN+, DN-, AZ<br/>from N20"]) --> LS["Level shifter<br/>D2102"]
    LS --> SEL["Input selector<br/>D2101"]
    SEL -- "Switch (TP2104)" --> BUF["Buffer<br/>A2101"]
    BUF -- "Buffer (TP2105)" --> INT["Integrator<br/>V2101 + A2102"]
    INT -- "Integrator (TP2106)" --> SLOPE["Slope amplifier<br/>A2103, ×-20.5"]
    SLOPE -- "SlopeAmp (TP2107)" --> CMP["Comparator<br/>A2104"]
    BUF -. "xBuffer via R2103/R2104 (DBZ)" .-> CMP
    CMP --> COMP(["COMP (pin 19)<br/>to N20"])
    SLOPE -. "during AZ: V2102" .-> AZC["Auto-zero<br/>C2104"]
    AZC -. "offset correction" .-> INT
```

## Scope traces
In the scope-screendumps, you'll also see these signals:

| Trace | Description | Measuring point |
| - | - | - |
| **yellow** | Input into ADC Integrator | TP2105 |
| **purple** | ADC Integrator voltage | TP2106 |

> [!NOTE]
> The scope ground was on the -5 V rail (logic 0), so logic swings 0–5 V on screen and analog 0 V appears at +5 V.

## A measurement cycle from the ADC Analog's perspective
The next image shows an overview, including the most important signals.

![N21 MeasurementCycle](assets/N21_MeasurementCycle.png "N21 - A complete measurement-cycle")

### @0ms: start of the cycle
![N21 Start RampUp](assets/N21_RampUp.png "N21 Start RampUp")
- The measurement starts when the ADC Control clears **AZ**. This releases the zero switch and the auto-zero loop; C2104 now holds the offset correction.
- Half a clock later, the ADC Control starts the RampUp phase by setting **UP**.
- The integrator starts integrating (**purple trace**).

### @0-100ms: Ramp-up phase
See the first image in this section for reference.
- The input selector connects the input signal to the integrator (**yellow trace**).
- The integrator keeps integrating (**purple trace**).
- **COMP** follows the sign of the integrator, in this example positive.

### @100ms: The fixed-time Ramp-Up phase is finished
(please add 100ms to the time in the image)
![N21 Start RampDown](assets/N21_RampDown.png "N21 Start RampDown")
- The ADC Control releases the **UP** signal as the fixed time has passed.
- The ADC Control sets the **DN+** signal to tell the ADC Analog it can start the Ramp-Down phase.
- In response, the ADC Analog selects the reference of the opposite sign (**yellow trace**), in this case +2 V.
- The integrator now starts to drain the capacitor (**purple trace**).

### @100-170ms: Ramp-down phase
See the first image in this section for reference.
- The integration capacitor (**purple trace**) keeps draining.

### @170ms: Measurement ready
![N21 Measurement Finished](assets/N21_Finished.png "N21 Measurement Finished")
- The integrator crosses zero, and the comparator signals that de-integrating is ready: **COMP** goes low.
- The ADC Control releases **DN+**, which ends the Ramp-down phase.
- The input selector disconnects the reference from the integrator.
- The ADC Control sets **AZ**: the input selector connects measuring zero and the auto-zero loop closes again.

---
<!-- menu: made by a script, do not edit -->
**N21:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
