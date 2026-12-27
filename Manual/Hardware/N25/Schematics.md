# RMS Converter (Expansionboard N25) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [**N25**](README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N25:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation and the reference card. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N25 Schematics](assets/N25_Schematics.png "N25 Schematics")

The values in the small boxes on the schematic are the DC levels with about 1 V RMS at the input, copied from the Philips drawing.

## Local signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **VirtGnd** | – | Virtual ground of the rectifier: inverting input of A2501 | TP2501
| **HalfWave** | – | Half-wave rectified signal: V2508 cathode, OM529 pin 14 | TP2504
| **-2Vbe** | – | Emitters of V2505, about -1.2 V | TP2507
| **Average** | – | Output of the averaging amplifier A2503 (OM529 pin 12): the RMS value before the output divider | TP2502

## Sections
The signal runs from **IN** through the [Rectifier](#rectifier), the [Squarer/divider](#squarerdivider) and the [Averaging](#averaging) amplifier to the [Output](#output). The [Feedback](#feedback) amplifier turns the averaged output into the "divide by output" input of the squarer/divider, through the [Scale](#scale) chain.

### Rectifier
A precision full-wave rectifier around A2501 (LM308) and the rectifier half of the thin-film network R2501 (OM529). **IN** enters at pin 16. It reaches A2501's virtual ground (**VirtGnd**, TP2501) through 4k02 (pins 16-1) and **Cal 2** (R2510, 1k, with R2511 8R25 across it), and A2502's virtual ground through 22k6 (pins 16-15).

A2501 drives the differential pair V2501/V2502 (BC547B, common emitter resistor R2507 301 Ω); R2508/R2509 (7k87/1k96) hold the base of V2502 at about -12 V, and V2510 (BZX79-B4V7) to -15 V limits A2501's output swing. V2501's collector drives the PNP V2503 (BC559B, R2505/R2506 750/590 Ω from +15 V). V2503 and V2502 together drive the diode node (about -1.6 V), which pushes the current through V2508 or pulls it through V2509 (both BAW62), depending on the polarity:
- One half-wave goes through V2509 and 4k02 (pins 2-1) back to the virtual ground.
- The other half-wave goes through V2508 (**HalfWave**, TP2504) and 4k02 (pins 14-3) back to the virtual ground, and through 11k3 (pins 14-15) to A2502's input.

Pin 15 adds **IN** (through 22k6) and the half-wave signal (through 11k3, twice the weight), which gives a current proportional to |Vin|. **Voff 1** (R2504, 47k through R2503 301k) trims A2501's offset; C2501 (22 pF) compensates A2501, C2502 (470 pF) runs from V2502's base to the virtual ground. R2520/C2518 (5M6, 10 nF) and R2521/C2519 (33M, 2.2 nF) are small RC paths from **IN** to pin 1 and to A2502's input.

![N25 Rectifier](assets/N25_Section_Rectifier.png "N25 Rectifier")

### Squarer/divider
A2502 (LF356) with the matched pairs V2504/V2505 (MAT01GH). The rectified current Ix flows into A2502's virtual ground and through the collector of V2504A, so the emitter of V2504A sits at -Vbe(Ix), about -0.6 V. V2505A, wired as a diode, adds a second Vbe of the same current: A2502's output, through R2515 (2k05, with C2503 100 pF across it), holds the V2505 emitters at -2 Vbe (**-2Vbe**, TP2507).

V2505B has its emitter on that node and its base at -Vbe(Iy) from the [Feedback](#feedback) side, where Iy is proportional to the output. Its collector current is therefore Ix² / Iy, which goes to the [Averaging](#averaging) amplifier. C2520 (18 pF) and V2511 (BAV45) between A2502's output and input stabilise and clamp the loop. **Voff 2** (R2514, 47k through R2513 301k, with R2512 115 Ω) trims A2502's offset.

![N25 Squarer/divider](assets/N25_Section_SquarerDivider.png "N25 Squarer/divider")

### Averaging
A2503 (LM308) integrates the collector current of V2505B. Its feedback is 22k6 (OM529 pins 13-12, in the [Scale](#scale) box) with C2507 (330 nF) across it, plus C2506 (3.3 µF) when S2501A is closed. The output (**Average**, TP2502) is the RMS value. C2508 (10 pF) compensates A2503.

| S2501 | Time constant | Accurate (0.1 %) from |
| - | -: | -: |
| FAST (open) | 7.5 ms | about 200-300 Hz |
| SLOW (closed) | 82 ms | about 15-30 Hz |

SLOW is the factory setting (marked "norm" on the card); see the [Operation](Operation.md#averaging) page.

![N25 Averaging](assets/N25_Section_Averaging.png "N25 Averaging")

### Feedback
A2504 (LM308) holds the collector of V2504B at zero. The current through the [Scale](#scale) chain, proportional to the averaged output, flows into its virtual ground and through V2504B. A2504's output drives the emitter of V2504B (about -0.6 V) through R2516 (4k02) and V2513 (BAW62); that emitter is the base of V2505B in the [Squarer/divider](#squarerdivider). C2510 (470 pF) and V2512 (BAV45) stabilise and clamp the loop, C2509 (100 pF) compensates A2504.

![N25 Feedback](assets/N25_Section_Feedback.png "N25 Feedback")

### Scale
The second half of R2501 (OM529). The scale chain runs from A2503's output (pin 12) through 20k5 (12-4), 2k03 (4-5), 1k03 (5-6), 526 Ω (6-7), 264 Ω (7-8) and **Cal 1** (R2517, 330 Ω) to A2504's virtual ground. The jumpers D, C, B and A (JP2504-JP2501) short the 2k03, 1k03, 526 Ω and 264 Ω steps: a binary coarse trim. On the reference card A and D are closed, B and C open, and R2517 is at 183 Ω, which gives **OUT** = 0.994 × **IN** in the ideal model.

The same network holds the averaging feedback resistor (22k6, pins 13-12) and the output divider: 2k61 (12-11) and 9k09 (11-10) to **OUT** (pin 10), then 1k3 (10-9) and the K2501 contact to zero. With K2501 closed the output is divided by exactly 10.

![N25 Scale](assets/N25_Section_Scale.png "N25 Scale")

### Output
C2517 (100 nF) filters **OUT**. S2501B (SLOW) adds C2515 (6.8 µF, at pin 11) and C2516 (2.2 µF, at **OUT**), which turns the output divider into a two-pole filter. V2514 (BAV45) clamps **OUT** at about +3.6 V: R2518/R2519 (2k05/3k01) hold its cathode at about +3 V from +5 V. That protects the ADC input.

![N25 Output](assets/N25_Section_Output.png "N25 Output")

---
<!-- menu: made by a script, do not edit -->
**N25:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
