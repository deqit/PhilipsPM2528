# DC Amplifier (Expansionboard N22) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [**N22**](README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N22:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation and the reference card. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N22 Schematics](assets/N22_Schematics.png "N22 Schematics")

## Local signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **/Chopper** | x/Chopper | Chopper clock to V2205 (D2201 /Q), about 325 Hz, 0/-5 V | TP2201
| **Demod** | – | Output of the synchronous demodulator V2212 | TP2202
| **Chopper Amp** | – | Output of the chopper amplifier A2202 | TP2203

## Sections
**HI** runs through the [Input protection](#input-protection) into the [Input amplifier](#input-amplifier), whose output goes through the [Gain switch](#gain-switch) to the ADC. The [Offset current](#offset-current) source feeds its FET pair. The chopper channel ([Chopper](#chopper), [Chopper amplifier](#chopper-amplifier) and [Demodulator](#demodulator), clocked by the [Oscillator](#oscillator)) measures the offset and corrects the input amplifier; the [Spike compensation](#spike-compensation) cancels the switching spikes of the chopper.

### Input protection
Low-leakage BAV45 diodes (V2203/V2204) clamp **HI** to a node near zero (R2212, 909 Ω). BAW62 diodes (V2207/V2208) with BZX79-C3V6 zeners (V2209/V2210) reference that node to the amplifier output; R2223 and R2224 (20k5 from ±15 V) bias the diode-zener junctions.

![N22 Input protection](assets/N22_Section_InputProtection.png "N22 Input protection")

### Input amplifier
**HI** goes through C2201 (470 nF, with R2201 681k to zero) to gate 1 of the dual FET V2201 (BFQ10). The drains, loaded by R2205 and R2221 (48k7 to +15 V), drive A2201. The amplifier has its own local loop (R2228 4M7 / R2225 196 Ω, with R2211 and C2205). Gate 2 gets the offset correction from the [Demodulator](#demodulator).

![N22 Input amplifier](assets/N22_Section_InputAmplifier.png "N22 Input amplifier")

### Offset current
V2206 is the tail current source of the FET pair: the zener V2202 (4.7 V, fed by R2203 and filtered by R2206/C2204) and R2215 (9k53) set about 0.43 mA, so about 0.21 mA per FET. **Ioff** (R2214) splits it over the two sources (R2207/R2219, 82R5 each) and balances the pair by about ±21 mV, so the second gate sits near 0 V.

![N22 Offset current](assets/N22_Section_OffsetCurrent.png "N22 Offset current")

### Gain switch
The output of A2201 is **HIOUT1** (TP2204); through R2235 (100 Ω) it is also **HIOUT2**, the signal to the ADC. The feedback divider R2233 (14k7) + R2232 (**Gain ×10** trim) goes to **LO**, and R2234 (1k96) connects **LO** to zero. K2201 and K2202 short **HIOUT1** and **HIOUT2** to **LO**: closed = ×1, open = ×10. The [Switching](Switching.md) page lists the relay states per function and range. Two back-to-back BZX87-C5V1 zeners (V2213/V2214) clamp the output.

![N22 Gain switch](assets/N22_Section_GainSwitch.png "N22 Gain switch")

### Chopper
**HI** also goes through the low-pass R2202/C2202 and R2204 to the chopper V2205 (BSV81), which shorts the signal to zero about 325 times per second (clock **/Chopper**). The **Voff** trimmer R2217 injects ±15 µA through R2238 into the chopper's source resistor R2213 (2.05 Ω), which gives about ±30 µV of offset correction.

![N22 Chopper](assets/N22_Section_Chopper.png "N22 Chopper")

### Chopper amplifier
C2207 couples the chopped signal through the filter L2201/C2217 to A2202 (R2222 1M1 sets its DC level). R2226 (100k) and R2227 (100 Ω, with C2210) give a gain of about 1000× for the chopped signal and ×1 at DC.

![N22 Chopper amplifier](assets/N22_Section_ChopperAmplifier.png "N22 Chopper amplifier")

### Demodulator
C2211 couples the amplified square wave to R2229. The synchronous demodulator V2212 (BFW13), driven by **xChopper**, shorts the junction to zero in step with the chopper and turns the signal back into DC. R2231 (681k) and C2212 (4.7 µF) filter the result and feed it to gate 2 of V2201.

![N22 Demodulator](assets/N22_Section_Demodulator.png "N22 Demodulator")

### Spike compensation
**Spike** (R2209) taps a divider on **xChopper**, the opposite clock phase of the chopper drive: R2208 (20k5), R2209, R2210 (1k47) and R2237/R2236 (1k27 each) to zero. C2203 (8p2) feeds that into the chopper input to cancel the switching spikes of V2205. The jumpers A and B (JP2201/JP2202) short R2237/R2236 to select the trim range.

![N22 Spike compensation](assets/N22_Section_SpikeCompensation.png "N22 Spike compensation")

### Oscillator
D2201 (HEF4047) runs as an astable at about 325 Hz (**Fchop** R2216, with R2220 and C2206). Q (pin 10) is **xChopper** for the demodulator and the spike compensation, /Q (pin 11) is **/Chopper** for the chopper (TP2201). D2201 runs between ▽5 and about -5.6 V (V2211 BZX79-C5V6, R2230 from -15 V, C2209), so the clock swings 0/-5 V.

![N22 Oscillator](assets/N22_Section_Oscillator.png "N22 Oscillator")

---
<!-- menu: made by a script, do not edit -->
**N22:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
