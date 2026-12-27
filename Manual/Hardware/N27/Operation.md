# Peak Detector (Expansionboard N27) · Operation
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [**N27**](README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N27:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

> [!NOTE]
> The description below is based on the schematics, the Philips documentation and the firmware.

## Block diagram
```mermaid
flowchart LR
    IN(["IN (pin 7)<br/>from N24"]) --> DIV["Divider ÷10<br/>K2701: /X1"]
    DIV --> A2701["A2701<br/>(Ǔ, low peak)"]
    DIV --> A2702["A2702 inverting<br/>(Û, high peak)"]
    A2701 --> SW["D2701 switch<br/>SEL"]
    A2702 --> SW
    SW --> DET["Peak detector<br/>A2703 + C2712"]
    DET --> BUF["Buffer<br/>V2716 + A2704"]
    BUF --> OUT(["OUT (pin 12)<br/>to ADC"])
    BUF -- "feedback" --> DET
    RES(["/RESET (pin 14)"]) --> DET
    DET --> MONO["Monostables D2702"]
    MONO --> BSY(["/BSY, /STADC<br/>(pins 15, 16)"])
```

## A measurement from the Peak Detector's perspective

### Step 1: reset
- The firmware pulls **/RESET** low for about 10 ms before each peak reading. V2715/V2714 then discharge the hold capacitor C2712 through R2728.
- The firmware sets **SEL**: 0 for the high peak, 1 for the low peak. In the amplitude function (Û - Ǔ) it measures both, one after the other.

### Step 2: capturing the peak
- The selected amplifier output goes to the comparator A2703. As long as the input is higher than the held value, A2703 charges C2712 further.
- Every time the comparator acts, the monostable D2702A starts again and keeps **/BSY** active.

### Step 3: the peak is stable
- When the comparator has been quiet for a while, D2702B gives a **/STADC** pulse: the peak is captured and stable (about 60 ms on the Philips drawing).
- The CPU starts a conversion of **OUT**. With manual or external start, the firmware also reads **/BSY**: if the board is still busy, it discards the reading and waits for the next **/STADC**.

---
<!-- menu: made by a script, do not edit -->
**N27:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
