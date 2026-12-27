# dIAG28 Testrom · Test 7
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · **Test 7** · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

> [!NOTE]
> The reference unit doesn't have the N30 card, so test 7 has never run on real hardware. It's based on the schematic and was only checked in an emulator with a model of the card. The signatures are calculated, not measured.

Test 7 checks the galvanic separation [N30](../../Hardware/N30/README.md), like the Philips test 7. N30 carries the serial data for the option boards across the isolation barrier, so test it before you suspect an option board. The test does two things at the same time: signature analysis of the card, and a loop-back check that needs only a piece of wire and shows its result on the display. Start with the loop-back: it covers most of the card without an analyser.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What it does
N30 sits on the CPU bus, at two I/O addresses (see [N30 Operation](../../Hardware/N30/Operation.md#how-it-works)). In each of the 16 steps the test writes both once:

| Order | Address | Bits | Pattern | Goes to |
| :-: | - | - | - | - |
| 1 | 0x10 | D7, D6 | Device select: all four combinations, each four times per round | D3004A/B, B3003/B3004, the decoder D3007 (**DLEN1**-**DLEN3**) |
| 2 | 0x08 | D7 | Data bit | D3003A, B3001, **DA0**; the write also makes a **CLOCK** pulse |

A step every 5 passes of the main loop (about 50 ms), so one round takes 0.88 s.

**Loop-back.** **DA1** is an input that the CPU can read, so with a piece of wire it becomes a probe for the outguard side. Link it to **DA0**, **DLEN1**, **DLEN2** or **DLEN3**: the signal comes back through B3005 on D7 of address 0x08. The test reads it twice in every step:
- **About 50 ms after the write**, just before the next step, when everything has settled. After 16 steps the test knows which of the four signals it saw, or that it was none of them. The same read gives the option strap on D6.
- **40 µs after the write of the data bit**, to check the speed. This only counts with the link to **DA0**.

A read makes a **CLOCK** pulse too, but no **/WR** pulse, so it doesn't count in the signatures.

**Why 40 µs?** The original firmware reads the bits from an option board 55 µs apart. The **CLOCK** for the next bit starts after the one-shot of about 15 µs and goes through B3002, and the bit comes back through B3005: two optocouplers in the remaining 40 µs. The loop-back also has two in series, B3001 and B3005. The data sheet of the CNX35U allows up to 50 µs for each of them, so a card with slow ones can pass every other check and still garble the data.

## Setup
1. Switch the meter off and pull the mains plug.
2. Put N30 in its socket X30, on an extender card if you want to measure on it. The [Risercard](../../Tools/Risercard/README.md#n30-in-socket-x30) needs a small change first.
3. Disconnect the option boards: take N31 out of socket X31 and unplug the flat cable of N32 or N34 from X1901. The test sends them random data, and N32 and N34 drive **DA1**.
4. For the loop-back: link pin 2 of the N30 connector X3001 (**DA1**) to pin 1 (**DA0**). Later you move the wire from pin 1 to pins 6, 5 and 4 (see [What to expect](#what-to-expect)).
5. For signatures on the outguard side: link pin 12 (-5 V) to pin 8 (outguard zero), as in the Philips procedure. Both sides of N30 then have the same logic 0, so one analyser ground fits both.

> [!WARNING]
> The link between pins 12 and 8 bridges the isolation between the measuring circuit and the outguard side. Connect nothing to the input terminals while it's in place, and remove it after the test. For the loop-back alone you don't need it.

The analyser settings differ from the general ones in the [Manual](Manual.md#connecting-the-analyser): CLOCK is **/WR** instead of **PROG**, on the rising edge, and there is no QUAL.

| Analyser input | Signal | Where | Edge / level |
| - | - | - | - |
| START | **SRUP** | TP1004 (CPU pin 29) | Rising |
| STOP | **SRUP** | TP1004 (or leave it open with the PM2528 SA decoder) | Rising |
| CLOCK | **/WR** | TP1009, or N30 pin 15 | Rising |
| QUAL | none | | |
| DATA | The point under test | N30, see [Expected signatures](#expected-signatures) | |
| GROUND | -5 V (logic 0) | TP1003 | |

![N1 analyser connection points for test 7](assets/Testrom_N1_Test07Points.png "N1 PCB: the connection points of the signature analyser for test 7")

**Threshold.** The outputs of D3005 (pins 3, 5, 7 and 9) drive the LEDs of the optocouplers and don't go fully low: their logic 0 is about 1.5 V above -5 V. Set the threshold of the analyser above that, for example at 2.5 V.

**With DSView.** Load `PM2528-SA.dsc` (see [DSView decoders](../../Tools/DSView/SA.md)) and change it for this test:
1. Connect TP1009 to a free channel and name it /WR. Channels 1 (**PROG**) and 2 (/CS) are not used.
2. In the PM2528 SA decoder: CLOCK = **/WR**, CLOCK edge **rising**, no QUAL channel; START = **SRUP**, DATA = the probe on N30.
3. Sample faster than for the other tests, at 20 MHz or more. The CPU takes its data off the bus shortly after the rising edge of **/WR**, and the latches of N30 switch at that same edge: with slow sampling the decoder may catch the new value instead of the old one.

**First check.** Put DATA on pin 11 of N30 (supply zero, logic 1): the decoder must show `3951 (32 clocks)` and "Logic 1". Another clock count or signature means the setup is wrong, not the card.

## What to expect
The display shows `t07.ABC`. The menu shows `t07  SA`; the first result takes the place of `SA`. The first result comes after one round; from then on every round gives a new one. Digits A and B use only their horizontal bars, as in [test 5](Test05.md).

| Digit | Top bar | Middle bar | Bottom bar |
| - | - | - | - |
| A: loop-back | A 0 came back | The 16 bits are one of the four signals | A 1 came back |
| B: speed and strap | **DA0** came back within 40 µs, in every step | Always on: the strap is read | The strap links X3010 to X3012 (D6 = 0, which forces High Speed Mode) |

Digit C is the signal the test recognised: `0` = **DA0**, `1` to `3` = **DLEN1** to **DLEN3**, `-` = none.

### Step by step
Keep one end of the wire on pin 2 (**DA1**) and move the other end. Give the test two rounds (2 seconds) after each move.

| Link pin 2 to | Good card | Checks |
| - | - | - |
| Pin 1 (**DA0**) | A = `≡`, B with its top bar, C = `0` | D3003A, B3001, D3006A, the way back (D3006D/E, B3005, D3005B) and the speed |
| Pin 6 (**DLEN1**) | A = `≡`, C = `1` | D3004, B3003, B3004, D3007 |
| Pin 5 (**DLEN2**) | A = `≡`, C = `2` | The same |
| Pin 4 (**DLEN3**) | A = `≡`, C = `3` | The same |

With the link to a **DLEN** line the top bar of B is always off. Without a link, or without N30, the display shows `t07._--`: R3017 on N30, or the pull-ups R1817 and R1818 on N1, make every bit 1.

| Symptom | Look at |
| - | - |
| A shows only the bottom bar | Every bit comes back as 1: no link, no N30, or the signal or **DA1** stuck at 1 |
| A shows only the top bar | Every bit comes back as 0: the signal or **DA1** stuck at 0 |
| All four links are wrong | The way back: D3006D/E, B3005, D3005B, or the wire |
| Only **DA0** is wrong | D3003A, B3001, D3006A |
| **DA0** is good, one or more **DLEN** lines are wrong | The device select: see [Faults in the device select](#faults-in-the-device-select) |
| A has top and bottom, but no middle | The bits match no signal: a bad contact in the link, an optocoupler that barely switches, or a fault in the device select |
| C shows another signal than the one you linked | The wire is on the wrong pin, or the device select is mixed up |
| A = `≡` and C = `0`, but B has no top bar | The card works, but it's slow: B3001 or B3005, or their resistors R3002, R3008, R3009 and R3006, R3007, R3016 |
| B doesn't follow the strap | X3010, R3019, D3005B |
| All four links are good, but an option board doesn't work | The **CLOCK** path isn't checked: D3003B, B3002, D3006B/C. Use a scope (see [Outguard side](#outguard-side)) |

> [!NOTE]
> Nobody has measured the speed of a good card yet. If B stays without its top bar while the option boards work fine, the limit of 40 µs is too strict.

### Faults in the device select
The two select lines go from D3004 through D3005, B3003/B3004 and D3007 to three outputs, so one fault changes more than one **DLEN** line. The table shows digit A with the link to each line, and the signature on that line. A good line gives `≡`.

| Fault | **DLEN1** | **DLEN2** | **DLEN3** | Look at |
| - | :-: | :-: | :-: | - |
| None | `≡` `21HA` | `≡` `2168` | `≡` `P13A` | |
| Select from D7 stuck at 0 | `=` `00C2` | top `0000` | `=` `39P3` | D3004A, B3003 shorted |
| Select from D7 stuck at 1 | top `0000` | `=` `00C2` | top `0000` | D3004A, D3005, R3004, B3003 open |
| Select from D6 stuck at 0 | `=` `F0P0` | `=` `U9C1` | top `0000` | D3004B, B3004 shorted |
| Select from D6 stuck at 1 | top `0000` | top `0000` | `=` `F0P0` | D3004B, D3005, R3005, B3004 open |
| Select lines shorted together | `=` `P188` | top `0000` | top `0000` | D3007 pins 2 and 3, D3004, D3005 |
| Latches never clocked | One line only the bottom bar `3951`, the others only the top bar `0000`; or all three top, if the latches stand at 11 ||| D3002C, D3001C, A4 |

Here `=` means the top and bottom bars without the middle one, and "top" only the top bar. Assumption for the short: the 0 wins, which is right for the collectors of B3003 and B3004.

## Expected signatures
Test 7 · 32 clocks per round · logic 1 = **3951**

A line stuck at 0 reads `0000`, a line stuck at 1 reads `3951`. The latches switch just after the clock edge, so at each clock the analyser sees the value of the write before.

### CPU side
| Signal | Where | Signature |
| - | - | :-: |
| D7 | X3001 pin 14 | `9PC1` |
| D6 | X3001 pin 16 | `A285` |
| A3 | X3001 pin 19 | `1730` |
| A4 | X3001 pin 17 | `2P61` |
| Data bit | D3003 pin 1 | `1145` |
| Data bit, inverted | D3003 pin 2, D3005 pins 2 and 3 | `2814` |
| Select, from D7 | D3004 pin 1, D3005 pins 6 and 7 | `U9C1` |
| Select, from D7, inverted | D3004 pin 2 | `F0P0` |
| Select, from D6 | D3004 pin 13, D3005 pins 10 and 9 | `39P3` |
| Select, from D6, inverted | D3004 pin 12 | `00C2` |

D7, D6, A3 and A4 come from the motherboard. If they're wrong, take N30 out and measure them at the empty socket X30: still wrong means the fault is on N1.

### Outguard side
These need the link between pins 12 and 8.

| Signal | Where | Signature |
| - | - | :-: |
| Data bit, inverted | B3001 pin 5, D3006 pin 3 | `2814` |
| **DA0** | D3006 pin 2, X3001 | `1145` |
| Select, from D7 | B3003 pin 5, D3007 pin 2 | `U9C1` |
| Select, from D6 | B3004 pin 5, D3007 pin 3 | `39P3` |
| **DLEN1** | D3007 pin 4, X3001 pin 6 | `21HA` |
| **DLEN2** | D3007 pin 5, X3001 pin 5 | `2168` |
| **DLEN3** | D3007 pin 6, X3001 pin 4 | `P13A` |
| Not used | D3007 pin 7 | `H8H9` |

**CLOCK** has no useful signature: the pulse comes about 15 µs after the write, so at the clock edge the line is always at rest. Check it with a scope: one pulse on X3001 pin 3 for every read or write of 0x08.

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · **Test 7** · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
