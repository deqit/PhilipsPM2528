# BCD Output (Expansionboard N34) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [**N34**](README.md)<br>
**N34:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation. The reference unit doesn't have this board, so it follows the drawing. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N34 Schematics](assets/N34_Schematics.png "N34 Schematics")

## Local signals
The signals on the connectors are listed on the [overview page](README.md#connectors). These are the local ones. N34 has no test points.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Digits** | 10E0.1 … 10E5.8 | Result digits 10⁰ to 10⁵, bits 1, 2, 4, 8 | |
| **Codes** | POL.x, FUNC.x, RANGE.x | Polarity, function code and range code bits | |
| **D5 and overload** | D3401Q5-Q7 | D5 bit 0, D5 bit 1 and the overload flag, into the 10⁵ logic | |
| **Vc** | – | High level of the outputs: +5 V (JP1) or the external supply on pin 49 (JP2) | |
| **Vexternal** | Vexternal | External +12…+15 V from socket pin 49 | |

## Sections
The [Cable connector](#cable-connector) brings the serial bus from N30. The [Serial to parallel](#serial-to-parallel) converters latch the two words; the [Digit 10⁵](#digit-10⁵) logic makes the top digit, and the [Output stage](#output-stage) puts everything on the socket. [PRINT](#print) signals new data to the outside, [START DVM](#start-dvm) lets the outside start a measurement.

The small violet values are the signatures of test 9 of the [dIAG28 Testrom](../../CustomFirmware/dIAG28/Test09.md#expected-signatures): 693 clocks per round on the rising edge of **/WR**, no QUAL (logic 1 = `5CU2`). They are the values Philips printed, but not measured on a real card with the dIAG28 Testrom. **DA1** is given without a link to pin 46. **PRINT** has no value, because its pulse falls between two clocks and the signature says nothing about it.

### Cable connector
X3401 is the flat cable to X1901 on the motherboard. It brings the serial bus from N30 (**DA0**, **CLOCK**, **DLEN2**, **DLEN3**), returns **DA1**, and passes **REM_Start** to the start optocoupler B1801. It also carries the outguard supply (+5VOG, GNDOG); the whole board runs on it.

![N34 Cable connector](assets/N34_Section_CableConnector.png "N34 Cable connector")

### Serial to parallel
Two SAA1060 converters, wired the same way: DUP (pin 7) is tied low, which selects latch A, and LOEX (pin 4) high, which gives static outputs.
- D3404 takes the **DLEN2** word. Q1-Q16 hold digits 10⁰ to 10³, in groups of four.
- D3401 takes the **DLEN3** word. Q1-Q4 are digit 10⁴, Q5-Q7 go to the 10⁵ logic, Q8 and Q9 are the polarity bits 2 and 4, Q10-Q12 the function code and Q13-Q16 the range code.

![N34 Serial to parallel](assets/N34_Section_SerialToParallel.png "N34 Serial to parallel")

### Digit 10⁵
R3402-R3404 pull Q5-Q7 up for the CMOS gates. The NOR gates of D3402 (HEF4001B) combine D5 with the overload flag:
- D3402A inverts D5 bit 0, D3402D blocks it during overload, and the two inverters D3403F/E (with pull-up R3405 between them) make bit 1.
- D3402C and D3403D make bit 2 = D5 bit 1 OR overload.
- D3402B and D3403A make bit 8 = overload.

The result is 0, 1 or 2, and 1010 on overload. The 7406 inverters (open collector) also shift the level to Vc.

![N34 Digit 10⁵](assets/N34_Section_Digit5Logic.png "N34 Digit 10⁵")

### Output stage
The five resistor networks R3414-R3418 (7 × 8k2, common pin to Vc) pull up the open-collector outputs. JP1 connects Vc to +5 V, JP2 to the external supply on pin 49. Polarity bits 1 and 8 go straight to +5 V, function bit 8 and 10⁵ bit 4 to zero.

![N34 Output stage](assets/N34_Section_OutputStage.png "N34 Output stage")

> [!NOTE]
> Fig. 7.46 draws one "8k2 to Vc" per group and doesn't say which network pin goes to which output, so the network pins in the KiCad schematic are an assumption. Also, the drawing shows no pull-up on 10⁵ bits 2 and 8 (pins 12 and 37), although they are open-collector outputs. These will be checked on a real board.

### PRINT
D3406 (HEF4528B) holds two monostables. The falling edge of **DLEN3** at the end of the transfer triggers D3406A (R3401 19k6, C3402 4n7: about 40 µs). Its falling output triggers D3406B (R3413 100k, C3403 22n: about 900 µs). D3403C inverts that into the negative **PRINT** pulse on pin 48.

![N34 PRINT](assets/N34_Section_Print.png "N34 PRINT")

### START DVM
R3411, R3410 and R3407 feed the START DVM input to the base of V3401 (BC547B). A low input switches V3401 off; its collector (pulled up by R3406) then rises:
- it clocks D3405B (HEF4013B, D = 1), whose /Q pulls **DA1** low until **DLEN2** clears it;
- through D3403B and R3408 it switches on V3402 (BC557B), which drives **REM_Start** into optocoupler B1801 on the motherboard.

![N34 START DVM](assets/N34_Section_StartDVM.png "N34 START DVM")

---
<!-- menu: made by a script, do not edit -->
**N34:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->
