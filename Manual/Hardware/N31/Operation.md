# Analog Output (Expansionboard N31) · Operation
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [**N31**](README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N31:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The reference unit doesn't have this board. The description below is based on the schematics and the firmware.

## Block diagram
```mermaid
flowchart LR
    CPU["CPU<br/>(firmware 0x07a7)"] -- "DLEN1, CLOCK, DA0" --> N30["N30<br/>Galvanic separation"]
    N30 -- "DLEN1, CLOCK, DA0" --> SR["Shift registers<br/>D3101, D3102"]
    S3101["DIGIT SELECT<br/>S3101"] --> SR
    S3101 --> ADD["+500 adder<br/>D3105"]
    SR --> ADD
    ADD --> CNT["BCD down counters<br/>D3106-D3109"]
    SR --> CNT
    OSC["Oscillator<br/>~850 kHz"] --> LOAD["LOAD pulse<br/>D3104"]
    S3101 --> LOAD
    LOAD --> CNT
    OSC --> CNT
    CNT -- "TC (PWM)" --> SW["Switch + filter<br/>D3115"]
    VREF["Vref 1.024 V"] --> SW
    SW --> BUF["Buffer<br/>A3101"]
    BUF --> OUT(["HI / LO"])
```

## A data transfer from the Analog Output's perspective

This section describes how the N31 receives a new reading and turns it into a voltage.

### Step 1: the CPU sends the reading
- After every reading the firmware raises **DLEN1** and shifts out 3 bytes: `m37`, `m36`, `m35` (digits D1 D0, D3 D2, D5 D4), each LSB first. That is 24 **CLOCK** pulses.
- The sign, the decimal point and overload are not sent. The output is the magnitude of the displayed digits only.
- Blank digits (in the reduced-resolution modes) are turned into 0 by the firmware before the transfer.

### Step 2: the digit selector keeps the right digits
- The clock reaches the shift registers D3101/D3102 through gate D3113C, and the clock counter D3103 counts along.
- Depending on **DIGIT SELECT**, the gate closes after 16, 20 or 24 clocks. The shift registers then hold exactly the digits that were selected (see the table below).

### Step 3: DLEN1 drops
- **DLEN1** low resets D3103 and strobes the shift registers: the selected digits appear on their outputs.
- In positions C, E and G, the adder D3105 adds 5 to the top digit (modulo 10).

### Step 4: the PWM DAC picks up the new value
- At the next **LOAD** pulse the BCD down counters D3106-D3109 are loaded with the new digits.
- From then on, every PWM period outputs the new value. The filter needs some tens of milliseconds to settle.

## Output scaling
The output voltage is the reference voltage times the duty cycle of the PWM signal:

> Vout = 1.024 V × N / period

N is the number loaded into the counters, the period is set by the **LOAD** pulse: 2560 oscillator clocks in position A, 1024 in all other positions. This gives round numbers: **0.4 mV per count** in A, **1 mV per count** in B to G.

| S3101 | Front-panel legend | Digits loaded (N) | Clocks | Period | Scale | Range |
| :-: | - | - | :-: | :-: | - | - |
| A | D5 … D2 | D5 D4 D3 D2 (D5: bits 0 and 1 only) | 24 | 2560 | 0.4 mV/count | 0 … 0.96 V (N = 2399, just below overload) |
| B | D4 … D2 | D4 D3 D2 | 24 | 1024 | 1 mV/count | 0 … 0.999 V |
| C | D4 … D2 +500 | D4 D3 D2, top digit +5 | 24 | 1024 | 1 mV/count | 0 … 0.999 V, centred |
| D | D3 … D1 | D3 D2 D1 | 20 | 1024 | 1 mV/count | 0 … 0.999 V |
| E | D3 … D1 +500 | D3 D2 D1, top digit +5 | 20 | 1024 | 1 mV/count | 0 … 0.999 V, centred |
| F | D2 … D0 | D2 D1 D0 | 16 | 1024 | 1 mV/count | 0 … 0.999 V |
| G | D2 … D0 +500 | D2 D1 D0, top digit +5 | 16 | 1024 | 1 mV/count | 0 … 0.999 V, centred |

Example: the display reads **123456** (D5 … D0 = 1 2 3 4 5 6). A reading of **-123456** gives the same output: the firmware sends only the digits, not the sign, and the output range is 0 … 1 V (owner's manual 3.6).

| S3101 | N | Vout |
| :-: | -: | -: |
| A | 1234 | 0.494 V |
| B | 234 | 0.234 V |
| C | 734 | 0.734 V |
| D | 345 | 0.345 V |
| E | 845 | 0.845 V |
| F | 456 | 0.456 V |
| G | 956 | 0.956 V |

So a reading that passes through zero folds back: the output follows the magnitude, in a V shape. Example in positions D and E, with the display going from +000200 to -000200:

| Display | D3 D2 D1 | Vout in D | Vout in E |
| -: | :-: | -: | -: |
| +000200 | 0 2 0 | 0.020 V | 0.520 V |
| +000100 | 0 1 0 | 0.010 V | 0.510 V |
| 000000 | 0 0 0 | 0.000 V | 0.500 V |
| -000100 | 0 1 0 | 0.010 V | 0.510 V |
| -000200 | 0 2 0 | 0.020 V | 0.520 V |

What the positions are for:
- **A** gives the whole reading, at a coarse resolution.
- **B, D and F** zoom in on the lower digits. The output wraps around like a sawtooth whenever the selected digits roll over (999 → 000).
- **C, E and G** move that wrap point to mid-scale. A reading that hovers around a round value (for example 1.00000 V in position D) then sits around 0.5 V on the recorder, instead of jumping between 0 V and 0.999 V. This works around a round value of one sign only: around zero the output folds back, as in the table above.

---
<!-- menu: made by a script, do not edit -->
**N31:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->
