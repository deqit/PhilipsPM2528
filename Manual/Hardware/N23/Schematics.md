# Current Source (Expansionboard N23) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [**N23**](README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N23:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation and the reference card. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N23 Schematics](assets/N23_Schematics.png "N23 Schematics")

## Local signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Source** | – | Current source node at V2301 (R2306, R2307, R2323) | TP2305
| **Ladder** | – | Common node of the ladder taps, at the relay contacts | TP2303
| **200Ω** | – | Ladder tap for the 200 Ω range (K2301) | TP2301
| **Shunt** | – | Top of the MΩ shunt R2326 + R2327 (K2306) | TP2304

## Sections
The [Current source](#current-source) drives its current through the [Range ladder](#range-ladder), where the relays pick the tap and with it the current. In the [MΩ ranges](#mω-ranges) a shunt takes most of it, and the [Output](#output) relay passes the result to **Iout**.

### Current source
A2301 (LM208) and V2301 (BC557B) form a Howland current source. A2301 holds the voltage between the **Source** node (TP2305, V2301's emitter) and the selected ladder tap at 2 × **+2VRef** = 4 V: R2306 (402k) against R2303 (200k) plus R2301/R2302 (487 Ω each). R2305 (200k) and **Rout** (R2304, 1K5) to measuring zero balance the bridge, so the output resistance gets as high as possible. R2307 (38k3) from +15 V gives V2301 a minimum current; R2322 and R2323 (200 Ω each) are the first 400 Ω of the ladder.

The jumpers **A** (JP2302) and **B** (JP2301) short R2301 and R2302. Each one changes all currents by about 0.24 % (487 Ω / 200 kΩ), a coarse step for when the ladder trimmers run out of range. Both are drawn open.

![N23 Current source](assets/N23_Section_CurrentSource.png "N23 Current source")

### Range ladder
The ladder runs from the **Source** node to the + input of A2301. The relays K2301-K2304 connect one of its taps to the common node (TP2303); from the source node to the taps it is 400 Ω, 4 kΩ, 40 kΩ and 400 kΩ, which gives 10 mA, 1 mA, 100 µA and 10 µA at 4 V. Each tap has a trimmer across a small resistor in the chain to set its decade:

| Relay | Tap | Trimmer | Across |
| - | - | - | - |
| K2301 | 200 Ω (TP2301) | R2321 (33 Ω) | R2320 (2.15 Ω) |
| K2302 | 2000 Ω | R2317 (220 Ω) | R2316 (21.5 Ω) |
| K2303 | 20 kΩ | R2313 (2k2) | R2312 (215 Ω) |
| K2304 | 200 kΩ | R2309 (22k) | R2308 (2k15) |

The rest of the chain carries almost no current: it only leads the tap voltage to A2301.

![N23 Range ladder](assets/N23_Section_RangeLadder.png "N23 Range ladder")

### MΩ ranges
For the MΩ ranges, K2306 connects the common node to the shunt R2326 + R2327 (901 Ω) to measuring zero (TP2304). Only a small part of the current flows on to **Iout**:
- through R2328-R2330 (about 9.01 MΩ): divided by 10⁴, for 200 MΩ and 2000 MΩ. Trimmer **R2328** (100k) sets it.
- with K2307 closed, also through R2331-R2333 (about 1 MΩ) in parallel: divided by 10³, for 2000 kΩ and 20 MΩ. Trimmer **R2331** (4k7) sets it.

Seen from the output, this is a weak voltage source (0.09 V behind 0.9 MΩ or 9 MΩ), not a current source. See [Operation](Operation.md) for what that means for the full-scale voltage.

![N23 MΩ ranges](assets/N23_Section_MOhmRanges.png "N23 MΩ ranges")

### Output
K2305 connects the common node straight to the output in the low ranges. In the MΩ ranges it stays open and the current reaches **Iout** through the [MΩ dividers](#mω-ranges).

**Filter:** C2305 (1.33 nF) connects the output node to pin 17, which the Philips drawing labels "FILTER N22/15": the output of the DC amplifier N22. In the Ω ranges N22 runs at ×1, so its output follows the measured voltage. The capacitor then carries no DC current and doesn't slow down the settling, but hum and noise on the test leads see a low impedance. This is an interpretation, not confirmed by Philips documentation; the link on the motherboard is still to be verified.

**Protection:** R2324 (330 Ω, 4 W) and the PTC R2325 (100 Ω cold) sit in series with the output. V2309 (BC337, base and collector tied) clamps the node behind them at about +0.6 V against positive voltage on the Ω input. With the normal negative output it stays off.

![N23 Output](assets/N23_Section_Output.png "N23 Output")

---
<!-- menu: made by a script, do not edit -->
**N23:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
