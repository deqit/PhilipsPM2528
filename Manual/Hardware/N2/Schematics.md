# Display Unit (N2) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [**N2**](README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N2:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation and the reference card. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N2 Schematics](assets/N2_Schematics.png "N2 Schematics")

## Local signals
The signals on the connector are listed on the [overview page](README.md#connector). These are the local ones. N2 has no test points.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Expander ports** | D201.P40 … D201.P73 | D201 ports 4-7: keyboard columns and rows, trigger and mode LEDs | |
| **Expander ports** | D202.P40 … D202.P73 | D202 ports 4-7: unit and function decoders, sign lamps, decimal points | |
| **Expander select** | – | D212A outputs 0A and 1A, into /CS of D201 and D202 | |
| **Digit clocks** | – | D213 outputs, into CP of D204/D205, D206/D207, D208 and D209 | |
| **-5Vdisp** | -5Vdisp | Display supply from A201 | |

## Sections
X1 is the [connector](#connector) to the motherboard (X201 there). The [I/O expanders](#io-expanders) drive the indicators and scan the keys; the [Digit clock select](#digit-clock-select) steers **PROG** to the shift registers of the [7-segment displays](#7-segment-displays). The [Indicators](#indicators) and the [Switch matrix](#switch-matrix) hang on the expander ports. [Power](#power) makes the display supply.

### Connector
X1 brings the expander bus P20-P23 with its strobe **PROG**, the device-select bits P24/P25 and the two peripheral selects **/PS1**, **/PS2** from the motherboard. **/INTX** goes back to the interrupt controller. The board runs on the unregulated -10 V (pin 8) against supply zero ▽2 (pin 9).

![N2 Connector](assets/N2_Section_Connector.png "N2 Connector")

### I/O expanders
D201 and D202 (8243) share P20-P23 and **PROG**. D212A (HEF4556B, 1-of-4 decoder) decodes P24/P25 into their chip selects while **/PS1** is low: code 00 selects D201, code 01 selects D202. Outputs 2A and 3A are unused. R201 pulls **/INTX** up; a pressed key pulls it low. All 32 port lines go over the bus to the displays, indicators and keys.

The small violet values on the port lines are the signatures of test 2 of the [dIAG28 Testrom](../../CustomFirmware/dIAG28/Test02.md#expected-signatures), measured at the 8243 pins with QUAL on the chip's **/CS** (pin 6). D201 counts 48 clocks per round (logic 1 = `59A4`), D202 64 (logic 1 = `A70F`). D201 P5x carries no signature: test 2 doesn't write it.

![N2 I/O expanders](assets/N2_Section_IOExpanders.png "N2 I/O expanders")

### Digit clock select
D212B decodes P24/P25 while **/PS2** is low. Its outputs are active low, so the OR gate of the selected group (D213) passes **PROG**; the other three stay high.

| P25 P24 | D212B | Gate | Clocks | Digits |
| - | - | - | - | - |
| 0 0 | 0B | D213C | D204, D205 | H201, H202 |
| 0 1 | 1B | D213D | D206, D207 | H203, H204 |
| 1 0 | 2B | D213A | D208 | H205 |
| 1 1 | 3B | D213B | D209 | H206 |

![N2 Digit clock select](assets/N2_Section_ClockSelect.png "N2 Digit clock select")

### 7-segment displays
Each digit has a 74LS164 shift register. At each clock pulse it takes the bit on P20 (DSB, 1 = segment off). D204/D205 and D206/D207 are chained through Q7, so the first two groups load 16 bits. R214-R255 (300 Ω) limit the segment current of the common-anode HP5082-7750 displays. The decimal points of H202-H205 are driven from D202 port 7 through R210-R213 (274 Ω).

![N2 7-segment displays](assets/N2_Section_Display.png "N2 7-segment displays")

### Indicators
D211 and D210 decode the unit and the function, D203 drives the sign lamps and the REM lamp.

![N2 Indicators](assets/N2_Section_Indicators.png "N2 Indicators")

### Switch matrix
The diodes stop a pressed key from shorting two column lines.

The function and mode LEDs (H301-H310, H390-H395) sit inside the keys and shine through a small window in the key cap. Only UP and DOWN have no LED.

![N2 Switch matrix](assets/N2_Section_Keyboard.png "N2 Switch matrix")

### Power
A201 (µA7905) makes the display supply (**-5Vdisp**) from the unregulated -10 V of the motherboard, so the display current doesn't load the logic supply. C204-C214 decouple the ICs, V206 protects the -5 V rail against a positive voltage. The supply pins of D212 and D213 are drawn here as separate units.

![N2 Power](assets/N2_Section_Power.png "N2 Power")

---
<!-- menu: made by a script, do not edit -->
**N2:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->
