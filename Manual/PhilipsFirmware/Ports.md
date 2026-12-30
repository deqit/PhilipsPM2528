# Firmware · Ports
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [**Philips firmware**](README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · **Ports**
<!-- /menu -->

## CPU ports
### Port 1: ADC control
| Mask | Name | Dir | Meaning |
| - | - | :-: | - |
| `1...:....` | **/INT0** | I | 0 = interrupt from the external start, the IEC bus or BCD START DVM (1 = keys or watchdog) |
| `.1..:....` | **ENI** | O | Pulsed to clear the external interrupt latch |
| `..1.:....` | **WDOG** | O | Watchdog trigger, pulsed in the main loop |
| `...1:....` | **POL** | I | Polarity of the conversion |
| `....:1...` | **HSM** | O | High Speed Mode on N20 (5 × faster conversion) |
| `....:.1..` | **SRUP** | O | Start of the conversion (pulse) |
| `....:..1.` | **SAZ** | O | Start autozero (pulse); also clears the CFI latch |
| `....:...1` | **AZ** | I | Autozero reached = conversion finished |

### Port 2: expander bus and device select
| Mask | Meaning |
| - | - |
| `1111:....` | Device select for the 8243 expanders: |
| `0000:....` | &emsp;None |
| `0100:....` | &emsp;N2 D201 (keyboard, trigger LEDs) |
| `0101:....` | &emsp;N2 D202 (function, unit, sign, decimal point) |
| `1000:....` | &emsp;N2 digits H201+H202 |
| `1001:....` | &emsp;N2 digits H203+H204 |
| `1010:....` | &emsp;N2 digit H205 |
| `1011:....` | &emsp;N2 digit H206 |
| `1100:....` | &emsp;D1701 (motherboard relays) |
| `1101:....` | &emsp;D1702 (motherboard relays, ADC multiplexer) |
| `1110:....` | &emsp;D1703 (motherboard relays, status inputs) |
| `....:1111` | 8243 data/command (P20-P23). During an instruction fetch also A8-A11; P23 = A11 selects the EPROM |

### T0 and T1
| Pin | Use |
| - | - |
| T0 | Clock output (6 MHz / 3 = 2 MHz), the ADC clock CP in 50 Hz mode |
| T1 | Counter input: counts the ADC counter overflows (**XC20**, steps of 20000) |

## Expander ports (8243)
Each 8243 has four 4-bit ports, P4-P7. The masks are 4 bits, MSB (bit 3) first, without a separator.

### D1701: relays (active low: 0 = on)
| Port | Mask | Meaning |
| - | - | - |
| P4 | `1...` | K2303 |
|  | `.1..` | K2304 |
|  | `..1.` | K2305 |
|  | `...1` | K2306 |
| P5 | `1...` | K1307 |
|  | `.1..` | K2301 |
|  | `..1.` | K2302 |
|  | `...1` | K2307 |
| P6 | `1...` | K1608 |
|  | `.1..` | K1606 |
|  | `..1.` | K1607 |
|  | `...1` | K1610 |
| P7 | `1...` | K1301+K1306 |
|  | `.1..` | K2201+K2202 |
|  | `..1.` | K1605 |
|  | `...1` | K1304+K1305 |

K23xx are on the current source N23, K22xx on the DC amplifier N22.

### D1702: relays via ULN2003 (active high: 1 = on), ADC multiplexer
| Port | Mask | Meaning |
| - | - | - |
| P4 | `1...` | K1603 |
|  | `.1..` | K1302 |
|  | `..1.` | K1602 |
|  | `...1` | K1401 (AC input) |
| P5 | `1...` | K1604 (active low) |
|  | `.1..` | K1402 (DC coupling AC amp) |
|  | `..1.` | K1201 |
|  | `...1` | K1601 |
| P6 | `111.` | ADC multiplexer D1101 (bit 3 = A1, bit 2 = A0, bit 1 = A2): |
|  | `000.` | &emsp;Y0 ADC TEST: test loop only |
|  | `001.` | &emsp;Y4 NORM: N22 output, filtered; V DC, A DC in HSM |
|  | `010.` | &emsp;Y1 Ω 2-wire |
|  | `011.` | &emsp;Y5 +2 V reference: not used |
|  | `100.` | &emsp;Y2 N27 output: Vpeak |
|  | `101.` | &emsp;Y6 FAST: N22 output, unfiltered; V DC in HSM, A DC |
|  | `110.` | &emsp;Y3 N25 output (RMS): V AC, V DC+AC, A DC+AC, Vhf |
|  | `111.` | &emsp;Y7 4-wire sense: Ω 4W, °C |
|  | `...1` | **/ES_Enable** (external supply) |
| P7 | `1...` | K2601 (active low; read back: N26 fitted) |
|  | `.1..` | K2602+K2603 (active low) |
|  | `..1.` | K2604+K2605 (active low) |
|  | `...1` | **/DH_SAMPLE** |

K26xx are on the HF unit N26; D1702 drives them directly, like K1604. **/DH_SAMPLE** low samples the data-hold line of the probe.

### D1703: relays (active low) and status inputs
| Port | Mask | Meaning |
| - | - | - |
| P4 (input) | `1...` | **/CFI** (crest factor exceeded) |
|  | `.1..` | N27 **/STADC** (peak stable) |
|  | `..1.` | N27 **/BSY** (peak changing) |
|  | `...1` | **/DATAHOLD** (data hold) |
| P5 | `1...` | N27 **/RESET** (read back: N27 fitted) |
|  | `.1..` | K2501 |
|  | `..1.` | K1609 |
|  | `...1` | N27 SEL (0 = high peak, 1 = low peak) |
| P6 | `1...` | K1406 (×0.01) |
|  | `.1..` | K1405 (×0.1) |
|  | `..1.` | K1404 (×1) |
|  | `...1` | K1403 |
| P7 | `1...` | K1303+K2701 |
|  | `.1..` | K1202 |
|  | `..1.` | K1203 |
|  | `...1` | K1204 |

K1403-K1406 select the feedback networks of the AC amplifier; with K1403 off, it's the 200 mV range (×10).

### N2 D201: keyboard and mode LEDs
| Port | Mask | Meaning |
| - | - | - |
| P4 (out) | `1111` | Key columns, a walking 0: |
|  | `0111` | &emsp;HR, INT, EXT, MAN |
|  | `1011` | &emsp;Vpeak, Vhf |
|  | `1101` | &emsp;°C, A DC+AC, A DC, Ω 4W |
|  | `1110` | &emsp;Ω 2W, V DC+AC, V AC, V DC |
|  | `1111` | &emsp;None (or the P6 column) |
| P5 (in) | `1111` | Key rows: 0 = key pressed |
| P6 | `1...` | HR LED (0 = on) |
|  | `.1..` | REMOTE LED (1 = on) |
|  | `..1.` | OFFSET LED (0 = on) |
|  | `...1` | Key column AUTO, DOWN, UP, OFFSET (0 = selected) |
| P7 | `1...` | AUTO LED |
|  | `.1..` | MAN LED |
|  | `..1.` | EXT LED |
|  | `...1` | INT LED (all written inverted: 0 = on) |

A pressed key reads 0 on its row. The key matrix is on the [N2](../Hardware/N2/Operation.md#the-keyboard) page.

### N2 D202: function, unit, sign and decimal point
| Port | Mask | Meaning |
| - | - | - |
| P4 | `1111` | Unit, to a 74LS145 decoder (codes 1010-1111 light no lamp): |
|  | `0000` | &emsp;Ω |
|  | `0001` | &emsp;kΩ |
|  | `0010` | &emsp;MΩ |
|  | `0011` | &emsp;°C |
|  | `0100` | &emsp;µA (same lamp as 0101) |
|  | `0101` | &emsp;µA |
|  | `0110` | &emsp;mA |
|  | `1000` | &emsp;mV |
|  | `1001` | &emsp;V |
| P5 | `1111` | Function LED code, the same numbers as FuncRange, to a 74LS145 decoder (codes 1010-1111 light no lamp): |
|  | `0000` | &emsp;V DC |
|  | `0001` | &emsp;V AC |
|  | `0010` | &emsp;V DC+AC |
|  | `0011` | &emsp;Ω 2W |
|  | `0100` | &emsp;Ω 4W |
|  | `0101` | &emsp;A DC |
|  | `0110` | &emsp;A DC+AC |
|  | `0111` | &emsp;°C |
|  | `1000` | &emsp;Vhf |
|  | `1001` | &emsp;Vpeak (IDs 9, 10 and 11) |
| P6 | `1...` | Vpeak high mark (1 = on) |
|  | `.1..` | Vpeak low mark (1 = on) |
|  | `..11` | Sign (1 = on): |
|  | `..01` | &emsp;+ |
|  | `..10` | &emsp;- |
| P7 | `1111` | Decimal-point position (0 = on) |

### N2 digits
When a digit group is selected (P2 = `10..:....`), each 8243 write clocks the digit's shift register, which takes bit 0 (P20) as the next segment bit. 1 = segment off.

## Interrupts
All interrupts arrive on the single external interrupt input. How the handler tells the sources apart is described on the [Interrupts](Interrupts.md#recognising-the-source) page.

---
<!-- menu: made by a script, do not edit -->
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · **Ports**
<!-- /menu -->
