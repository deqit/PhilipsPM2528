# Motherboard (N1) · Analog sheet
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [**N1**](README.md) · [N2](../N2/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N1:** [Overview](README.md) · [Main sheet](MainSheet.md) · [Digital](Digital.md) · **Analog** · [Power](Power.md) · [Switching](Switching.md) · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The schematics were redrawn in KiCad, based on the Philips documentation and the reference card. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N1 Schematics Analog](assets/N1_Schematics_Analog.png "N1 Schematics - Analog")

## Local signals
The signals to the other sheets are the hierarchical labels in the "Sheet interface" box. These are the local ones, followed by the sheet-interface signals that have a test point on this sheet.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Expander bus** | P20-P23, EXP_PROG | Data and strobe from the CPU, shared by D1701-D1703 | |
| **Chip selects** | /D1701CS, /D1702CS, /D1703CS | From the peripheral select (D1803B) on the [Digital sheet](Digital.md#peripheral-select) | |
| **Relay bits** | P40-P43, P50-P52 | D1702 port bits, level-shifted by the zeners, into the ULN2003 D1704 | |
| **Mux select** | ADCTRL_A, ADCTRL_B, ADCTRL_C | D1702 P62, P63, P61 to the level shifter D1705 | |
| **ADC test** | – | ADC TEST node: R1104 to GND1, R1105 to input Y0 of the [ADC input multiplexer](#adc-input-multiplexer) | TP1014 (ADCTest) |
| **Ground** (interface) | GND1 | Measuring ground | TP1015 (GND1) |

## Sections
The CPU drives the relays through three 8243 I/O expanders, each in its own box: [Relay drivers 1](#relay-drivers-1-d1701), [Relay drivers 2](#relay-drivers-2-d1702-d1704) and [Relay drivers 3](#relay-drivers-3-d1703). The [ADC input multiplexer](#adc-input-multiplexer) selects the signal for the ADC.

The small violet values on the expander outputs are the signatures of test 4 of the [dIAG28 Testrom](../../CustomFirmware/dIAG28/Test04.md#expected-signatures), measured at the 8243 pins with QUAL on the chip's **/CS** (pin 6). D1701 and D1702 count 64 clocks per round (logic 1 = `A70F`), D1703 48 (logic 1 = `59A4`). D1703 P4x carries no signature: test 4 doesn't write it.

All three expanders hang on the same bus (P20-P23 and **EXP_PROG**); the chip select picks one. Each expander has four 4-bit ports, P4-P7. The full list of which bit drives which relay is on the [Firmware](../../PhilipsFirmware/Ports.md#expander-ports-8243) page. Which relay is on in which function and range is on the [Switching](Switching.md) page.

### Relay drivers 1 (D1701)
D1701 drives its relays directly; a relay is on when its port bit is 0. Each coil has a BAX12A across it to catch the switch-off spike.
- P4x and P50-P52 go to the current source N23 (**N23_/I_10mA**, **N23_/I_1mA**, **N23_/I_100uA**, **N23_/I_10uA**, **N23_/OUT_DIRECT**, **N23_/MOHM**, **N23_/DIV_1M**); P72 goes to N22 (**N22_/GAIN_X1**).
- P53, P60-P63, P70, P71 and P73 drive the motherboard relays for the current shunts and the input routing: K1307, K1610, K1607, K1606, K1608, K1304 with K1305, K1605, and K1301 with K1306.

![N1 Relay drivers 1](assets/N1_Section_RelayDrivers1.png "N1 Relay drivers 1 (D1701)")

### Relay drivers 2 (D1702, D1704)
D1702 drives seven relays through the ULN2003 D1704; these relays are on when their bit is 1. The zener diodes V1701, V1708-V1711, V1720, V1721 (BZX79-B10) shift the -5 V/0 V logic levels down to the input range of the ULN2003, which runs from -15 V.

| ULN2003 | Port bit | Relay | Series R | C |
| - | - | - | - | - |
| I1/O1 | P43 | K1603 | R1705 301 | C1705 33u |
| I2/O2 | P41 | K1602 | R1704 301 | C1704 33u |
| I3/O3 | P50 | K1601 | R1703 301 | C1703 33u |
| I4/O4 | P51 | K1201 | R1702 274 | C1702 6u8 |
| I5/O5 | P42 | K1302 | R1701 274 | C1701 6u8 |
| I6/O6 | P40 | K1401 (line **K1401_DRV**, also the gate of V1401) | R1708 274 | C1710 6u8 |
| I7/O7 | P52 | K1402 | R1709 825 | C1711 6u8 |

Each coil has a series resistor with a capacitor across it: the capacitor gives the full voltage at switch-on, the resistor lowers the holding current. K1604 is the exception: P53 drives it directly, like the D1701 relays, so it is on when its bit is 0.

The other bits are logic lines: P60 **/ES_Enable** (external supply for the probe), P61-P63 the multiplexer select **ADCTRL_C/A/B**, P70 **/DH_SAMPLE**, and P71-P73 the relays on N26 (**N26_/INTEGRATE**, **N26_/VHF**, **N26_/SUM_ZERO**), which D1702 drives directly: they are on when their bit is 0. R1707 pulls **N26_/SUM_ZERO** to -5 V.

![N1 Relay drivers 2](assets/N1_Section_RelayDrivers2.png "N1 Relay drivers 2 (D1702, D1704)")

### Relay drivers 3 (D1703)
D1703 drives its relays directly, like D1701: a relay is on when its bit is 0.
- **Relays:** P51 K1609, P60 K1403, P61 K1404, P62 K1405, P63 K1406 (the AC feedback relays, with 10n across the coils of K1403-K1406), and P70-P72 K1204, K1203, K1202 (the DC divider). P73 drives K1303 and also N27 (**N27_/X1**).
- **Status inputs (port 4):** **/DATAHOLD**, the N27 **/BSY** and **/STADC**, and the CFI latch.
- **Other outputs:** P50 **N27_SEL_UD**, P52 the relay K2501 on N25 (**N25_/DIV10**), P53 **N27_/RESET**. R1706 pulls **N27_/RESET** to -5 V.

![N1 Relay drivers 3](assets/N1_Section_RelayDrivers3.png "N1 Relay drivers 3 (D1703)")

### ADC input multiplexer
D1101 (HEF4051) selects the signal that goes to the ADC (N21, **ADC_IN**). D1705 (HEF4104) shifts the select lines from the logic levels (-5 V/0 V) to the ±5 V of the multiplexer.

| Input | Signal | Used for |
| - | - | - |
| Y0 | ADC TEST (R1104/R1105) | ADC test loop (switch S1801B) |
| Y1 | Ω 2-wire, from the 0 socket via R1102 | Ω 2W |
| Y2 | N27 output (**PEAK_OUT**) via R1107 | Vpeak |
| Y3 | N25 output (**RMS_OUT**) | V AC, V DC+AC, A DC+AC, Vhf |
| Y4 NORM | N22 output (**DC_OUT**), filtered by R1101/C1101 | V DC; A DC in High Speed Mode (HSM) |
| Y5 | +2 V reference (**VREF_2V**) via R1106 | not used |
| Y6 FAST | N22 output (**DC_OUT**) via R1108, unfiltered | V DC in HSM; A DC |
| Y7 | 4-wire sense (**OHM4W_SENSE**) via R1103 | Ω 4W, °C |

![N1 ADC Mux](assets/N1_Section_ADCMux.png "N1 ADC input multiplexer")

> [!NOTE]
> The DC current function (A DC) uses the filtered and unfiltered inputs the other way round from V DC. That might be deliberate or a firmware bug. To be verified on the instrument.

---
<!-- menu: made by a script, do not edit -->
**N1:** [Overview](README.md) · [Main sheet](MainSheet.md) · [Digital](Digital.md) · **Analog** · [Power](Power.md) · [Switching](Switching.md) · [PCB](PCB.md)
<!-- /menu -->
