# cAL28 Testrom · Relay test
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [dIAG28 Testrom](../dIAG28/README.md) · [**cAL28 Testrom**](README.md)<br>
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · **Relay test** · [Internals](Internals.md)
<!-- /menu -->

The relay test switches the relays one by one: 37 lines, 43 relays. It's for a relay that doesn't click, or one that clicks but makes no contact. [Test 4](../dIAG28/Test04.md) of the dIAG28 Testrom checks the lines to the relays up to the port expanders; this test goes on from there.

## Setup
Use **cAL28-2**. All cards stay in. To measure at a contact you need a DMM.

> [!WARNING]
> Take everything off the input sockets and the probe socket before you start the test, also if you only want to listen. The test connects the inputs to parts of the meter where no voltage or current from outside belongs.

> [!CAUTION]
> To measure at a contact, the meter must be on with its cover off. There is mains voltage at the mains input, the fuse, the switch and the transformer: stay away from those parts.

In the menu, choose `cAL.rEL`: it's the last item, after N1.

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

The test doesn't measure anything: it can't tell whether a relay works. Without N26 there's nothing to hear at `2601`, `2602` and `2604`.

## Keys
| Key | What it does |
| - | - |
| INT | Starts a run through all relays, from the one on the display. The LED in the key is on. Again: stops at this relay, switched off |
| UP, DOWN | Next or previous relay, round and round. A run goes on from there |
| MAN | Stops the run and switches this relay on. The LED in the key is on, and the relay stays on. Again: off |
| AUTO | Switches the relay off. Hold for 1 s: back to the menu, and the relays return to their start state |

The other keys do nothing.

## What to expect
| Display | Meaning |
| - | - |
| `rL1609` | Relay K1609, off |
| `rL.1609` | Relay K1609, on: the decimal point is on as long as the relay is |

**Listen.** Press INT. Every relay switches on and off twice, about 2 seconds per relay, and a full round takes about 80 seconds. The relays are small, so listen from close by. When you miss a click, press DOWN to hear that relay again, or INT to stop there.

**Measure.** A click only shows that the coil works, not that the contact closes. Choose the relay with UP and DOWN, put the DMM (Ω, lowest range) across the contact and press MAN a few times:
- Relay on: close to 0 Ω, and the same every time.
- Relay off: clearly more, or an unsteady reading. The meter is on, so the value itself says nothing.

## The relays
The points are the two sides of the contact. "X22 pin 10" is a pin of the card's edge connector socket on the motherboard. On the relay itself the contact is between pins 1 and 5, and the coil between pins 6 and 10. More about the relays is on the Switching pages of [N1](../../Hardware/N1/Switching.md), [N22](../../Hardware/N22/Switching.md), [N23](../../Hardware/N23/Switching.md), [N25](../../Hardware/N25/Switching.md), [N26](../../Hardware/N26/Switching.md) and [N27](../../Hardware/N27/Switching.md).

### Motherboard: input, divider and routing
| Relay | Driven by | Switches | Measure from | To |
| - | - | - | - | - |
| **K1201** | D1702 P51 | V/Ω input to N22 HI | V/Ω socket | R1205, end at C1201 |
| **K1202** | D1703 P72 | Divider tap 20 V to N22 HI | R1202, wiper | X22 pin 10 |
| **K1203** | D1703 P71 | Divider tap 200 V to N22 HI | R1203, wiper | X22 pin 10 |
| **K1204** | D1703 P70 | Divider tap 2000 V to N22 HI | R1204, wiper | X22 pin 10 |
| **K1301** | D1701 P73 | N23 current to the probe socket | TP1302 | X26 pin 13 |
| **K1306** | With K1301 | N22 output to the 0VB line of the probe | X22 pin 14 | X26 pin 17 |
| **K1302** | D1702 P42 | N23 current to the V/Ω input | TP1302 | V/Ω socket |
| **K1303** | D1703 P73 | Foot of the divider R1201 to measuring zero | TP1015 | R1201 pin 13 |
| **K2701 (N27)** | With K1303 | Input divider of N27 off (×1) | X27 pin 7 | R2705, end at R2704 |
| **K1304** | D1701 P70 | mA shunt network to measuring zero | TP1015 | R1605, end at K1604 |
| **K1305** | With K1304 | µA shunt network to measuring zero | TP1015 | R1615, end at K1605 |
| **K1307** | D1701 P53 | 4-wire sense line to N22 HI | R1301, end at K1307 | X22 pin 10 |

### Motherboard: AC amplifier
| Relay | Driven by | Switches | Measure from | To |
| - | - | - | - | - |
| **K1401** | D1702 P40 | V/Ω input to the AC amplifier | V/Ω socket | TP1401 |
| **K1402** | D1702 P52 | DC coupling: R1402 across C1401 | TP1401 | R1402, end at K1402 |
| **K1403** | D1703 P60 | Feedback networks to N24 OUT | X24 pin 17 | C1412, end at R1413 |
| **K1404** | D1703 P61 | Feedback 2 V (×1) to N24 IN | X24 pin 10 | R1411, end at C1411 |
| **K1405** | D1703 P62 | Feedback 20 V (×0.1) to N24 IN | X24 pin 10 | R1414, end at C1417 |
| **K1406** | D1703 P63 | Feedback 200 V (×0.01) to N24 IN | X24 pin 10 | R1417, end at C1423 |

### Motherboard: current shunts
| Relay | Driven by | Switches | Measure from | To |
| - | - | - | - | - |
| **K1601** | D1702 P50 | A input to shunt tap 3 (2000 mA) | TPA1 | R1604 pin 3 |
| **K1602** | D1702 P41 | A input to shunt tap 2 (200 mA) | TPA1 | R1604 pin 2 |
| **K1603** | D1702 P43 | A input to shunt tap 1 (20 mA) | TPA1 | R1604 pin 1 |
| **K1604** | D1702 P53 | mA shunt voltage to N22 HI | R1605, end at K1604 | R1607, end at C1601 |
| **K1605** | D1701 P71 | µA shunt network to N22 HI | R1615, end at K1605 | R1607, end at C1601 |
| **K1606** | D1701 P62 | N22 output to R1608/R1609 (2000 µA) | X22 pin 14 | R1608, end at R1609 |
| **K1607** | D1701 P61 | N22 output to R1610/R1611 (200 µA) | X22 pin 14 | R1610, end at R1611 |
| **K1608** | D1701 P63 | N22 output to R1612/R1613 (20 µA) | X22 pin 14 | R1612, end at R1613 |
| **K1609** | D1703 P51 | N22 LO (the 0 socket) to measuring zero | 0 socket | TP1015 |
| **K1610** | D1701 P60 | N22 output to R1614 (2 µA) and N26 | X22 pin 14 | X26 pin 12 |

### Cards
| Relay | Card | Driven by | Switches | Measure from | To |
| - | - | - | - | - | - |
| **K2201** | N22 | D1701 P72 | Gain ×1: HIOUT1 to LO | TP2204 | X22 pin 8 |
| **K2202** | N22 | With K2201 | Gain ×1: HIOUT2 to LO | X22 pin 15 | X22 pin 8 |
| **K2301** | N23 | D1701 P52 | 10 mA | R2321, end at TP2301 | TP2303 |
| **K2302** | N23 | D1701 P51 | 1 mA | R2317, end at K2302 | TP2303 |
| **K2303** | N23 | D1701 P43 | 100 µA | R2313, end at K2303 | TP2303 |
| **K2304** | N23 | D1701 P42 | 10 µA | R2309, end at K2304 | TP2303 |
| **K2305** | N23 | D1701 P41 | Current straight to the output | TP2303 | R2324, end at C2305 |
| **K2306** | N23 | D1701 P40 | MΩ shunt | TP2303 | TP2304 |
| **K2307** | N23 | D1701 P50 | 1 MΩ divider | TP2304 | R2331, end at K2307 |
| **K2501** | N25 | D1703 P52 | Output ÷10 | R2501 pin 9 | TP2506 |
| **K2601** | N26 | D1702 P73 | Sum node to zero | R2602, end at R2603 | TP2604 |
| **K2602** | N26 | D1702 P72 | Data hold line to zero | X26 pin 14 | TP2604 |
| **K2603** | N26 | With K2602 | HFA to HFB | X26 pin 12 | X26 pin 13 |
| **K2604** | N26 | D1702 P71 | Sum to the N22 input | X26 pin 10 | R2609, end at K2604 |
| **K2605** | N26 | With K2604 | N22 output to the control node | X26 pin 11 | R2630, end at K2605 |

## When something is wrong
Switch the relay on with MAN, and measure the coil (pins 6 and 10):

| Symptom | Look at |
| - | - |
| No click, no voltage across the coil | The line: the driver pin in the table, the ULN2003 D1704 for the relays on D1702 (not for K1604), the edge connector for the relays on a card. [Test 4](../dIAG28/Test04.md) of the dIAG28 Testrom checks the expander |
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
