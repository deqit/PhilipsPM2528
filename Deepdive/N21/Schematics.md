# ADC Analog (Expansionboard N21) · Schematics
N21 › [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)

I copied and redrew the schematics and PCB in KiCad, using the low‑res Philips docs as a reference. There might be a few small differences since I tweaked them to match my PM2528. You’ll find the KiCad files in other parts of this repo.

## Full schematic
![N21 Schematics](assets/N21_Schematics.png "N21 Schematics")

## Internal signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones. Net names that start with an **x** are internal signals of the card.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Switch** | – | The signal-to-measure (input, ref, zero) | TP2104
| **Buffer** | xBuffer | The buffered signal-to-measure | TP2105
| **Integrator** | – | The integrated signal-to-measure | TP2106
| **Slope Amp** | – | Integrator voltage x -20.5, saturates at about +/- 13V | TP2107
| **-2Vref** | x-2VRef | Negative reference | TP2102
| **0Vmeas** | GND1 | Measuring zero (▽1 via ▽3) | TP2103

## Sections
### Input selector
This section decides which signal to feed to the integrator: INPUT, +2VRef, x-2VRef or measuring zero. The [Switching](Switching.md) page shows which switch is closed in each ADC phase.

![N21 Input selector](assets/N21_Section_InputSelector.png "N21 Input selector")

### Buffer
Unity-gain buffer, so the integrator sees a lower-impedance source.

![N21 Buffer](assets/N21_Section_Buffer.png "N21 Buffer")

### Integrator
The integrator integrates via two JFETS configured as source followers.

![N21 Integrator](assets/N21_Section_Integrator.png "N21 Integrator")

### Slope amplifier
This amplifies the integrator voltage by -20.5, making the zero-crossing steep

![N21 Slope amplifier](assets/N21_Section_SlopeAmplifier.png "N21 Slope amplifier")

### Comparator
A2104 (LM311) detects the zero-crossing of the slope amplifier and gives **COMP** to N20. Its threshold (+ input, pin 2) is a small summing node, held at measuring zero by R2113 (442 Ω). Two trimmers shift it:
- **R2115 "Zero (course)"** (47k between +15 V and -15 V) adds a fixed offset through R2114 (442k): up to about ±15 mV (calculated: 15 V × 442 Ω / 442 kΩ).
- **R2104 "DBZ (fine)"** (680k, as a variable resistor in series with R2103, 64k9) adds a fraction of the buffer signal **xBuffer**: 442 Ω / (64k9 + 0…680k), about 0.68 % down to 0.06 %. During ramp-down the buffer carries the reference (±2 V), so the threshold moves by about 1.2 to 13.6 mV and reverses with the reference polarity. The trip point, and with it the moment the counter stops, moves by the same amount for positive and negative inputs.

> [!NOTE]
> "DBZ" is printed on the Philips drawing without explanation. My interpretation: *dead-band zero*, the symmetric band around zero set by this polarity-following threshold shift. Whether it makes the comparator trip earlier or later, and how many counts it is worth, still has to be measured (capture of TP2107 and TP2109 at the end of ramp-down).

![N21 Comparator](assets/N21_Section_Comparator.png "N21 Comparator")

### Auto-zero
During autozero, the input is measuring zero. C2104 stores the offset voltage of the buffer and integrator combined. This is compensated in the integrator during the next conversion.

![N21 Auto-zero](assets/N21_Section_AutoZero.png "N21 Auto-zero")

### Voltage reference
Makes **+2VRef** (TP2101, also on pin 7 for N23) and **x-2VRef** (TP2102) for the ramp-down phase, with A2105, A2106 and the resistor network R2119 (OM528). **CAL+** (R2118) and **CAL-** (R2121) trim the two references; R2120 is selected during production (AFR).

![N21 Voltage reference](assets/N21_Section_VoltageReference.png "N21 Voltage reference")

### Level shifter
D2102 (HEF4104) shifts **UP**, **DN+**, **DN-** and **AZ** from the 0/-5 V logic of N20 to +5/-5 V for the switches of the input selector.

![N21 Level shifter](assets/N21_Section_LevelShifter.png "N21 Level shifter")

---
N21 › [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
