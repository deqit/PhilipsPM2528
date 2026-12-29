# Motherboard (N1) · Main sheet
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [**N1**](README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N1:** [Overview](README.md) · **Main sheet** · [Digital](Digital.md) · [Analog](Analog.md) · [Power](Power.md) · [Switching](Switching.md) · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The schematics were redrawn in KiCad, based on the Philips documentation and the reference card. You'll find the KiCad files in other parts of this repo.

## Sheets
The motherboard is drawn on four sheets:

| Sheet | Contents |
| - | - |
| Main sheet | Card sockets, input terminals, divider and shunts, AC amplifier networks, probe socket and data hold |
| Digital | CPU, EPROMs, decoding, counter, interrupt controller, mains sync |
| Analog | Relay drivers (the three 8243 expanders), ADC input multiplexer |
| Power | Transformer, rectifiers and regulators |

## Full schematic
![N1 Schematics](assets/N1_Schematics.png "N1 Schematics - main sheet")

## Local signals
The card sockets and the other sheets are connected through these nets.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Input** | – | V/Ω input after the jack, to the AC amplifier and the divider | TP1401 (ACin) |
| | – | A input after the fuse F1601 | TPA (Ainput) |
| | – | 0 input (N22 LO side) | TPG (0Vinput) |
| **DC amplifier** | N22_HI, N22_LO | Input of the DC amplifier N22 | |
| | N22_HIOUT1 | N22 output, back to the current shunts and the probe | |
| **Current source** | N23_Iout | Output of the current source N23 | TP1302 (**N23_Iout**) |
| **AC amplifier** | N24_IN, N24_OUT, N24_CFI | Input, output and crest-factor flag of N24 | |
| **HF unit / probe** | N26_HFA, N26_HFB, N26_0Vprobe, N26_DataHold | Probe lines between X1, N26 and the motherboard | |
| | +Vprobe, -Vprobe | Supply for the probe | |

## Sections
The [Plug-in cards](#plug-in-cards), the [Outguard connector](#outguard-connector) and the [Display connector](#display-connector) connect the boards; the [Power connector](#power-connector) brings in the logic winding of the transformer. The [input terminals](#input-terminals-and-a-input-protection) feed the [V/Ω input and divider](#vω-input-and-divider) and, through the [A input protection](#input-terminals-and-a-input-protection), the [Current shunts](#current-shunts). [Routing to N22](#routing-to-n22) and [I offset](#i-offset) also end at the DC amplifier. The [AC amplifier input](#ac-amplifier-input) and [AC Gain](#ac-gain) are the networks around N24; [CFI input](#cfi-input) takes its crest-factor flag. The [Probe socket](#probe-socket) with [External supply](#external-supply) and [Data hold](#data-hold) serves the probes, and the [I/O backpanel](#io-backpanel) connects the jacks on the back panel.

### Plug-in cards
Each expansion board plugs into its own 19-pin socket (X20-X27, X30, X31). The pinout of each card is described on the card's own page. Analog cards get 0 V, -5 V, -15 V, +15 V and +5 V on pins 1-5. N31 is an outguard board and gets the isolated outguard supply instead.

![N1 Plug-in cards](assets/N1_Section_PlugInCards.png "N1 Plug-in cards")

### Outguard connector
The IEC interface (N32) or the BCD output (N34) isn't a plug-in card: it connects with a 10-way flat cable to X1901. On the motherboard, X1901 is wired to the option bus of the N30 socket (**DA0**, **DA1**, **CLOCK**, **DLEN2**, **DLEN3**) and to the outguard supply; its pin 8 (**REM_Start**, STDO in the Philips drawings) goes to the start optocoupler B1801.

![N1 Outguard connector](assets/N1_Section_OutguardConnector.png "N1 Outguard connector")

### Display connector
X201 is the 14-way connector to the display unit N2 (X1 there). It carries the expander bus P20-P23 with its strobe **PROG**, the device-select bits P24/P25 and the peripheral selects **/PS1**, **/PS2** to N2; **N2_/INTX** (pin 6), the key interrupt, comes back to the interrupt controller. Pin 8 gives N2 the unregulated supply -10VUNREG and pin 9 supply zero ▽2. Pins 7 and 10 are not used.

![N1 Display connector](assets/N1_Section_DisplayConnector.png "N1 Display connector")

### Power connector
X1004 takes the logic winding TR1D: its ends TR1.13 (pin 4) and TR1.15 (pin 5) go to the rectifiers of the [logic supply](Power.md#logic-supply--5-v--10vunreg) and to the [mains sync](Digital.md#mains-sync-and-status-port); the centre tap TR1.14 (pin 1) and pin 3 are on ▽2. Pin 2 is not used.

![N1 Power connector](assets/N1_Section_PowerConnector.png "N1 Power connector")

### Input terminals and A input protection
- **A input:** fused by F1601 (2.5 A); TPA sits right behind the fuse.
- **Overload crowbar:** if the voltage across the shunt gets too high, V1601/V1602 fire the triac V1603. The triac shorts the A input to 0, so the fuse blows instead of the shunts burning.
- **0 input:** goes to N22 LO, the foot of the divider and the shunt R1604 (TPG).
- **GUARD:** connected to the inner shell around the PCB and the transformer screen. There's no internal link to 0 or earth; the link between the GUARD and 0 sockets is fitted on the outside.

![N1 Input terminals and A input protection](assets/N1_Section_AInput.png "N1 Input terminals and A input protection")

### V/Ω input and divider
- **V/Ω input:** the high-voltage input. Relay K1401 sends it to the AC amplifier, K1201 (through R1205) straight to N22 HI and K1302 connects the current source N23 to it.
- **Divider R1201 (OM503):** a thick-film divider network. K1202-K1204 pick the tap for the DC ranges; R1202-R1204 are the trimmers. K1303 ties pin 13 to measuring zero. The last resistor (9.98 kΩ, pins 13 and 14) is then part of the feedback of N22, which needs it for its gain of 10 (see [N22 Operation](../N22/Operation.md#gain)).

![N1 V/Ω input and divider](assets/N1_Section_InputDivider.png "N1 V/Ω input and divider")

### Current shunts
K1601-K1603 select the taps of shunt R1604, so each mA range gives a usable voltage; K1604 passes it (through R1605) to N22 HI. For the µA ranges, K1606-K1608 and K1610 connect N22's output (**N22_HIOUT1**) to R1608-R1614, and K1605 passes the voltage at R1615 to N22 HI. K1304/K1305 tie the shunt networks to measuring zero, K1609 ties N22 LO (the 0 socket) to it. Both paths reach N22 HI through R1607 (20k5).

> [!NOTE]
> **R1615:** the Philips drawing (Fig 7.4) gives 5k11, the parts list 5K9. The reference unit has 5.9 kΩ, so the schematic shows 5k9. The ordering code in the parts list is the one of R1614; the one in the schematic is from R2109 and R2111, the same resistor on N21. The value has no influence on the accuracy of the µA ranges.

![N1 Current shunts](assets/N1_Section_CurrentShunts.png "N1 Current shunts")

### I offset
The front-panel trimmer R1207 (100k, between +15 V and -15 V) cancels the input offset current of the DC amplifier. R1208 (1M) and R1209 (51R1 to measuring zero) divide the wiper voltage by about 20 000, to at most ±0.77 mV. R1210 (10M) turns that into a current of up to about ±77 pA into N22 HI. The owner's manual (section 2.1.1) gives the offset current at the input as < 10 pA, which "can be set to zero on front panel".

> [!NOTE]
> R1210 also puts 10 MΩ between N22 HI and measuring zero, while the manual gives > 1 GΩ input impedance on the 200 mV and 2000 mV ranges. The drawing (Fig 7.4) and the parts list both give 10M, so this still needs a check on the instrument.

![N1 I offset](assets/N1_Section_IOffset.png "N1 I offset")

### Routing to N22
- **K1301** connects the current source output (**N23_Iout**) to the probe line **N26_HFB** (X1 pin 2).
- **K1306** connects N22's output (**N22_HIOUT1**) to the probe's 0 V line (**N26_0Vprobe**).
- **K1307** connects +Vprobe, the 4-wire sense line, through R1301 to N22 HI.

![N1 Routing to N22](assets/N1_Section_RoutingN22.png "N1 Routing to N22")

### AC amplifier input
The AC amplifier itself sits on N24, but its input resistor and its feedback networks are on the motherboard. N24 is an inverting amplifier with an input resistance of R1404 + R1405 = 1.112 MΩ.
- K1402 bridges the input capacitor C1401 (with R1402) for the V DC+AC and Vpeak high/low functions; the others are AC coupled.
- V1401 (BSV79) connects the line **N26_HFA** to the amplifier input. It conducts only when K1401 is off (its gate is on **K1401_DRV**).
- **N26_HFA** carries the signal in two functions: in A DC+AC the output of N22, through K1610, and in Vhf the signal of the HF unit N26.
- R1422 ("A AC") and R1423 are the input resistance for this signal, about 112 kΩ. C1430-C1432 compensate it for high frequencies, and R1421 ties the line to measuring zero.

![N1 AC amplifier input](assets/N1_Section_ACInput.png "N1 AC amplifier input")

### AC Gain
The feedback networks set the gain, so every range gives 2 V full scale at N24's output:

| Range | Relays on | Gain |
| - | - | - |
| 200 mV | none | ×10 |
| 2 V | K1403, K1404 | ×1 |
| 20 V | K1403, K1405 | ×0.1 |
| 200 V | K1403, K1406 | ×0.01 |
| 2000 V | K1403, K1406, plus K2501 on N25 | ×0.01 |

The small trimmer capacitors flatten the frequency response. On the reference unit, a few of them have one leg lifted (noted on the schematic).

![N1 AC Gain](assets/N1_Section_ACGain.png "N1 AC Gain")

### CFI input
V1808 (BC557B) turns the crest-factor flag of N24 (**N24_CFI**) into a logic signal (**SCFI**) for the [CFI latch](Digital.md#cfi-latch) on the digital sheet.

![N1 CFI input](assets/N1_Section_CFIInput.png "N1 CFI input")

### Probe socket
X1 (DIN) is the socket for the probes: the HF probe (N26), the PT100 probe and the probe with a data-hold button.

![N1 Probe socket](assets/N1_Section_ProbeSocket.png "N1 Probe socket")

### External supply
V1007 supplies +Vprobe to the probe, switched by **/ES_Enable** from expander D1702.

![N1 External supply](assets/N1_Section_ExternalSupply.png "N1 External supply")

### Data hold
The probe pulls line J (**N26_DataHold**). When the CPU drives **/DH_SAMPLE** low, V1806/V1805 switch on and V1804 puts the data-hold state on **/DATAHOLD**, which the CPU reads through expander D1703.

![N1 Data hold](assets/N1_Section_DataHold.png "N1 Data hold")

### I/O backpanel
X1003 connects the back-panel jacks, all on the outguard side: X8 (HI, pin 3) and X7 (LO, pin 1) carry the analog output of N31, and the EXT START BNC X6 (pin 5, **EXT_Start**) goes to the [external start](Digital.md#external-start) circuit. Pin 4 is GNDOG, the shell of the BNC; pin 2 is not used.

![N1 I/O backpanel](assets/N1_Section_IOBackpanel.png "N1 I/O backpanel")

---
<!-- menu: made by a script, do not edit -->
**N1:** [Overview](README.md) · **Main sheet** · [Digital](Digital.md) · [Analog](Analog.md) · [Power](Power.md) · [Switching](Switching.md) · [PCB](PCB.md)
<!-- /menu -->
