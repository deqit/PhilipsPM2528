# IEC-Bus Interface (Expansionboard N32) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [**N32**](README.md) · [N34](../N34/README.md)<br>
**N32:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation. The reference unit doesn't have this board, so it follows the drawing. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N32 Schematics](assets/N32_Schematics.png "N32 Schematics")

## Local signals
The signals on the connectors are listed on the [overview page](README.md#connectors). These are the local ones. A dash means the net has no label in the KiCad schematic. N32 has no test points.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Clock** | xClock | Oscillator output (about 1.4 MHz): CP of the HEF4738V and the address registers | |
| **Power-on** | xPowerOn | Short pulse (about 7 µs) about 100 ms after power-up: Ipon of the HEF4738V, and resets latch 2 of D3212 | |
| **Address loop** | xISR | Serial address and settings from D3210 into Isr | |
| **Load** | – (Ored) | HEF4738V output: high = load the address registers, low = shift | |
| **Status load** | xDLEN2 | **DLEN2** through C3221/R3206: loads D3206/D3207 | |
| **Received data** | I/D1-I/D7 | Received DIO lines from the transceivers, to the HEF4738V and D3206 | |
| **Byte out** | O/D1-O/D7 | SAA1060 outputs to the DIO drivers | |
| **Bus received** | I/DAV, INRFD, INDAC, IEOI, I/ATN, I/IFC, I/REN | Receiver outputs of D3202/D3204, to the HEF4738V and the status register | |
| **Bus driven** | O/DAV, ORFD, ODAC, OEOI, O/SRQ | Driver inputs of D3202/D3204 | |
| **Data driver enable** | x/DBusOE | Low = DIO drivers of D3201/D3203 on | |
| **Test** | xTest | atn and latch 2: to the ATN driver through JP2 | |
| **Control** | xrsv, xI/nba, xI/rdy, xENDS | Control outputs of D3208 (CPU word, byte 2) | |
| **DIO8 out** | xrtl | D3208 pin 13 (Q8) to the DIO8 driver in D3203 | |
| **Latch control** | xClearSense, xClearTrigger, xTE, xatn | Pulses and enables from D3208 for the latches in D3212 | |
| **Status** | xOdvd, xTRG, xOloc, xOsp, xTACS, xHS | Inputs of the status register D3207 | |
| **HEF4738V outputs** | xOta, xOtrg | Talker addressed, device trigger | |
| **Talker active** | xTACS | xOta while ATN is released (D3211C, D3214D): status bit, DIO driver enable, interrupt on change | |
| **Interrupt** | xINT | Interrupt latch output, drives V3202 → **REM_Start** | |

## Sections
The small violet values are the signatures of [test 11, part SA](../../CustomFirmware/dIAG28/Test11.md#part-sa-signatures) of the dIAG28 Testrom: address 22, 895 clocks per round on the rising edge of **/WR**, no QUAL (logic 1 = `4HF3`). They need the link between pins 12 and 8 of X3001, and they are calculated, not measured on a real board. Only the [IEC address](#iec-address) section has its own set.

The flat cable comes in on the [Connector](#connector). The [Clock oscillator](#clock-oscillator) and the [Power-on reset](#power-on-reset) run the HEF4738V in the [IEC 625 interface](#iec-625-interface), which reads the back panel switches through the [IEC address](#iec-address) loop. The CPU writes to the [Serial to parallel](#serial-to-parallel) converter and reads back through [Bus data to CPU](#bus-data-to-cpu) and the [Status register and **DA1** output](#status-register-and-da1-output); the [DLEN2 pulse](#dlen2-pulse) loads those registers. The [Control logic and **REM_Start** driver](#control-logic-and-rem_start-driver) holds the latches and raises the interrupt. The [Bus transceivers](#bus-transceivers) connect it all to the IEC socket.

### Connector
X3202 is the flat cable to X1901 on the motherboard. It brings the serial bus from N30 (**DA0**, **CLOCK**, **DLEN2**, **DLEN3**), returns **DA1**, and passes **REM_Start** to the optocoupler B1801. The board runs on the outguard supply on pins 9 and 10; pins 6 and 7 are free.

![N32 Connector](assets/N32_Section_Connector.png "N32 Connector")

### Clock oscillator
Three inverters of D3216 (HEF4049B) with R3204 (10k) and C3203 (33p) form a free-running oscillator of roughly 1.4 MHz. The output, **xClock**, clocks the HEF4738V and the address registers D3209/D3210.

![N32 Clock oscillator](assets/N32_Section_ClockOscillator.png "N32 Clock oscillator")

### Power-on reset
C3202 (10 µ) charges through R3203 (10k) after power-up. Until it passes the threshold, the output of inverter D3216A stays high, for about 100 ms. V3201 (OA95) discharges C3202 quickly when the supply drops.

D3211B (XOR) compares that output with a copy delayed by R3216 (10k) and C3220 (1n, to +5 V). While the two differ, its output **xPowerOn** is high: a pulse of about 7 µs (10 clocks of the oscillator) when the inverter output goes low. **xPowerOn** is Ipon of the HEF4738V and also resets latch 2 of D3212. During the first 100 ms both XOR inputs are high, so Ipon stays low until the pulse comes.

![N32 Power-on reset](assets/N32_Section_PowerOnReset.png "N32 Power-on reset")

### DLEN2 pulse
C3221 (330p) and R3206 (10k) turn **DLEN2** into a short positive pulse on its rising edge. **xDLEN2** loads the shift registers D3206 and D3207 (PL), which the CPU then clocks out with **CLOCK**.

![N32 DLEN2 pulse](assets/N32_Section_DLEN2Pulse.png "N32 DLEN2 pulse")

### IEC address
D3209 and D3210 (HEF4014B) form one 16-stage parallel-in, serial-out register. While Ored is high they load their inputs, while it's low they shift them out of D3210 into Isr (**xISR**), clocked by **xClock**.
- D3210 D7-D2: the address and talk-only switches of S3201 (closed = +5 V = 1), with 10k pull-downs R3212. Switches 1-5 are A5-A1 (D3-D7) and switch 6 is TON (D2), as on the back panel. D1 (lon) is tied low, D0 (lt) high.
- D3209 D7: rsv (**xrsv** from D3208), grounded by switch 7, SRQ off. D6 (rtl), D5-D0 and the serial input are tied low.
- C3207 (220p) on the output.

![N32 IEC address](assets/N32_Section_IECAddress.png "N32 IEC address")

Here the violet value at the output of D3210 is the signature for address 22 (A5, A3 and A2 on), and the lines below give the value for each single switch. They belong to [test 11](../../CustomFirmware/dIAG28/Test11.md#the-address-switches-with-an-analyser) of the dIAG28 Testrom: 12 clocks per round on the falling edge of **xClock**, no QUAL (logic 1 = `0UP7`). They are the values Philips printed, but not measured on a real board. They only fit if A5 is shifted out first, while the schematic has A1 first: see the note on that page.

### IEC 625 interface
D3205 (HEF4738V) holds the complete IEC interface logic. On the left side are the clock, power-on, the address loop and the handshake with the CPU (/Irdy, /Inba), plus the status outputs that go to D3207 and the latches. On the right are the received data lines /IDIO1-/IDIO7 and the bus side: the handshake inputs and outputs, /IATN, /IIFC, /IREN and /OSRQ, all to the [Bus transceivers](#bus-transceivers). Icats is tied low. The parallel poll outputs (OPP, OP1-OP3), Odcd, Oclr, Otct, /IIDY and /ORQS aren't used.

![N32 IEC 625 interface](assets/N32_Section_IEC625.png "N32 IEC 625 interface")

### Bus data to CPU
The received data lines I/D1-I/D7 go to the HEF4738V and to D3206 (HEF4021B), with 10k pull-ups R3213. D3206 P7 is tied to +5 V. On **xDLEN2**, D3206 loads the byte; its serial output feeds the serial input of D3207, so the CPU reads the byte after the status.

![N32 Bus data to CPU](assets/N32_Section_BusData.png "N32 Bus data to CPU")

### Status register and DA1 output
D3207 (HEF4021B) loads the status on **xDLEN2**: dvd (P0), TRG (P1, **xTRG**), LOC (P2), SP (P4), TACS (P5) and HS (P7). P3 (ATNR, **I/ATN**) and P6 (ENDR, **IEOI**) come straight from the bus receivers, with 10k pull-ups R3209 and R3208. Its serial output goes through D3213A (HEF4071B, OR) to **DA1**. The NOR latch D3214A/B drives the other input of D3213A: it forces **DA1** high after an external start (see [Control logic](#control-logic-and-rem_start-driver)).

![N32 Status register and DA1 output](assets/N32_Section_StatusRegister.png "N32 Status register and DA1 output")

### Control logic and REM_Start driver
The control logic connects the HEF4738V, the CPU and the bus. It raises the interrupt, tells the CPU what caused it, keeps four flags in D3212 (HEF4043B, four RS latches), decides when the data drivers are on, and makes the talker-active signal **xTACS**.

**Interrupt (latch 1, xINT).** D3215C (NAND) sets latch 1 on three kinds of event:
- A received byte: D3215B inverts **xOdvd**, and the differentiator C3201/R3202 (100p, 100k) turns its rising edge into a short low pulse on D3215C pin 8.
- A device trigger (**xOtrg**), through D3214C (NOR).
- A change of TACS or LOC: D3211D (XOR) compares **xTACS** with **xOloc**, and D3211A compares that with a copy delayed by R3207/C3206 (about 1 µs). Every change gives a short pulse into D3214C.

**xINT** goes through D3215A (inverter) and R3205 to V3202 (BC559B), which pulls **REM_Start** to +5 V, into the optocoupler B1801 on the motherboard and on to the CPU's /INT0. R3201 (22k6) pulls **REM_Start** down. The CPU clears the latch with **xClearSense**.

**Interrupt source (D3214A/B).** B1801 is shared with the EXT START input on the back panel, so the CPU has to tell an external start from a board event. D3214A/B form a NOR latch: **REM_Start** sets it, **DLEN2** or **xINT** (D3213B, OR) holds it reset. Its output goes through D3213A into **DA1** (see [Status register and DA1 output](#status-register-and-da1-output)). After a board interrupt **DA1** carries the status; when **REM_Start** was high without **xINT** (an external start), the latch forces **DA1** to all ones.

**Byte taken (latch 0, xHS).** For each character the CPU pulls **xI/nba** low (new byte available), which releases the reset of latch 0. When the HEF4738V asserts DAV for the byte (**O/DAV**), the latch is set: status bit HS. The CPU then releases **xI/nba**, which clears HS, and sends the next character.

**Device trigger (latch 3, xTRG).** **xOtrg** (GET from the controller) sets latch 3, the status bit TRG; **xClearTrigger** clears it.

**Drivers and ATN (latch 2).** **xTE** sets latch 2; **xPowerOn** or **xClearSense** (D3213C) resets it.
- D3213D (OR) and the inverter D3216C combine latch 2 with **xTACS** into **x/DBusOE**: the DIO drivers are on only while the meter is the active talker or latch 2 is set.
- D3215D (NAND) and D3216B combine latch 2 with **xatn** into **xTest** for the **ATN** driver (see [Bus transceivers](#bus-transceivers)).
- The firmware never sets TE or atn, so in normal use latch 2 only matters at power-up: **xPowerOn** clears it, so the drivers can't come up switched on.

**Talker active (xTACS).** D3211C (XOR, other input on +5 V) inverts **xOta** (talker addressed), and D3214D (NOR) combines it with **I/ATN**: **xTACS** is high while the meter is addressed as talker and the controller has released ATN. It is status bit TACS, enables the DIO drivers and feeds the TACS/LOC change detector.

![N32 Control logic and REM_Start driver](assets/N32_Section_ControlLogic.png "N32 Control logic and REM_Start driver")

### Serial to parallel
D3208 (SAA1060) takes the 18-bit **DLEN3** word from the CPU. Q1-Q8 carry the outgoing character to the DIO drivers (Q8 is **xrtl**), Q9-Q16 are the control lines: **xrsv**, **xI/nba**, **xI/rdy**, **xENDS**, **xClearSense**, **xTE**, **xClearTrigger** and **xatn**. The outputs are open collector; R3210, R3211, R3214 and R3215 pull them up to +5 V.

![N32 Serial to parallel](assets/N32_Section_SerialToParallel.png "N32 Serial to parallel")

> [!NOTE]
> D3208 pin 13 (Q8, **xrtl**) drives DIO8. DIO8 has no receiver, so N32 can send 8-bit characters but receives only 7 bits. The drawing numbers the DI1-DI7 pins of the HEF4738V the other way round; the KiCad schematic follows the data sheets. To be checked on a real board.

### Bus transceivers
Four MC3441 quad transceivers (D3201-D3204) connect the logic to the IEC socket X3201. They invert and have the bus terminations built in.
- D3201 and D3203 drive and receive **DIO1-DIO4** and **DIO5-DIO8**. The drivers take O/D1-O/D7 and **xrtl** (DIO8) from D3208 and are switched on by **x/DBusOE**; the receivers give I/D1-I/D7. The DIO8 receiver is open, so DIO8 is only sent.
- D3202 carries the handshake (**DAV**, **NRFD**, **NDAC**) and **EOI**, both ways. Its enable is tied low: the drivers are always on, and an idle HEF4738V output leaves its line released.
- D3204 receives **IFC**, **REN** and **ATN** and drives **SRQ** (from /OSRQ). The **IFC** and **REN** drivers are tied low. The **ATN** driver goes to jumper JP2: in position 1-2 it's tied low, so the board never pulls **ATN**; in position 2-3 it takes **xTest**, so with latch 2 set the CPU could pull **ATN** itself with **xatn**. The firmware never sets atn.
- X3201 is the IEC socket: pins 18-25 are logic ground (GNDOG), pin 13 (shield) and the mounting shell are not connected.

![N32 Bus transceivers](assets/N32_Section_BusTransceivers.png "N32 Bus transceivers")

---
<!-- menu: made by a script, do not edit -->
**N32:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->
