# HF Unit (Expansionboard N26) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [**N26**](README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N26:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N26 Schematics](assets/N26_Schematics.png "N26 Schematics")

## Local signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Osc** | – | Oscillator output through R2613/R2614 and C2610, about 100 kHz / 15 mV (Philips drawing) | TP2601
| **Control** | xControl | Control voltage from the integrator (N22 through K2605 and R2630). About 0 V: carrier off; about -0.3 V and lower: maximum | TP2602
| **Carrier** | – | 100 kHz carrier from the output stage, before C2617 | TP2603

## Sections
The control loop runs from the probe through the [Probe input](#probe-input) and the [Integrator](#integrator) (with N22) to the control node. The carrier runs from the [Oscillator](#oscillator) through [Amplifier 1](#amplifier-1) and [Amplifier 2](#amplifier-2), which the control voltage steers, to the [Output stage](#output-stage) and the probe.

### Probe zero
The probe's data hold line J (**DataHold**, pin 14) goes through K2602B to zero; K2602 closes in Vhf, so the HF probe can't force data hold in its own function. The probe zero (**0Vprobe**, pin 17) reaches zero through R2601 (4k02). C2605/C2606 (10 nF) decouple the two rectified probe lines **+Vprobe** and **-Vprobe** to zero (▽3).

![N26 Probe zero](assets/N26_Section_ProbeZero.png "N26 Probe zero")

### Probe input
The two rectified probe voltages are added through R2602 (1M), **Cal 2V** (R2603, 47k) and R2604 (1M); the wiper of R2603 is the sum node. K2601B ties the +Vprobe side of the trimmer to zero in Ω 4-wire and °C, when the probe socket carries the Pt100 sense lines. **Cal 20mV** (R2608, 47k between ±15 V) adds a small offset to the sum node through R2606 (1M), the divider R2607 (100 Ω) and R2605 (10M).

![N26 Probe input](assets/N26_Section_ProbeInput.png "N26 Probe input")

### Integrator
In Vhf, K2604B feeds the sum node through R2609 (10k) to N22's input (**DCAmpIn**, pin 10), and K2605B brings N22's output (**DCAmpOut**, pin 11) back through R2630 (2k26) to the control node (**xControl**, TP2602). C2607 (4.22 nF) from the control node to the sum node closes the loop, so N22 works as an integrator. V2607 (OA95) clamps the control node at about +0.3 V.

R2631 (2k26) from the control node to zero is not on the Philips circuit diagram, but it is on both board layouts. Outside Vhf, when K2604 and K2605 are open, it holds the control node at 0 V so the carrier stays off; in Vhf it halves N22's output together with R2630. That function is an interpretation, not confirmed by Philips documentation and not verified on a card.

![N26 Integrator](assets/N26_Section_Integrator.png "N26 Integrator")

### Oscillator
A Colpitts oscillator with V2601 (BC547B): L2601 (1 mH) from +15 V to the collector, C2609 (4.7 nF) from collector to emitter and C2608 (4.7 nF) from emitter to +15 V. That gives about 104 kHz (calculated; the simulation gives about 94 kHz, 25 mVpp at TP2601). R2610/R2611 (8k25/27k4) bias the base, R2612 (3k83) is the emitter resistor. The emitter drives [Amplifier 1](#amplifier-1) through C2612, and **Osc** (TP2601) through the divider R2613/R2614 (33k2/68R1) and C2610 (22 nF).

![N26 Oscillator](assets/N26_Section_Oscillator.png "N26 Oscillator")

### Amplifier 1
A current-steering stage. The carrier comes in through C2612 (10 nF) and R2615 (4k64) at the joined emitters of V2602/V2603 (BC547B), with R2618 (15k4) to -15 V as tail. V2603's base sits at about -0.17 V (R2619 178 Ω to zero, R2620 15k4 to -15 V); V2602's base gets **xControl** through R2616 (5k62), with C2613 (2.2 nF) keeping the carrier off the control line. With the control near 0 V the current flows through V2602 and the output is off; below about -0.17 V it moves to V2603, whose collector (R2617 12k1 to +15 V) is the output.

![N26 Amplifier 1](assets/N26_Section_Amplifier1.png "N26 Amplifier 1")

### Amplifier 2
The same stage again: C2614 (10 nF) into the emitters of V2604/V2605 (tail R2623 15k4), V2605's base on the same -0.17 V reference (R2624/R2625), V2604's base on **xControl** through R2621 (5k62) with C2615 (2.2 nF). The output is V2605's collector (R2622 10k). Together the two stages cover about 40 dB in 100 mV of control voltage; in the simulation the carrier is gone at 0 V on TP2602 and at its maximum (about 480 mV RMS) from -0.3 V.

![N26 Amplifier 2](assets/N26_Section_Amplifier2.png "N26 Amplifier 2")

### Output stage
V2606 (BC547B) as emitter follower: C2616 (10 nF) to the base (R2626 15k4 to zero), R2627 (154 Ω) in the collector and R2628 (2k26) to -15 V in the emitter. R2629 (154 Ω) and C2617 (21.5 nF) take the carrier (**Carrier**, TP2603) to **HFB** (pin 13), the probe line (probe socket pin 2). In Vhf, K2603B also connects it to **HFA** (pin 12), the line into N24's input network, so the PM2528 measures the carrier level.

![N26 Output stage](assets/N26_Section_OutputStage.png "N26 Output stage")

---
<!-- menu: made by a script, do not edit -->
**N26:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
