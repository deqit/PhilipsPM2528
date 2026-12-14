# IEC-Bus Interface (Expansionboard N32) · Schematics
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; N32 › [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)

> [!NOTE]
> I'm redrawing the schematic in KiCad, using the Philips documentation as a reference. I don't have the board, so it follows the drawing. Only R3208 and R3209 from the Philips parts list aren't on my sheet. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N32 Schematics](assets/N32_Schematics.png "N32 Schematics")

## Local signals
The signals on the connectors are listed on the [overview page](README.md#connectors). These are the local ones. A dash means the net has no label on my sheet. N32 has no test points.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Clock** | xClock | Oscillator output (about 1.4 MHz): CP of the HEF4738V and the address registers | |
| **Power-on** | xPowerOn | Ipon of the HEF4738V: high for about 100 ms after power-up | |
| **Power-on pulse** | xPon | Short pulse when xPowerOn goes low (PON modification): resets latch 2 of D3212 | |
| **Address loop** | xISR | Serial address and settings from D3210 into Isr | |
| **Load** | – (Ored) | HEF4738V output: high = load the address registers, low = shift | |
| **Status load** | xDLEN2 | **DLEN2** through C3221/R3206: loads D3206/D3207 | |
| **Received data** | I/D1-I/D7 | Received DIO lines from the transceivers, to the HEF4738V and D3206 | |
| **Byte out** | O/D1-O/D7 | SAA1060 outputs to the DIO drivers | |
| **Bus received** | I/DAV, INRFD, INDAC, IEOI, I/ATN, I/IFC, I/REN | Receiver outputs of D3202/D3204, to the HEF4738V and the status register | |
| **Bus driven** | O/DAV, ORFD, ODAC, OEOI, O/SRQ | Driver inputs of D3202/D3204 | |
| **Data driver enable** | x/DBEnable | Low = DIO drivers of D3201/D3203 on | |
| **Test** | xTEST | atn and latch 2: to the ATN driver through JP2 | |
| **Control** | xrsv, x/nba, x/rdy, xENDS | Control outputs of D3208 (CPU word, byte 2) | |
| **Return to local** | xrtl | D3208 pin 13 to D3209 D6 (rtl in the address loop) | |
| **Latch control** | xClearSense, xClearTrigger, xTE, xatn | Pulses and enables from D3208 for the latches in D3212 | |
| **Status** | xOdvd, xTAG, xOloc, xOsp, xTACS, xHS | Inputs of the status register D3207 | |
| **HEF4738V outputs** | xOta, xOtrg, xSTRS | Talker active, device trigger, byte taken by the bus (/ODAV) | |
| **Interrupt** | – (D3212 O1) | Interrupt latch output, drives V3202 → **STDO** | |

## Sections
The flat cable comes in on the [Connector](#connector), and [Power](#power) decouples the supply. The [Clock oscillator](#clock-oscillator) and the [Power-on reset](#power-on-reset) run the HEF4738V in the [IEC 625 interface](#iec-625-interface), which reads the back panel switches through the [IEC address](#iec-address) loop. The CPU writes to the [Serial to parallel](#serial-to-parallel) converter and reads back through [Bus data to CPU](#bus-data-to-cpu) and the [Status register and **DA1** output](#status-register-and-da1-output); the [DLEN2 pulse](#dlen2-pulse) loads those registers. The [Control logic and **STDO** driver](#control-logic-and-stdo-driver) holds the latches and raises the interrupt. The [Bus transceivers](#bus-transceivers) connect it all to the IEC socket.

### Connector
X3202 is the flat cable to X1901 on the motherboard. It brings the serial bus from N30 (**DA0**, **CLOCK**, **DLEN2**, **DLEN3**), returns **DA1**, and passes **STDO** to the optocoupler B1801. The board runs on the outguard supply on pins 9 and 10; pins 6 and 7 are free.

![N32 Connector](assets/N32_Section_Connector.png "N32 Connector")

### Power
C3204 and C3205 (47 µ) buffer +5VOG on the board, C3208-C3219 (22n) decouple the ICs. The supply pins of all ICs are drawn here as separate units.

![N32 Power](assets/N32_Section_Power.png "N32 Power")

### Clock oscillator
Three inverters of D3216 (HEF4049B) with R3204 (10k) and C3203 (33p) form a free-running oscillator of roughly 1.4 MHz. The output, **xClock**, clocks the HEF4738V and the address registers D3209/D3210.

![N32 Clock oscillator](assets/N32_Section_ClockOscillator.png "N32 Clock oscillator")

### Power-on reset
C3202 (10 µ) charges through R3203 (10k) after power-up. Until it passes the threshold, inverter D3216A holds **xPowerOn** (Ipon of the HEF4738V) high, for about 100 ms. V3201 (OA95) discharges C3202 quickly when the supply drops.

The sheet follows the Philips drawing with the PON modification (Fig. 11.9). D3211B (XOR) compares **xPowerOn** with a copy delayed by R3216 (10k) and C3220 (22n, to +5 V). While the two differ, its output **xPon** is high: a pulse of roughly 0.1-0.2 ms when **xPowerOn** goes low at the end of the reset. Without the modification (Fig. 11.6) **xPowerOn** went straight to D3213C, and D3211B was a spare gate.

![N32 Power-on reset](assets/N32_Section_PowerOnReset.png "N32 Power-on reset")

### DLEN2 pulse
C3221 (330p) and R3206 (10k) turn **DLEN2** into a short positive pulse on its rising edge. **xDLEN2** loads the shift registers D3206 and D3207 (PL), which the CPU then clocks out with **CLOCK**.

![N32 DLEN2 pulse](assets/N32_Section_DLEN2Pulse.png "N32 DLEN2 pulse")

### IEC address
D3209 and D3210 (HEF4014B) form one 16-stage parallel-in, serial-out register. While Ored is high they load their inputs, while it's low they shift them out of D3210 into Isr (**xISR**), clocked by **xClock**.
- D3210 D7-D2: the address and talk-only switches of S3201 (closed = +5 V = 1), with 10k pull-downs R3212. Switches 1-5 are A5-A1 (D3-D7) and switch 6 is TON (D2), as on the back panel. D1 (lon) is tied low, D0 (lt) high.
- D3209 D7: rsv (**xrsv** from D3208), grounded by switch 7, SRQ off. D6: rtl (**xrtl** from D3208). D5-D0 and the serial input are tied low.
- C3207 (220p) on the output.

![N32 IEC address](assets/N32_Section_IECAddress.png "N32 IEC address")

### IEC 625 interface
D3205 (HEF4738V) holds the complete IEC interface logic. On the left side are the clock, power-on, the address loop and the handshake with the CPU (/Irdy, /Inba), plus the status outputs that go to D3207 and the latches. On the right are the received data lines /IDIO1-/IDIO7 and the bus side: the handshake inputs and outputs, /IATN, /IIFC, /IREN and /OSRQ, all to the [Bus transceivers](#bus-transceivers). Icats is tied low. The parallel poll outputs (OPP, OP1-OP3), Odcd, Oclr, Otct, /IIDY and /ORQS aren't used.

![N32 IEC 625 interface](assets/N32_Section_IEC625.png "N32 IEC 625 interface")

### Bus data to CPU
The received data lines I/D1-I/D7 go to the HEF4738V and to D3206 (HEF4021B), with 10k pull-ups R3213. D3206 P7 is tied to +5 V. On **xDLEN2**, D3206 loads the byte; its serial output feeds the serial input of D3207, so the CPU reads the byte after the status.

![N32 Bus data to CPU](assets/N32_Section_BusData.png "N32 Bus data to CPU")

### Status register and DA1 output
D3207 (HEF4021B) loads the status on **xDLEN2**: dvd (P0), TRG (P1, **xTAG**), LOC (P2), SP (P4), TACS (P5) and HS (P7). P3 (ATNR, **I/ATN**) and P6 (ENDR, **IEOI**) come straight from the bus receivers. Its serial output goes through D3213A (HEF4071B, OR) to **DA1**. The NOR latch D3214A/B, set and reset by **DLEN2**, the interrupt latch and **STDO**, drives the other input of D3213A.

![N32 Status register and DA1 output](assets/N32_Section_StatusRegister.png "N32 Status register and DA1 output")

### Control logic and STDO driver
D3212 (HEF4043B) holds four RS latches:
- Latch 0 (HS): set by **xSTRS** when the bus has taken a byte, reset by /nba. Its output is the status bit HS.
- Latch 1 (interrupt): set through D3215C, reset by **xClearSense**. D3215C fires on a new received byte (dvd through D3215B and the differentiator C3201/R3202) and on the output of D3214C. D3214C reacts to a device trigger (**xOtrg**) and to a change of TACS or LOC: D3211D compares the two, and D3211A with R3207/C3206 turns each change into a short pulse.
- Latch 2: set by **xTE**, reset by **xPon** or **xClearSense** (D3213C). With **xTACS** (D3213D, OR) and the inverter D3216C it makes **x/DBEnable**, which switches on the DIO drivers while the meter is talker or latch 2 is set. With **xatn** (D3215D, NAND) and D3216B it makes **xTEST** for the ATN driver (see [Bus transceivers](#bus-transceivers)).
- Latch 3 (TRG): set by a device trigger (**xOtrg**), reset by **xClearTrigger**. Its output **xTAG** is the status bit TRG.

The interrupt latch drives V3202 (BC559B) through D3215A and R3205; V3202 pulls **STDO** to +5 V, into the optocoupler B1801 on the motherboard. R3201 (22k6) pulls **STDO** down.

![N32 Control logic and STDO driver](assets/N32_Section_ControlLogic.png "N32 Control logic and STDO driver")

> [!NOTE]
> D3214D pin 12 isn't connected on my sheet yet; I can't read its source on the drawing.

### Serial to parallel
D3208 (SAA1060) takes the 18-bit **DLEN3** word from the CPU. Q1-Q7 carry the outgoing character to the DIO drivers, Q8 is **xrtl** for the address loop, Q9-Q16 are the control lines: **xrsv**, **x/nba**, **x/rdy**, **xENDS**, **xClearSense**, **xTE**, **xClearTrigger** and **xatn**. The outputs are open collector; R3210, R3211, R3214 and R3215 pull them up to +5 V.

![N32 Serial to parallel](assets/N32_Section_SerialToParallel.png "N32 Serial to parallel")

> [!NOTE]
> The Philips drawing gives D3208 pin 13 (Q8) as rtl, which leaves seven outputs for the data lines. That fits the rest of the board: DIO8 has no receiver, and its driver input is tied low, so N32 sends and receives 7-bit characters. The drawing numbers the DI1-DI7 pins of the HEF4738V the other way round; my sheet follows the data sheets. To be checked on a real board.

### Bus transceivers
Four MC3441 quad transceivers (D3201-D3204) connect the logic to the IEC socket X3201. They invert and have the bus terminations built in.
- D3201 and D3203 drive and receive DIO1-DIO4 and DIO5-DIO8. The drivers take O/D1-O/D7 from D3208 and are switched on by **x/DBEnable**; the receivers give I/D1-I/D7. The DIO8 driver input is tied low and its receiver is open, so DIO8 is never used.
- D3202 carries the handshake (DAV, NRFD, NDAC) and EOI, both ways. Its enable is tied low: the drivers are always on, and an idle HEF4738V output leaves its line released.
- D3204 receives IFC, REN and ATN and drives SRQ (from /OSRQ). The IFC and REN drivers are tied low. The ATN driver goes to jumper JP2: in position 1-2 it's tied low, so the board never pulls ATN; in position 2-3 it takes **xTEST**, so with latch 2 set the CPU could pull ATN itself with **xatn**. The firmware never sets atn.
- X3201 is the IEC socket: pins 18-25 are logic ground (GNDOG), pin 13 (shield) and the mounting shell are not connected.

![N32 Bus transceivers](assets/N32_Section_BusTransceivers.png "N32 Bus transceivers")

---
N32 › [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
