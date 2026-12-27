# dIAG28 Testrom · Test 11
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · **Test 11** · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

> [!NOTE]
> The reference unit doesn't have the N30 and N32 cards, so test 11 has never run on real hardware. It's based on the schematics and the data sheets, and was only checked in an emulator with a model of the cards, including the HEF4738V.

Test 11 checks the IEC bus interface [N32](../../Hardware/N32/README.md), like the Philips test 11. You need no controller: the card sends commands to itself, the CPU reads back what arrives, and the display shows the result. The test also finds the bus address that is set on the switches. A second part has [signatures](#part-sa-signatures) for almost every signal on the card.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## Setup
1. Switch the meter off and pull the mains plug.
2. Put N30 in its socket X30 and connect the flat cable of N32 to X1901. Check N30 first with [test 7](Test07.md): all data to and from N32 goes through it.
3. Put jumper JP2 on N32 in position **TEST**. The card can then drive **ATN** itself.
4. On the IEC bus socket X3201, link pin 7 (**DAV**) to pin 6 (**EOI**), and pin 5 (**REN**) to pin 18 (ground). Connect nothing else to the bus.
5. Set the address switches to a valid address (0 to 30) and switch **TON** off. Philips uses address 22: A5, A3 and A2 on.

These are the preparations of the Philips test. Remove the link between pins 12 and 8 of N30, if you used it for test 7: the self-test doesn't need it. Afterwards, put JP2 back in position NORMAL and remove the links, or the card won't work on a bus.

## What it does
Normally a controller sends the commands on the bus. Here the card does it itself, with parts the original firmware never uses:
- **TE** in the control word switches the bus drivers on, so the byte of the SAA1060 D3208 appears on DIO1-DIO8.
- **atn** makes **ATN** active, through jumper JP2.
- **ENDS** makes **EOI** active, and through the link also **DAV**. That's how the test clocks a byte in.

The HEF4738V sees a normal bus with commands and data, and answers as it would to a real controller. After every step the CPU reads the status register D3207 and the received byte D3206 with **DLEN2**, and compares both with what they should be. See [Status and control words](../../Hardware/N32/Operation.md#status-and-control-words) for the bits.

## What to expect
The menu shows `t11  SA`; the first result takes the place of `SA`. Within two seconds the display changes to `t11.APP`, and every round updates it:

| Digit | Shows |
| :-: | - |
| A | `≡` (three bars): all 15 checks are good. Otherwise the number of the first check that went wrong, from `1` to `9` and `A` to `F` |
| PP | The address on the switches, `00` to `30`. Two dashes: not found |

A good card with address 22 shows `t11.≡22`. Turn a switch and the number follows in the next round. If the address isn't the one you set, look at the switch, R3212 and D3210. If it's the mirror image (A1 on gives `16`, A5 on gives `01`), the switches are wired as in the KiCad schematic, see [the note below](#the-address-switches-with-an-analyser).

## The checks
A round stops at the first wrong check, because the later ones depend on it. So solve the lowest number first.

| A | The test does | It should see | If not, look at |
| :-: | - | - | - |
| `1` | Byte 0x55 on DIO, drivers on | The same byte (DIO1-DIO7) | See [Check 1](#check-1) below |
| `2` | Byte 0xAA | 0x2A: the same byte without DIO8 | One data line: D3208, D3201, D3203, D3206, R3213-R3215, or a short on the bus socket |
| `3` | **ATN** on | ATNR = 1 | JP2 not in position TEST, D3215D, D3216B, D3204 |
| `4` | **EOI** on | ENDR = 1 | D3208 pin 10, D3202 |
| `5` | Command serial poll disable, then **ATN** off | Everything at rest | **TON** is on, all address switches on (31 isn't allowed), or a latch in D3212 that doesn't clear |
| `6` | Talk addresses 0 to 30, one by one | TACS = 1 at one of them | The link from **DAV** to **EOI**, the oscillator D3216, the address loop D3209/D3210, D3205, D3202 |
| `7` | The listen address of the card | TACS = 0, and LOC = 0 (remote) | The link from **REN** to ground, D3204 |
| `8` | Data byte 0x15 with **DAV** | dvd = 1 | D3205 (Odvd), D3208 pin 2 (/rdy) |
| `9` | The same byte | The interrupt: **/INT0** is low on the CPU | D3215, D3212, V3202, **REM_Start** in the flat cable, B1801 (check it with [test 6](Test06.md)) |
| `A` | Byte accepted: /rdy high | dvd = 0 | D3208 pin 2 (/rdy), D3205 |
| `b` | **DAV** off, /rdy low | Everything at rest | D3205, D3212 |
| `C` | Command device trigger (GET) | TRG = 1 | D3205 (Otrg), D3212, D3208 pin 3 (clear trigger) |
| `d` | The talk address of the card | TACS = 1, TRG = 0 again | D3208 pin 3 (clear trigger), D3212 |
| `E` | New byte: /nba low | HS = 1: the byte was taken | D3208 pin 22 (/nba), D3205 (O/DAV), D3212 |
| `F` | Command serial poll enable | SP = 1 | D3205 (Osp) |

### Check 1
A `1` means the CPU doesn't get the byte back at all. Without the card you see this too.

| Look at | Because |
| - | - |
| N30, with [test 7](Test07.md) | It carries **DLEN2**, **DLEN3**, **DA0**, **CLOCK** and **DA1** |
| The flat cable and the +5 V outguard supply | |
| D3208 (SAA1060) | It must accept the word on **DLEN3** |
| D3212 (latch 2), D3213D, D3216C | They switch the bus drivers on with **TE** |
| C3221, R3206, D3206, D3207 | They load and shift out the status |
| D3214, D3213 | They open **DA1** after a **DLEN2** pulse |

### Not checked
The self-test doesn't see these, but [part SA](#part-sa-signatures) does:
- **DIO8**: it has no receiver on the card.
- **SRQ**: the CPU can't read it back.
- **rsv**, clear sense or **TE** stuck at 1 (D3208).

Neither part checks:
- **IFC**, the switch SRQ off, and the parallel poll.
- Working together with another device on the bus: the card only talks to itself.

## Part SA: signatures
Press any key on the front panel while the test runs: the display shows `t11. SA`. The same words now go out in a fixed series, always for address 22, and the test no longer stops at a wrong answer. Now you can follow the signals over the whole card. Press a key again to go back to the self-test; the trigger button goes back to the menu, as always.

Use this part when the self-test shows `1`, or when you know which function fails and want to find the pin. These are signatures of the dIAG28 Testrom; they have nothing to do with those in the Philips manual.

**Setup.** As for the self-test, and also:
- Set the switches to address 22: A5, A3 and A2 on, all others off, **SRQ off** too. With another address the signals of the HEF4738V are different.
- Link pin 12 (-5 V) of the N30 connector X3001 to pin 8 (outguard zero), as in [test 7](Test07.md#setup). Logic 0 on N32 is then the ground of the analyser.

> [!WARNING]
> The link between pins 12 and 8 bridges the isolation between the measuring circuit and the outguard side. Connect nothing to the input terminals while it's in place, and remove it after the test.

| Analyser input | Signal | Where | Edge |
| - | - | - | - |
| START | **SRUP** | TP1004 (CPU pin 29) | Rising |
| STOP | **SRUP** | TP1004 | Rising |
| CLOCK | **/WR** | TP1009, or N30 pin 15 | Rising |
| QUAL | none | | |
| GROUND | -5 V (logic 0) | TP1003 | |

A round takes about 0.4 s and has 895 clocks. Start with DATA on +5 V (X3202 pin 10): the decoder must show `4HF3 (895 clocks)`. A line stuck at 0 reads `0000`, a line stuck at 1 reads `4HF3`.

### Data to the card
These don't depend on the jumper, the links or the address. Only rsv needs **SRQ off** switched off, because that switch grounds it. If they're good, N30, the flat cable and D3208 work.

| Signal | Pin | Signature |
| - | - | :-: |
| **DLEN2** | X3202 pin 4 | `FHU6` |
| **DLEN3** | D3208 pin 5 | `468U` |
| **DA0** | D3208 pin 8 | `1858` |
| Q1: O/D1 | D3208 pin 14 | `A710` |
| Q2: O/D2 | D3208 pin 17 | `P758` |
| Q3: O/D3 | D3208 pin 21 | `56P1` |
| Q4: O/D4 | D3208 pin 24 | `9P53` |
| Q5: O/D5 | D3208 pin 23 | `0C48` |
| Q6: O/D6 | D3208 pin 20 | `100P` |
| Q7: O/D7 | D3208 pin 16 | `8A8P` |
| Q8: DIO8 (**xrtl**) | D3208 pin 13 | `5764` |
| Q9: rsv (**xrsv**) | D3208 pin 18 | `A4PC` |
| Q10: /nba | D3208 pin 22 | `UAU8` |
| Q11: /rdy | D3208 pin 2 | `F769` |
| Q12: ENDS | D3208 pin 10 | `50P3` |
| Q13: clear sense | D3208 pin 12 | `657H` |
| Q14: TE | D3208 pin 11 | `HP39` |
| Q15: clear trigger | D3208 pin 3 | `HHA5` |
| Q16: atn | D3208 pin 1 | `P905` |

### The bus
A low level on the bus is a 1, so the bus has the inverse of the receiver outputs. **NRFD** has the same signature as **DAV**: the card says "not ready" exactly as long as a byte is waiting.

| Bus line | X3201 pin | Signature on the bus | Receiver output | Signature |
| - | :-: | :-: | - | :-: |
| DIO1 | 1 | `7929` | D3201 pin 6 | `34PA` |
| DIO2 | 2 | `AA9C` | D3201 pin 3 | `P758` |
| DIO3 | 3 | `1C22` | D3201 pin 14 | `56P1` |
| DIO4 | 4 | `H390` | D3201 pin 10 | `9P53` |
| DIO5 | 14 | `468C` | D3203 pin 6 | `0C48` |
| DIO6 | 15 | `5HFH` | D3203 pin 3 | `100P` |
| DIO7 | 16 | `F74H` | D3203 pin 14 | `8A8P` |
| DIO8 | 17 | `1AA7` | none | - |
| **DAV** | 7 | `1H20` | D3202 pin 3 | `50P3` |
| **EOI** | 6 | `1H20` | D3202 pin 6 | `50P3` |
| **NRFD** | 8 | `1H20` | D3202 pin 14 | `50P3` |
| **NDAC** | 9 | `F258` | D3202 pin 10 | `8U9C` |
| **ATN** | 12 | `A4F6` | D3204 pin 10 | `P905` |
| **SRQ** | 11 | `2HC1` | none | - |

### The HEF4738V
| Signal | D3205 pin | Signature |
| - | - | :-: |
| dvd (**xOdvd**) | 17 | `2988` |
| SP (**xOsp**) | 29 | `FA0P` |
| Talker addressed (**xOta**) | 30 | `U4PF` |
| LOC (**xOloc**) | 32 | `1263` |
| ORFD | 15 | `50P3` |
| ODAC | 16 | `8U9C` |
| /OSRQ | 19 | `6072` |

Oclr, Otrg and /ODAV give only very short pulses here, too short for this CLOCK. The latches behind Otrg and /ODAV show whether they came: **xTRG** and **xHS**.

### Latches, status and **DA1**
| Signal | Pin | Signature |
| - | - | :-: |
| /Ota | D3211 pin 10 | `C92U` |
| **xTACS** | D3214 pin 11 | `CC33` |
| TACS or LOC changed | D3211 pin 11 | `A950` |
| /dvd | D3215 pin 4 | `644C` |
| **xHS** | D3212 pin 2 | `C73C` |
| **xINT** | D3212 pin 9 | `197A` |
| /INT | D3215 pin 3 | `54C9` |
| **REM_Start** | V3202 collector | `197A` |
| Latch 2 (TE) | D3212 pin 10 | `HP39` |
| Reset of latch 2 | D3213 pin 10 | `657H` |
| **xTRG** | D3212 pin 1 | `UF63` |
| Drivers on | D3213 pin 11 | `HP39` |
| **x/DBusOE** | D3216 pin 6 | `93UA` |
| /**xTest** | D3215 pin 11 | `A4F6` |
| **xTest** | D3216 pin 4 | `P905` |
| Byte, serial | D3206 pin 3 | `0898` |
| Status and byte, serial | D3207 pin 3 | `7F57` |
| **DLEN2** or INT | D3213 pin 4 | `147A` |
| Gate of **DA1** | D3214 pin 3 | `1P92` |
| The other half of that latch | D3214 pin 4 | `4A2C` |
| **DA1** | D3213 pin 3 | `62F5` |

After each word the test loads the status register with **DLEN2**, and the CLOCK pulses of the next word shift it out. So **DA1** at the end of the chain sees everything: if it's good, nearly the whole card is good.

### How sure are these values?
They're all calculated. The first two tables follow from simple logic. The others also depend on the interpretation of the data sheet of the HEF4738V. Its oscillator isn't in step with the CPU, but all signals are at rest again before the next CLOCK: in the emulator every value stayed the same with an oscillator from 0.7 to 2 MHz, and with optocoupler delays from 3 to 50 µs. Only **DLEN3** changes when the optocouplers need 50 µs. If a working card gives other values, please report them on the [GitHub page of this project](https://github.com/deqit/PhilipsPM2528).

## The address switches with an analyser
The address loop of the HEF4738V runs all the time on its own oscillator, so Philips gives signatures for it that don't depend on the test ROM. The self-test keeps **rsv** low, so they're stable while it runs. Not in part SA: there **rsv** goes on and off all the time.

For this part you do need the link between pins 12 and 8 of the N30 connector X3001, as in [test 7](Test07.md#setup), with the same warning: connect nothing to the input terminals while it's in place.

| Analyser input | Where | Edge / level |
| - | - | - |
| START | D3210 pin 9 (Ored) | Falling |
| STOP | D3210 pin 9 (Ored) | Rising |
| CLOCK | D3216 pin 15 | Falling |
| QUAL | none | |
| DATA | D3210 pin 3 (Isr) | |
| GROUND | -5 V (logic 0), TP1003 | |

The oscillator runs at about 1.4 MHz, so sample at 20 MHz or more. DATA on +5 V must give `0UP7 (12 clocks)`.

| Switches on | Signature |
| - | :-: |
| None | `0010` |
| TON | `0050` |
| A1 | `0091` |
| A2 | `0112` |
| A3 | `0215` |
| A4 | `041A` |
| A5 | `0804` |
| A5, A3 and A2 (address 22) | `0C03` |

These were calculated from the order in the data sheet of the HEF4738V (A5 first), and all eight are the same as the values Philips printed.

> [!NOTE]
> The KiCad schematic of N32 has the switches the other way round: A1 first. With that order A1 would give `0804` and A5 `0091`, and address 22 `069P`. So the order in the schematic is probably wrong. To be checked on a real board.

## The Philips test
The original test 11 used signature analysis, with the **AZ** line of the CPU as the clock. For tests [9](Test09.md#the-philips-data) and [10](Test10.md#the-philips-data) the data could be derived from the printed signatures. Here that only worked partly: a round has 208 clocks, and the test also was its own controller, with a data byte, a talker handshake and a serial poll. But for the exact bytes there are too many possibilities, so the printed signatures of the Philips manual don't apply to this test. Part SA has its own data and its own signatures.

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · **Test 11** · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
