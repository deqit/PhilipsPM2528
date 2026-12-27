# AC Amplifier (Expansionboard N24) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [**N24**](README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N24:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation and the reference card. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N24 Schematics](assets/N24_Schematics.png "N24 Schematics")

## Local signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Chopper** | xChopper | Chopper clock (D2401 Q, pin 10), about 27 Hz, 0/-5 V. Drives the demodulator and the spike compensation | TP2401
| **/Chopper** | x/Chopper | Inverted chopper clock (D2401 /Q, pin 11). Drives the chopper V2401 | |
| **Demod** | – | Output of the demodulator V2402 | TP2402
| **OffsetCorr** | – | Offset correction (C2407), through R2424 to gate 2 of V2404 | TP2403
| **DriverBias** | – | Gate of V2410: the output of the input amplifier | TP2404
| **Chopper Amp** | – | Output of the chopper amplifier A2401 | TP2406

## Sections
The wideband amplifier runs from **IN** to **OUT** through the [Input amplifier](#input-amplifier), the [Driver](#driver) and the [Output stage](#output-stage). The offset servo ([Chopper](#chopper) to [Demodulator](#demodulator)) is drawn the same way as on [N22](../N22/Schematics.md#chopper).

### Input amplifier
**IN** goes through C2411 (330 nF) to gate 1 of the dual FET V2404 (BFQ14); R2417 (10M) to zero sets its DC level. The sources share the tail resistor R2423 (46k4 to -15 V) through **Ioff** (R2422, 150 Ω), which balances the pair. Gate 2 gets the offset correction from the [Demodulator](#demodulator) through R2424 (10k).

The drains (R2418/R2419, 46k4 to +15 V, with C2412 150 pF between them) drive the emitter followers V2405/V2406 (BC547B, R2420/R2421 8k25). These drive the PNP pair V2407/V2408 (BC557B, R2425 2k74 from +15 V). The collector of V2408 (R2426 1k78 to -15 V, R2427/C2414 to zero) is the output of this stage. It goes straight to the [Driver](#driver) (a wire bridge on the PCB).

![N24 Input amplifier](assets/N24_Section_InputAmplifier.png "N24 Input amplifier")

### Driver
The BF199 pair V2411/V2412 gets two inputs:
- V2409 (BFW11) takes the input signal straight from the node behind C2411, through C2415 (15 pF): a fast path for high frequencies. R2428 (10M) and the divider R2429/R2430 set its DC level.
- V2410 (BFW11) takes the output of the [Input amplifier](#input-amplifier) (**DriverBias**, TP2404): the accurate path for low frequencies.

V2413 (BC547B) is the tail current source of the pair: V2417 (BZX79-C3V0) and R2439 (215 Ω) set about 11 mA (calculated). The collector loads are R2433 (2k61, through the 2 V zener V2418) and R2434 (2k37) to +15 V; C2416/R2432 (12 pF/205 Ω) between the collectors shape the frequency response. The collector of V2411 drives the [Output stage](#output-stage).

![N24 Driver](assets/N24_Section_Driver.png "N24 Driver")

### Output stage
V2415 (BF199, NPN) and V2416 (BF324, PNP) are complementary emitter followers, with 71R5 base resistors (R2440/R2441) and emitter resistors (R2443/R2444) to **OUT** (TP2407). The 2 V of V2418 in the [Driver](#driver) sits between their bases and keeps both conducting; C2417 (10 nF) bypasses it. R2442/C2418 (2R15/560 pF) from the driver node to **OUT** shape the frequency response. C2419/C2420 (6.8 nF) decouple the supplies.

![N24 Output stage](assets/N24_Section_OutputStage.png "N24 Output stage")

### Chopper
**IN** also goes through the low-pass R2401 (1M) / C2401 (22 nF, τ = 22 ms) and R2402 (95k3) to the chopper V2401 (BSV81), which shorts the signal to zero about 27 times per second (clock **/Chopper**). The **Voff** trimmer R2406 (220k between ±15 V) injects up to ±22 µA through R2405 (681k) into the chopper's source resistor R2404 (15.4 Ω), which gives about ±0.34 mV of offset correction (calculated).

![N24 Chopper](assets/N24_Section_Chopper.png "N24 Chopper")

### Spike compensation
**Spike** (R2415, 1k) taps a divider on **xChopper**, the opposite clock phase of the chopper drive: R2414 (17k8), R2415, R2416 (1k21) and R2412/R2445 (1k05 each) to zero. C2402 (8p2) feeds that into the chopper input to cancel the switching spikes of V2401. The jumpers A and B (JP2401/JP2402) short R2412/R2445 to select the trim range.

![N24 Spike compensation](assets/N24_Section_SpikeCompensation.png "N24 Spike compensation")

### Chopper amplifier
C2403 (33 nF) couples the chopped signal to A2401 (LM308); R2407 (1M) to zero sets its DC level and R2403/C2404 (9k53/220 pF) filter it. R2408 (681k) and R2409 (2k74) set a gain of about 250× (**Chopper Amp**, TP2406). C2405 (3.9 pF) is the frequency compensation of the LM308. Unlike on N22, R2409 goes straight to zero, so the DC gain is 250× as well.

![N24 Chopper amplifier](assets/N24_Section_ChopperAmplifier.png "N24 Chopper amplifier")

### Demodulator
C2406 (220 nF) couples the amplified square wave to R2410 (15k4). The synchronous demodulator V2402 (BFW13), driven by **xChopper**, shorts the junction (**Demod**, TP2402) to zero in step with the chopper and turns the signal back into DC. R2411 (1M) and C2407 (22 µF) filter the result (**OffsetCorr**, TP2403) and feed it through R2424 (10k) to gate 2 of V2404.

![N24 Demodulator](assets/N24_Section_Demodulator.png "N24 Demodulator")

### Oscillator
D2401 (HEF4047) runs as an astable at about 27 Hz (R2413 634k, C2408 13.3 nF; calculated). There is no frequency trimmer, unlike **Fchop** on N22. D2401 runs between zero (▽3) and the -5 V rail, so the clock swings 0/-5 V; C2413 (10 nF) decouples it. Q (pin 10) is **xChopper** (TP2401) for the demodulator and the spike compensation, /Q (pin 11) is **/Chopper** for the chopper.

![N24 Oscillator](assets/N24_Section_Oscillator.png "N24 Oscillator")

### Crest Factor Indicator
BAV45 diodes (V2419/V2420) and BAW62 diodes (V2421/V2422) from **IN**, and BZX79-B8V2 zeners (V2423/V2424) to **OUT**, form a clamp network; R2447/R2448 (15k4 from ±15 V) bias it. The two halves of A2402 (LM393) compare the clamp nodes with about ±0.5 V (R2450-R2453). Their open-collector outputs are wired together on **CFI**, with R2449 (46k4) and C2425 (39 pF): when the amplifier runs out of headroom, one of them trips and pulls **CFI** down.

![N24 Crest factor indicator](assets/N24_Section_CrestFactor.png "N24 Crest factor indicator")

---
<!-- menu: made by a script, do not edit -->
**N24:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->
