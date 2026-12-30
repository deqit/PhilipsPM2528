# cAL28 Testrom · Relay test
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [dIAG28 Testrom](../dIAG28/README.md) · [**cAL28 Testrom**](README.md)<br>
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · **Relay test** · [Internals](Internals.md)
<!-- /menu -->

The relay test switches the relays one by one: 37 lines, 43 relays. It's for a relay that doesn't click, or one that clicks but makes no contact. [Test 4](../dIAG28/Test04.md) of the dIAG28 Testrom checks the lines to the relays up to the port expanders; this test goes on from there.

## Setup
Use **cAL28-3**. All cards stay in. To measure at a contact you need a DMM.

> [!WARNING]
> Take everything off the input sockets and the probe socket before you start the test, also if you only want to listen. The test connects the inputs to parts of the meter where no voltage or current from outside belongs.

> [!CAUTION]
> To measure at a contact, the meter must be on with its cover off. There is mains voltage at the mains input, the fuse, the switch and the transformer: stay away from those parts.

The menu has one item, `cAL.rEL`. Press AUTO to start.

## What it does
All relays are off, and at most one line is on. So no combination of relays can short anything, and each click belongs to the number on the display. Some relays share a line, so they switch together; the display then shows the lowest number:

| Display | Relays |
| - | - |
| `1301` | K1301 and K1306 |
| `1303` | K1303 and K2701 (on N27) |
| `1304` | K1304 and K1305 |
| `2201` | K2201 and K2202 |
| `2602` | K2602 and K2603 |
| `2604` | K2604 and K2605 |

This part doesn't measure anything: it can't tell whether a relay works. For 33 of the 43 relays the meter can check that itself: see [Let the meter measure](#let-the-meter-measure). Without N26 there's nothing to hear at `2601`, `2602` and `2604`.

## Keys
| Key | What it does |
| - | - |
| INT | Starts a run through all relays, from the one on the display. The LED in the key is on. Again: stops at this relay, switched off |
| UP, DOWN | Next or previous relay, round and round. A run goes on from there |
| MAN | Stops the run and switches this relay on. The LED in the key is on, and the relay stays on. Again: off |
| AUTO | Switches the relay off. Hold for 1 s: back to the menu, and the relays return to their start state |
| OFFSET | Lets the meter measure: see [below](#let-the-meter-measure) |

The other keys do nothing.

## What to expect
| Display | Meaning |
| - | - |
| `r1609` | Relay K1609, off |
| `r.1609` | Relay K1609, on: the decimal point is on as long as the relay is |

The last digit stays empty: nothing is measured here. With OFFSET on, it shows [bars](#let-the-meter-measure).

**Listen.** Press INT. Every relay switches on and off twice, about 2 seconds per relay, and a full round takes about 80 seconds. The relays are small, so listen from close by. When you miss a click, press DOWN to hear that relay again, or INT to stop there.

**Measure.** A click only shows that the coil works, not that the contact closes. Choose the relay with UP and DOWN, put the DMM (Ω, lowest range) across the contact and press MAN a few times:
- Relay on: close to 0 Ω, and the same every time.
- Relay off: clearly more, or an unsteady reading. The meter is on, so the value itself says nothing.

## Let the meter measure
With the OFFSET key, the meter checks the contacts of 33 relays by itself. These it skips: K1301 with K1306, K1307, K2202, K2601 to K2605 and K2701. The LED in the key is on, and so is the one in the HR key, because this part measures in High Speed Mode (HSM).

The current source N23 draws a small current from the V/Ω line, the relays lead it along a known path, and N22, or the AC amplifier with N25, turns it into a voltage for the ADC. Each path is measured twice: without the relay, and with it. The voltage must first be wrong and then right. For K1303, K1304 and K1305 it is the other way round: these relays connect a point to measuring zero, so they make the voltage wrong.

> [!WARNING]
> There can be about -8 V on the V/Ω socket, from a source of at most 1 mA. Keep all sockets empty.

| Display | Meaning |
| - | - |
| `r1201` and a middle bar | K1201 is being measured. A decimal point behind `r` means that the relay is on |
| A low bar too | The voltage is as it should be with the relay off: the contact opens |
| A high bar too (≡) | The voltage is as it should be with the relay on: the contact closes, and the relay is good |
| `o` and four digits | The voltage in mV with the relay off |
| `c` and four digits | The voltage in mV with the relay on |
| `----` with ▲ | Overload |

| Key | What it does |
| - | - |
| OFFSET | Starts this part, with the relay on the display. If the meter can't measure that one, it takes the last one before it. Again: back to listening, with the same relay (after `r1305` with `r1304`: they share a line) |
| INT | Starts a run, about 2½ minutes for a round, and round again. The AC relays take the longest, because N25 is slow. The run stops at a relay that isn't good, and the LED in the key goes off. Again: goes on with the next one |
| UP, DOWN | Next or previous relay. Without a run, one relay is measured again and again: useful for a contact that fails now and then |
| MAN | Shows the voltage with the relay off, then the one with the relay on, then the relay again. The LED in the key is on while a voltage shows |
| AUTO | Relays off. Hold for 1 s: back to the menu |

| Relay | Path | Relay off | Relay on | Good, in mV |
| - | - | - | - | - |
| K1201 | 10 µA through 126.4 kΩ (with K1608) | About 0 | 1264 mV | on: 885 to 1642 |
| K1202 | -8.3 V on the divider, tap ÷10, N22 ×1 | Overload | 922 mV | on: 645 to 1198 |
| K1203 | -8.3 V on the divider, tap ÷100, N22 ×8.5 | Overload | 713 mV | on: 499 to 926 |
| K1204 | -8.3 V on the divider, tap ÷1000, N22 ×8.5 | Overload | 70 mV | on: 49 to 90 |
| K1302 | As K1201 | About 0 | 1264 mV | on: 885 to 1642 |
| K1303 | As K1203; the relay grounds the foot of the divider | 713 mV | Overload | off: 499 to 926 |
| K1304 | As K1604; the relay grounds the input of N22 | 231 mV | Overload | off: 162 to 299 |
| K1305 | As K1201; the relay grounds the input of N22 | 1264 mV | Overload | off: 885 to 1642 |
| K1401 | 0.47 V DC through the AC amplifier (×1) and N25 | About 0 | 474 mV | on: 332 to 615 |
| K1402 | As K1401 | About 0 | 474 mV | on: 332 to 615 |
| K1403 | As K1401 | About 4100 mV | 474 mV | on: 332 to 615 |
| K1404 | As K1401 | About 4100 mV | 474 mV | on: 332 to 615 |
| K1405 | -8.3 V through the AC amplifier (×0.1) and N25 | Overload | 830 mV | on: 581 to 1078 |
| K1406 | -8.3 V through the AC amplifier (×0.01) and N25 | Overload | 83 mV | on: 58 to 107 |
| K1601 | 0.8 µA through the shunts and N22, with K1606 | About 22 mV | 242 mV | on: 169 to 314 |
| K1602 | As K1601 | About 22 mV | 240 mV | on: 168 to 311 |
| K1603 | As K1601 | About 22 mV | 222 mV | on: 155 to 288 |
| K1604 | 0.8 µA through R1605 and R1607, N22 ×8.5 | Overload | 231 mV | on: 162 to 299 |
| K1605 | As K1201 | Overload | 1264 mV | on: 885 to 1642 |
| K1606 | 10 µA through 27.4 kΩ | Overload | 274 mV | on: 200 to 319 |
| K1607 | 10 µA through 36.4 kΩ | Overload | 364 mV | on: 270 to 459 |
| K1608 | 10 µA through 126.4 kΩ | Overload | 1264 mV | on: 885 to 1642 |
| K1609 | As K1201, but measured at the 0 socket | About 140 mV | About 0 | on: below 50 |
| K1610 | 0.8 µA through 1 MΩ | Overload | 850 mV | on: 595 to 1104 |
| K2201 | As K1203; the relay sets N22 to ×1 | 713 mV | 84 mV | on: 59 to 108 |
| K2301 | 46 µA through R1205 and 27.4 kΩ (with K1606) | About 0 | 1260 mV | on: 882 to 1637 |
| K2302 | As K2301 | About 0 | 1260 mV | on: 882 to 1637 |
| K2303 | As K2301 | About 0 | 1260 mV | on: 882 to 1637 |
| K2304 | As K1201 | About 0 | 1264 mV | on: 885 to 1642 |
| K2305 | As K1201 | About 0 | 1264 mV | on: 885 to 1642 |
| K2306 | As K1610 | About 0 | 850 mV | on: 595 to 1104 |
| K2307 | As K1610 | About 100 mV | 850 mV | on: 595 to 1104 |
| K2501 | As K1405; the relay divides by 10 | 830 mV | 83 mV | on: 58 to 107 |

- Overload means that N22 runs into its limit: about 3900 or 4300, with + or -.
- The -8.3 V follows from the readings of K1202 and K1203 on the reference unit. The likely limit is the protection transistor V2309 on N23, so it can differ between meters.
- The meter only sees **that** a contact closes, not how well: there are always kΩ in series. For the resistance of a contact you need a DMM.
- **A run with many bad relays usually has one cause.** The paths share relays and cards, so look for the part that the bad ones have in common. All paths need N20, N21 and K1302, and nearly all need N22 and N23. The relays K1401 to K1406 and K2501 also need N24 and N25.
- If K1201, K1302 and K1605 to K1608 are all bad, look at the common part of their path first. If `o` of K1201 and K1302 is an overload instead of about 0, that is the feedback: K1605, R1615 and R1608. If `o` is about 0, it is the current: K2304, K2305 or N23. If only K1202 to K1204 are bad, look at K2302. If everything is bad, start with [test N21](TestN21.md) and [test N22](TestN22.md).
- A relay that sticks can show up at another number, because it changes that path too. A bad relay can do the same: K1605 is also in the path of K1201, K1302, K1305, K1601 to K1603, K1606 to K1608, K1610 and K2301 to K2307. K1608 is in that of K1201, K1302, K1305, K1605, K2304 and K2305.
- K1204 or its trimmer R1204: a wiper without contact looks the same as an open relay. The same goes for K1202 with R1202 and K1203 with R1203.
- K1304 and K1305 share a line, so they always switch together, but each has its own path and its own result.

> [!NOTE]
> The voltages of K1202 and K1203 agree with the reference unit. The others are calculated from the schematics.

## The relays
The points are the two sides of the contact. "X22 pin 10" is a pin of the card's edge connector socket on the motherboard. On the relay itself the contact is between pins 1 and 5, and the coil between pins 6 and 10. More about the relays is on the Switching pages of [N1](../../Hardware/N1/Switching.md), [N22](../../Hardware/N22/Switching.md), [N23](../../Hardware/N23/Switching.md), [N25](../../Hardware/N25/Switching.md), [N26](../../Hardware/N26/Switching.md) and [N27](../../Hardware/N27/Switching.md).

### Motherboard: input, divider and routing
| Card | Relay | Driven by | Switches | Measure from | To |
| - | - | - | - | - | - |
| N1 | **K1201** | D1702 P51 | V/Ω input to N22 HI | V/Ω socket | R1205, end at C1201 |
| N1 | **K1202** | D1703 P72 | Divider tap 20 V to N22 HI | R1202, wiper | X22 pin 10 |
| N1 | **K1203** | D1703 P71 | Divider tap 200 V to N22 HI | R1203, wiper | X22 pin 10 |
| N1 | **K1204** | D1703 P70 | Divider tap 2000 V to N22 HI | R1204, wiper | X22 pin 10 |
| N1 | **K1301** | D1701 P73 | N23 current to the probe socket | TP1302 | X26 pin 13 |
| N1 | **K1306** | With K1301 | N22 output to the 0VB line of the probe | X22 pin 14 | X26 pin 17 |
| N1 | **K1302** | D1702 P42 | N23 current to the V/Ω input | TP1302 | V/Ω socket |
| N1 | **K1303** | D1703 P73 | Foot of the divider R1201 to measuring zero | TP1015 | R1201 pin 13 |
| N27 | **K2701** | With K1303 | Input divider of N27 off (×1) | X27 pin 7 | R2705, end at R2704 |
| N1 | **K1304** | D1701 P70 | mA shunt network to measuring zero | TP1015 | R1605, end at K1604 |
| N1 | **K1305** | With K1304 | µA shunt network to measuring zero | TP1015 | R1615, end at K1605 |
| N1 | **K1307** | D1701 P53 | 4-wire sense line to N22 HI | R1301, end at K1307 | X22 pin 10 |

### Motherboard: AC amplifier
| Card | Relay | Driven by | Switches | Measure from | To |
| - | - | - | - | - | - |
| N1 | **K1401** | D1702 P40 | V/Ω input to the AC amplifier | V/Ω socket | TP1401 |
| N1 | **K1402** | D1702 P52 | DC coupling: R1402 across C1401 | TP1401 | R1402, end at K1402 |
| N1 | **K1403** | D1703 P60 | Feedback networks to N24 OUT | X24 pin 17 | C1412, end at R1413 |
| N1 | **K1404** | D1703 P61 | Feedback 2 V (×1) to N24 IN | X24 pin 10 | R1411, end at C1411 |
| N1 | **K1405** | D1703 P62 | Feedback 20 V (×0.1) to N24 IN | X24 pin 10 | R1414, end at C1417 |
| N1 | **K1406** | D1703 P63 | Feedback 200 V (×0.01) to N24 IN | X24 pin 10 | R1417, end at C1423 |

### Motherboard: current shunts
| Card | Relay | Driven by | Switches | Measure from | To |
| - | - | - | - | - | - |
| N1 | **K1601** | D1702 P50 | A input to shunt tap 3 (2000 mA) | TPA1 | R1604 pin 3 |
| N1 | **K1602** | D1702 P41 | A input to shunt tap 2 (200 mA) | TPA1 | R1604 pin 2 |
| N1 | **K1603** | D1702 P43 | A input to shunt tap 1 (20 mA) | TPA1 | R1604 pin 1 |
| N1 | **K1604** | D1702 P53 | mA shunt voltage to N22 HI | R1605, end at K1604 | R1607, end at C1601 |
| N1 | **K1605** | D1701 P71 | µA shunt network to N22 HI | R1615, end at K1605 | R1607, end at C1601 |
| N1 | **K1606** | D1701 P62 | N22 output to R1608/R1609 (2000 µA) | X22 pin 14 | R1608, end at R1609 |
| N1 | **K1607** | D1701 P61 | N22 output to R1610/R1611 (200 µA) | X22 pin 14 | R1610, end at R1611 |
| N1 | **K1608** | D1701 P63 | N22 output to R1612/R1613 (20 µA) | X22 pin 14 | R1612, end at R1613 |
| N1 | **K1609** | D1703 P51 | N22 LO (the 0 socket) to measuring zero | 0 socket | TP1015 |
| N1 | **K1610** | D1701 P60 | N22 output to R1614 (2 µA) and N26 | X22 pin 14 | X26 pin 12 |

### Cards
| Card | Relay | Driven by | Switches | Measure from | To |
| - | - | - | - | - | - |
| N22 | **K2201** | D1701 P72 | Gain ×1: HIOUT1 to LO | TP2204 | X22 pin 8 |
| N22 | **K2202** | With K2201 | Gain ×1: HIOUT2 to LO | X22 pin 15 | X22 pin 8 |
| N23 | **K2301** | D1701 P52 | 10 mA | R2321, end at TP2301 | TP2303 |
| N23 | **K2302** | D1701 P51 | 1 mA | R2317, end at K2302 | TP2303 |
| N23 | **K2303** | D1701 P43 | 100 µA | R2313, end at K2303 | TP2303 |
| N23 | **K2304** | D1701 P42 | 10 µA | R2309, end at K2304 | TP2303 |
| N23 | **K2305** | D1701 P41 | Current straight to the output | TP2303 | R2324, end at C2305 |
| N23 | **K2306** | D1701 P40 | MΩ shunt | TP2303 | TP2304 |
| N23 | **K2307** | D1701 P50 | 1 MΩ divider | TP2304 | R2331, end at K2307 |
| N25 | **K2501** | D1703 P52 | Output ÷10 | R2501 pin 9 | TP2506 |
| N26 | **K2601** | D1702 P73 | Sum node to zero | R2602, end at R2603 | TP2604 |
| N26 | **K2602** | D1702 P72 | Data hold line to zero | X26 pin 14 | TP2604 |
| N26 | **K2603** | With K2602 | HFA to HFB | X26 pin 12 | X26 pin 13 |
| N26 | **K2604** | D1702 P71 | Sum to the N22 input | X26 pin 10 | R2609, end at K2604 |
| N26 | **K2605** | With K2604 | N22 output to the control node | X26 pin 11 | R2630, end at K2605 |

## When something is wrong
Switch the relay on with MAN, and measure the coil (pins 6 and 10):

| Symptom | Look at |
| - | - |
| No click, no voltage across the coil | The line: the driver pin in the table, the ULN2003 D1704 for the relays on D1702 (not for K1604 and the relays on N26), the edge connector for the relays on a card. [Test 4](../dIAG28/Test04.md) of the dIAG28 Testrom checks the expander |
| No click, but there is voltage across the coil | The relay: the coil is open |
| A click, but no contact or a varying one | The relay, or a solder joint at the contact |
| Closed, also when the relay is off | The contact sticks, or the line is always on: measure the coil |
| Two relays on one line, and only one clicks | That relay, its coil or its solder joints |
| A whole group on the same expander does nothing | The expander (D1701, D1702 or D1703); for D1702 also D1704 |

> [!NOTE]
> The tables are worked out from the schematics.

---
<!-- menu: made by a script, do not edit -->
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · **Relay test** · [Internals](Internals.md)
<!-- /menu -->
