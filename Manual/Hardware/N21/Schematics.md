# ADC Analog (Expansionboard N21) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [N1](../../../Deepdive/N1/README.md) · [N2](../../../Deepdive/N2/README.md) · [ADC](../../../Deepdive/ADC/README.md) · [N20](../../../Deepdive/N20/README.md) · [**N21**](README.md) · [N22](../../../Deepdive/N22/README.md) · [N23](../../../Deepdive/N23/README.md) · [N24](../../../Deepdive/N24/README.md) · [N25](../../../Deepdive/N25/README.md) · [N26](../../../Deepdive/N26/README.md) · [N27](../../../Deepdive/N27/README.md) · [N30](../../../Deepdive/N30/README.md) · [N31](../../../Deepdive/N31/README.md) · [N32](../../../Deepdive/N32/README.md) · [N34](../../../Deepdive/N34/README.md)<br>
**N21:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation and the reference card. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N21 Schematics](assets/N21_Schematics.png "N21 Schematics")

## Local signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Switch** | – | The signal to integrate (input, reference or zero), output of the input selector | TP2104
| **Buffer** | xBuffer | The buffered signal to integrate | TP2105
| **Integrator** | – | The integrator output | TP2106
| **Slope Amp** | – | Integrator voltage × -20.5, saturates at about ±13 V | TP2107
| **-2VRef** | x-2VRef | Negative reference | TP2102
| **UP, DN+, DN-, AZ** | xUP, xDN+, xDN-, xAZ | The phase signals of N20, shifted to +5/-5 V for the switches | |

## Sections
The [Input selector](#input-selector) connects the input, a reference or zero to the [Buffer](#buffer), which drives the [Integrator](#integrator). The [Slope amplifier](#slope-amplifier) makes the integrator voltage steep near zero for the [Comparator](#comparator), which gives **COMP** to N20. [Auto-zero](#auto-zero) closes the loop around them between conversions. The [Voltage reference](#voltage-reference) makes the two references, and the [Level shifter](#level-shifter) converts the control signals from N20 for the switches.

### Input selector
D2101 (HEF4066) connects one of four signals to the buffer (**Switch**, TP2104): **INPUT** through R2101 (8k66), **+2VRef**, **x-2VRef** or measuring zero. C2110 (4.7 nF) and C2111 (4.22 nF) decouple the two references at the switch. The [Switching](Switching.md) page shows which switch is closed in each ADC phase.

![N21 Input selector](assets/N21_Section_InputSelector.png "N21 Input selector")

### Buffer
A2101 (LF356) is a unity-gain buffer, so the integrator sees a low-impedance source whatever the selector connects. Its output **xBuffer** (TP2105) also feeds the comparator through **DBZ** (see [Comparator](#comparator)).

![N21 Buffer](assets/N21_Section_Buffer.png "N21 Buffer")

### Integrator
**xBuffer** drives the integrator through R2102 (140k). The dual JFET V2101 (ON528) works as a low-leakage input stage for A2102 (LM201): gate 3 is the summing node with C2103 (162 nF) from the output, gate 6 gets the offset correction from the [Auto-zero](#auto-zero). The sources run on R2105/R2106 (21M1 each) to -15 V, the drains on R2107 (24k9) to +15 V.

τ = R2102 × C2103 = 22.7 ms. After the 100 ms of RampUp the integrator is at Vin × 100 / 22.7, so 4.4 V for 1 V in; it ramps back at 2 V / 22.7 ms (calculated).

![N21 Integrator](assets/N21_Section_Integrator.png "N21 Integrator")

### Slope amplifier
A2103 (LF355) amplifies the integrator voltage by -20.5 (R2110 121k / R2109 5k9). It is clipped at its rails for almost the whole conversion and only comes out of it close to the zero crossing, which it makes 20 times steeper for the comparator. Its output (TP2107) is also the error signal for the [Auto-zero](#auto-zero).

![N21 Slope amplifier](assets/N21_Section_SlopeAmplifier.png "N21 Slope amplifier")

### Comparator
A2104 (LM311) detects the zero crossing of the slope amplifier (through R2112, 442 Ω, at the - input) and gives **COMP** to N20. Its open-collector output pulls to -5 V (GND pin 1), and R2116 (1k05) pulls it up to supply zero, so **COMP** has the 0/-5 V logic levels of N20. C2106 (220 pF) between the inputs filters the input.

The threshold (+ input, pin 2) is a small summing node, held at measuring zero by R2113 (442 Ω). Two trimmers shift it:
- **R2115 "Zero (coarse)"** (47k between +15 V and -15 V) adds a fixed offset through R2114 (442k): up to about ±15 mV (calculated: 15 V × 442 Ω / 442 kΩ).
- **R2104 "DBZ (fine)"** (680k, as a variable resistor in series with R2103, 64k9) adds a fraction of the buffer signal **xBuffer**: 442 Ω / (64k9 + 0…680k), about 0.68 % down to 0.06 %. During ramp-down the buffer carries the reference (±2 V), so the threshold moves by about 1.2 to 13.6 mV and reverses with the reference polarity. The trip point, and with it the moment the counter stops, moves by the same amount for positive and negative inputs.

> [!NOTE]
> "DBZ" is printed on the Philips drawing without explanation. Interpretation, not confirmed by Philips documentation: the threshold shift makes the comparator trip a little late for both polarities, which makes up for the ~9 clock pulses that N20 doesn't count at the start of ramp-down (see [N20 Operation](../../../Deepdive/N20/Operation.md#100ms-the-fixed-time-ramp-up-phase-is-finished-starting-the-ramp-down-phase)). That is about one display count. It still has to be measured (capture of TP2107 and TP2109 at the end of ramp-down).

![N21 Comparator](assets/N21_Section_Comparator.png "N21 Comparator")

### Auto-zero
During auto-zero the input selector connects measuring zero, and V2102 (BSV80) closes the loop: the slope amplifier output goes through R2111 (5k90) to C2104 (3.3 µF) and gate 6 of V2101. The loop settles where the slope amplifier output is 0 V, so C2104 stores the combined offset of buffer and integrator. During the conversion V2102 is off and C2104 holds that correction.
- **xAZ** high (+5 V): V2103 blocks, R2108 (40k2) pulls the gate to 0 V and the JFET conducts.
- **xAZ** low (-5 V): V2103 pulls the gate to -5 V and the JFET is off.
- V2104/V2105 (BAW62) clamp the loop signal to about ±0.6 V, because the slope amplifier sits at its rails during the conversion.

![N21 Auto-zero](assets/N21_Section_AutoZero.png "N21 Auto-zero")

### Voltage reference
Makes **+2VRef** (TP2101, also on pin 7 for N23) and **x-2VRef** (TP2102) for the ramp-down phase, with the resistor network R2119 (OM528).
- The reference element is the zener V2107 (BZV14), with about 2 mA through R9 (1k) of the network. A2106 (LM201) holds its cathode at 0 V, so its output sits at -Vz (about -6.5 V).
- The network divides -Vz down to **x-2VRef**: R2 (15k400) against the chain R3…R7, R2120 and **CAL-** (R2121, 100 Ω).
- A2105 (LM208) holds the centre node of the network (pin 4) at 0 V by driving **+2VRef** through V2106. **+2VRef** is the mirror of **x-2VRef**: R1 (15k377) plus R8 and **CAL+** (R2118, 33 Ω) against R2.
- So **-2VRef** depends only on Vz and the chain, and **+2VRef** follows it. Calibrate **-2VRef** first, then **+2VRef**.
- Jumpers A, B and C short R7 (650 Ω), R6 (1k3) and R5 (2k6) of the chain, D shorts R8 (21.5 Ω). Together with R2120 (AFR: selected during production) they bring a zener of 6.2 to 6.8 V within reach of **CAL-** and **CAL+**. On the reference card A and B are open, C and D closed, and R2120 is 590 Ω: the factory measured Vz at about 6.50 V.

The reference sets the gain of the whole meter: a positive input ramps down with **+2VRef**, a negative one with **-2VRef**.

![N21 Voltage reference](assets/N21_Section_VoltageReference.png "N21 Voltage reference")

### Level shifter
D2102 (HEF4104) shifts **UP**, **DN+**, **DN-** and **AZ** from the 0/-5 V logic of N20 to +5/-5 V (**xUP**, **xDN+**, **xDN-**, **xAZ**) for the switches of the input selector and the auto-zero FET.

![N21 Level shifter](assets/N21_Section_LevelShifter.png "N21 Level shifter")

---
<!-- menu: made by a script, do not edit -->
**N21:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
