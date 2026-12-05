# Peak Detector (Expansionboard N27) · Schematics
N27 › [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)

> [!NOTE]
> I copied and redrew the schematics and PCB in KiCad, using the Philips docs and the real card as a reference. There might be a few small differences since I tweaked them to match my PM2528. You’ll find the KiCad files in other parts of this repo.

## Full schematic
![N27 Schematics](assets/N27_Schematics.png "N27 Schematics")

## Internal signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones, plus the test points on edge connector signals.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Low peak** | xLow | Output of A2701, the low peak (Ǔ) path | |
| **High peak** | xHigh | Output of A2702, the high peak (Û) path | |
| **PeakIn** | xPeakIn | The selected amplifier output, input of the comparator A2703 | TP2701
| **Comp** | xComp | Output of the comparator A2703; its pulses trigger the busy timer | |
| **OUT** | OUT | The held peak value (edge connector) | TP2703
| **0Vmeas** | GND1 | Measuring zero (▽1 via ▽5, pin 19) | TP2702

Net names starting with **x** are internal signals of the card.

## Sections
The signal runs from IN through the [Input amplifiers](#input-amplifiers) and the [Peak select](#peak-select) switch to the [Peak detector](#peak-detector), which charges the hold capacitor C2712. The [Buffer](#buffer) puts the held value on OUT and feeds it back to the comparator. The [Reset](#reset) circuit empties C2712 before a reading, and [Busy / Start ADC](#busy--start-adc) tells the CPU when the peak is stable.

### Input amplifiers
R2705 (90k9) and R2704 (10k1) divide the input by 10; relay K2701 (**X10**) shorts R2705, so the input passes at full size. The firmware has X10 on in all ranges except the highest. A2701 amplifies without inverting (low peak, Ǔ), A2702 inverts (high peak, Û). Each has a **Gain** and an **Offset** trimmer. The back-to-back zeners V2717/V2718 between the two outputs limit the signal. The outputs leave as **xLow** and **xHigh**.

![N27 Input amplifiers](assets/N27_Section_InputAmplifiers.png "N27 Input amplifiers")

### Peak select
The switches D2701C (xLow) and D2701A (xHigh) pass one of the two amplifier outputs to **xPeakIn** (TP2701). **SEL_UD** from the CPU (0/5 V) goes through the level shifter D2703 (HEF4104), which drives the switches between the -5 V and +5 V rails: O0 enables D2701C, /O0 enables D2701A. So SEL = 1 selects the low peak (Ǔ) and SEL = 0 the high peak (Û), which matches the firmware (Vpeak high: SEL = 0).

![N27 Peak select](assets/N27_Section_PeakSelect.png "N27 Peak select")

### Peak detector
A2703 (LM311) compares **xPeakIn** with the held value **OUT**. V2709 (BC559) is a current source of about 1.1 mA (V2711 6.2 V zener, R2726 4k87; calculated). While the input is below OUT, A2703's output (**xComp**) is low and takes that current through V2706. When the input rises above OUT, the output goes high and the current charges the hold capacitor C2712 (162 nF) through V2707, until OUT has caught up. V2710 and V2712 (3.6 V zener) limit the charging node. R2718 (33M), fed from the divider R2721/R2720 on OUT, adds a small current to the hold node, probably to compensate the leakage.

![N27 Peak detector](assets/N27_Section_PeakDetector.png "N27 Peak detector")

### Buffer
The dual FET V2716 (ON527) and A2704 (LF355) form a follower with a very high input impedance: one FET has its gate on C2712, the other on **OUT**, and A2704 drives OUT until both source voltages (R2730/R2731, 48k7 to -15 V) are equal. So OUT follows the held voltage without discharging C2712. TP2703 is on **OUT**.

![N27 Buffer](assets/N27_Section_Buffer.png "N27 Buffer")

### Reset
**/RESET** from the CPU (active low, about 5 ms on the Philips drawing) switches V2715 (BC559) on through R2722/R2723 (5k62), which switches V2714 (BC547) on through R2724 (48k7). V2714 then pulls the hold node through R2728 (22R6) and V2713 down and empties C2712 (time constant about 4 µs). At rest, R2729 (22k6 to +15 V) keeps V2713 blocked.

![N27 Reset](assets/N27_Section_Reset.png "N27 Reset")

### Busy / Start ADC
Each time the comparator acts, the pulse on **xComp** reaches the monostable D2702A (HEF4528) through C2711 (5.6 pF) and R2719 (100k) and starts it again; its output is **/BSY**. When the comparator has been quiet long enough, /BSY ends and triggers D2702B, which gives the **/STADC** pulse (about 60 ms on the Philips drawing): the peak is captured and the CPU can start a conversion.

![N27 Busy and Start ADC](assets/N27_Section_BusyStartADC.png "N27 Busy and Start ADC")

---
N27 › [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
