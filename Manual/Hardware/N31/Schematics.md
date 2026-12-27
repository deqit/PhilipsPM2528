# Analog Output (Expansionboard N31) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [**N31**](README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N31:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation. The reference unit doesn't have this board, so it follows the drawing. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N31 Schematics](assets/N31_Schematics.png "N31 Schematics")

## Local signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Osc** | xOSC | Oscillator, about 850 kHz. Clocks the PWM counters, the LOAD counter and the charge pump | TP3103
| **LOAD** | xLOAD_CNT | Short pulse at the start of every PWM period: loads the BCD counters and resets D3104 |
| **TC** | xTC | Terminal count of the BCD counters: low while counting down, high when they reach 0 (= the PWM signal) | TP3105
| **Vref** | xVref | 1.024 V reference, set with the **Cal** trimmer R3103 |
| **Vfilt** | xVfilt | Filtered PWM signal (R3109/C3107, R3110/C3108), input of the output buffer |
| **Digit select** | xSEL_D5, xSEL_ADD500, xSEL_20CLK, xSEL_16CLK | Switch lines from S3101, named after their function: D5 bits and period 2560 (A), +5 on the top digit (C, E, G), clock gate after 20 (D, E) or 16 clocks (F, G) |
| **Digits** | OP0-OP7, O0-O7 | Outputs of the shift registers D3101/D3102 (the selected digits) |
| **OUT** | – | Output of the buffer A3101, before R3107 | TP3102
| **-7V** | – | Negative supply for the output amplifier, made by the charge pump | TP3104

## Sections
The serial data goes into the [Receiver and digit adder](#receiver-and-digit-adder) and on to the [BCD down counters](#bcd-down-counters), which turn the selected digits into a pulse width. The [PWM switch + filter](#pwm-switch--filter) makes a DC voltage of it, and the [Output buffer](#output-buffer) drives the **HI**/**LO** jacks. The [Digit selector](#digit-selector), the [Oscillator](#oscillator), the [LOAD pulse](#load-pulse) and the [Charge pump](#charge-pump) support this.

The small violet values are the signatures of test 10 of the [dIAG28 Testrom](../../CustomFirmware/dIAG28/Test10.md). There are two sets:
- In the receiver: [part 1](../../CustomFirmware/dIAG28/Test10.md#part-1-the-receiver), with DIGIT SELECT in position C and 260 clocks per round on the rising edge of **/WR** (logic 1 = `C340`).
- In the counters, the LOAD pulse and the PWM switch: [part 2](../../CustomFirmware/dIAG28/Test10.md#part-2-the-counters), with DIGIT SELECT in position A and 2561 clocks of the board's own oscillator (logic 1 = `6009`). They're for a card with the Philips modification R3117/C3118, which isn't in the KiCad schematic.

They are the values Philips printed (one corrected: D3104 pin 2), but not measured on a real card with the dIAG28 Testrom.

### Receiver and digit adder
The shift registers D3101/D3102 (HEF4094, in cascade) take in the serial data. The clock counter D3103 (HEF4040) counts the clock pulses, and D3110A (HEF4085) closes the clock gate D3113C early: after 16 clocks in positions F/G, after 20 in D/E. The registers then hold the last 16 bits that were sent. **DLEN1** low resets D3103 and strobes the outputs of both registers.

The digit that ends up in D3101 OP4-OP7 is the top digit of the selection. It goes through the adder D3105 (HEF4008). D3110B detects a digit of 5 or more: the adder then adds 1011 instead of 0101 and drops the carry, so the top digit gets +5 modulo 10. Without C on, the adder adds 0.

In position A, the AND gates D3114 pass bits 0 and 1 of D5 to the most significant counter D3106. In all other positions D3106 gets 0.

![N31 Receiver and digit adder](assets/N31_Section_Receiver.png "N31 Receiver and digit adder")

### BCD down counters
D3106-D3109 (HEF4522) form a 4-decade down counter, clocked by **xOSC**. D3109 holds the lowest digit, D3106 the highest (only 0-3). After a **LOAD**, the counters count down from N to 0. At 0, **TC** (TP3105) goes high and stops the counters (CP1) until the next **LOAD**. So it is low for N clock pulses of every period.

![N31 BCD down counters](assets/N31_Section_BCDCounters.png "N31 BCD down counters")

### PWM switch + filter
The analog switches D3115 (HEF4066) connect the filter input to **Vref** while **TC** is low, and to 0 V while it is high. R3108 and switch D3115B invert it for the Vref switch. The two RC stages R3109/C3107 and R3110/C3108 (time constants of about 14 ms each) turn the PWM signal into its average: Vref × N / period. The ripple frequency is about 830 Hz (330 Hz in position A).

![N31 PWM switch and filter](assets/N31_Section_PWMFilter.png "N31 PWM switch and filter")

### Output buffer
A3101 (Philips OQ0051) with the dual FET V3101 (BFQ12) at its input is a unity-gain buffer, so the filter isn't loaded. **Voffset** (R3105) trims the offset of the FET pair. The output (**OUT**, TP3102) goes through R3107 (100 Ω) and C3106 to the **HI**/**LO** jacks.

The reference comes from A3101 as well: its REF pin (about 1.23 V) feeds the divider R3101, R3102 and the **Cal** trimmer R3103, which sets **Vref** to 1.024 V.

![N31 Output buffer](assets/N31_Section_OutputBuffer.png "N31 Output buffer")

### Digit selector
S3101 sets four selection lines, each with a 46k4 pull-down: **xSEL_D5** (position A), **xSEL_ADD500** (C, E, G), **xSEL_20CLK** (D, E) and **xSEL_16CLK** (F, G). Positions E and G each set two lines through the diodes V3102-V3105. Position B sets none: 24 clocks, no adder, no D5.

![N31 Digit selector](assets/N31_Section_DigitSelector.png "N31 Digit selector")

### Oscillator
Two inverters of D3112 (HEF4049) with R3111 and C3114 form an RC oscillator of about 850 kHz (**Osc**, TP3103).

![N31 Oscillator](assets/N31_Section_Oscillator.png "N31 Oscillator")

### LOAD pulse
D3104 (HEF4040) counts the oscillator pulses. D3113A and D3111 decode the end of the PWM period:
- Position A: at count 2560 (outputs O11 and O9 high)
- Other positions: at count 1024 (output O10 high)

The resulting **LOAD** pulse resets D3104 straight away (so the pulse is very short) and loads the BCD counters.

![N31 LOAD pulse](assets/N31_Section_LoadPulse.png "N31 LOAD pulse")

### Charge pump
Two inverters of D3112 drive C3101/C3102 with the oscillator signal. The diodes V3106-V3109 pump this into a negative supply of about -7 V (TP3104) for A3101, so the output can swing down to 0 V.

![N31 Charge pump](assets/N31_Section_ChargePump.png "N31 Charge pump")

---
<!-- menu: made by a script, do not edit -->
**N31:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->
