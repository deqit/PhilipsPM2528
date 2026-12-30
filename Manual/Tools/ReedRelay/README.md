# Reed relay
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [Risercard](../Risercard/README.md) · **Reed relay** · [DSView decoders](../DSView/README.md)<br>
**Reed relay:** **Overview** · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->

The PM2528 has 36 reed relays of the Philips type 5322 280 80459. This small board replaces one of them: it has the same size and the same pins, and carries a modern reed relay.

> [!NOTE]
> The board has not been built or tested in the meter yet.

## Functions
- Fits in place of the original relay, without changes to the meter.
- Two rows of holes, for the two common sizes of 4-pin reed relays.
- An LED that shows that the coil gets its voltage.

## Pins
The pins have the numbers of the original relay.

| Pin | Name | In the meter |
| -: | - | - |
| 1 | **Contact** | Measuring circuit |
| 5 | **Contact** | Measuring circuit |
| 6 | **Coil** | Supply zero |
| 10 | **Coil** | Line from the port expander: -5V = on |

## The original relay
| Property | Value |
| - | - |
| Contact | 1 make contact |
| Body | 23.5 x 12 x 11.5 mm |
| Pin distance | 10.16 mm between pins 1 and 5, 7.62 mm between the coil side and the contact side |
| Pin diameter | 0.8 mm |
| Coil | 500 Ω (K2501); 290 Ω for K2201 and K2202 in parallel, so about 580 Ω each |

The coil values were measured on the reference cards, out of the meter. The ratings of the original contact are not known.

## Which relay
The board is designed for the Standex-Meder **MS05-1A87-75LHR**. Fit one relay per board, in the row where it fits:

| Row | Pins | Relays |
| - | - | - |
| **MS** | 4 in a row, 3.81 mm apart | Standex-Meder MS05-1A87-75LHR |
| **SIL** | 4 in a row, 5.08 mm apart | Standex-Meder SIL05-1A72-71L, Coto 9007-05-00, Pickering 101-1-A-5/2 |

For another relay, check these points:
- The contact is on the outer pins and the coil on the inner two.
- The coil is for 5 V, and has 500 Ω or more. A higher resistance is easier for the port expander.
- There is no diode in the relay. The meter has its own diodes, and a diode the wrong way round shorts the coil voltage.
- The contact is a make contact for at least 200 V.
- The insulation resistance is high, preferably 1000 GΩ or more. That matters most for the relays at the input, such as K1204 and K1605.

## Where it can be used
The board fits in all 36 positions. The coil of the MS05-1A87-75LHR draws 10 mA, and the LED about 1 mA. Whether that is a problem depends on the output of the port expander (8243) that drives the relay. Port 7 is specified for 20 mA at 1 V, the other ports for 5 mA at 0.45 V.

| Driven by | Relays | Use the board? |
| - | - | - |
| Port 7, one relay on the line | K1202, K1203, K1204, K1605, K2601 | ✅ Yes |
| Port 7, two relays on the line | K1301 + K1306, K1303 + K2701, K1304 + K1305, K2201 + K2202, K2602 + K2603, K2604 + K2605 | ⚠️ Leave out **R1** when both are replaced: the two coils together already draw 20 mA |
| Ports 4 to 6 | K1307, K1403-K1406, K1604, K1606-K1610, K2301-K2307, K2501 | ⚠️ Measure the coil voltage first, see below |

On ports 4 to 6 the current is above the specified value. The original K2501, with its coil of 500 Ω, is on such a port too. Try one board first and measure between pins 6 and 10 with the relay on: the MS05-1A87-75LHR needs up to 3.75 V to switch on, so there should be more than 4 V. The [relay test](../../CustomFirmware/cAL28/TestRelays.md) of the cAL28 Testrom keeps a relay on for this.

> [!WARNING]
> The contact of the MS05-1A87-75LHR is specified for 200 V and 0.5 A. The voltage across the open contact, also with an overload at the input, has not been worked out for each position.

The behaviour at high frequencies, on N26 and in the AC amplifier, has not been tested.

## Testing
- cAL28, [relay test](../../CustomFirmware/cAL28/TestRelays.md): switches the relays one by one, and checks most of the contacts.
- dIAG28, [test 4](../../CustomFirmware/dIAG28/Test04.md): the lines from the port expanders to the relays.

---
<!-- menu: made by a script, do not edit -->
**Reed relay:** **Overview** · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->
