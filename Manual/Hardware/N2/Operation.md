# Display Unit (N2) · Operation
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [**N2**](README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N2:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The description below is based on the schematics, the Philips documentation, the firmware and one logic-analyser capture of a key press.

## Block diagram
```mermaid
flowchart LR
    CPU(["CPU (N1)<br/>P20-P25, PROG, /PS1, /PS2"]) --> SEL["Select<br/>D212 (HEF4556)"]
    SEL -- "/PS1" --> EXP["I/O expanders<br/>D201, D202 (8243)"]
    SEL -- "/PS2" --> SR["Shift registers<br/>D204-D209 (74LS164)"]
    SR --> DIG["6 digits<br/>H201-H206"]
    EXP --> IND["Indicators<br/>D210, D211, D203"]
    EXP <--> KEY["Keyboard<br/>S201-S218"]
    KEY -- "/INTX" --> CPU
```

## How it works
The CPU uses the same 8243 expander protocol for everything on this board: it puts a command and port number on P20-P23, pulses **PROG**, then puts the 4-bit data on P20-P23 and pulses **PROG** again. Port 2 bits P24-P27 select the device:

| P27-P24 | Selects |
| - | - |
| 0100 | D201 (keyboard, trigger and mode LEDs) |
| 0101 | D202 (function, unit, sign, decimal point) |
| 1000 | Digits H201 + H202 |
| 1001 | Digits H203 + H204 |
| 1010 | Digit H205 |
| 1011 | Digit H206 |

P26/P27 are decoded on the motherboard into **/PS1** and **/PS2**; D212 decodes P24/P25.

### The digits
The digits don't have an expander. Instead, each one has a 74LS164 shift register:
- With **/PS2** active, D212B and D213 (OR gates) pass **PROG** to the clock of the selected shift register.
- At each **PROG** pulse, the shift register takes the bit on P20. So the CPU shifts a digit in bit by bit (1 = segment off).
- D204/D205 and D206/D207 are chained in pairs, so H201+H202 and H203+H204 are each loaded with 16 pulses.
- The digits are common-anode HP5082-7750 displays with a left-hand decimal point; R214-R255 (300 Ω) limit the segment current.

#### Segments
Each digit has seven segments, named a to g, and a decimal point (DP). The firmware keeps one byte per digit for the segments, bit 0 = segment a, and a 0 lights the segment.

![N2 7-segment digit](assets/N2_SevenSegment.svg "N2 7-segment digit: segments, shift-register outputs and code bits")

| Bit in the code | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| - | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Segment | – | g | f | e | d | c | b | a |
| 74LS164 output | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 |

`Update7SegmentDigit` (0x0383) writes the byte eight times to the selected digit (MOVD P4,A) and rotates it right after each write. Each write puts bit 0 on **P20** and gives one **PROG** pulse, so bit 0 goes in first. After eight pulses it has moved through to Q7, segment a, and bit 7 ends on the unused Q0. The shift register sinks the segment current, so a 0 lights the segment.

#### Decimal point
The HP5082-7750 has a left-hand decimal point (DP): it sits at the bottom left of the digit, so it lights between that digit and the one to its left. It isn't on the shift register. D202 P7 drives the points of H202-H205 directly through R210-R213, and a 0 lights the point. The points of H201 and H206 aren't connected.

| D202 bit | P73 | P72 | P71 | P70 |
| - | :-: | :-: | :-: | :-: |
| Decimal point of | H205 | H204 | H203 | H202 |
| Resistor | R213 | R212 | R211 | R210 |

`ShowDecimalPointAndSign` (0x032c) writes one pattern per range to P7, from the table `DecimalpointBitPattern` (0x0300). Only one bit is 0 at a time:

| P7 | Point lit | Display |
| :-: | - | - |
| `1110` | H202 | 0.00000 |
| `1101` | H203 | 00.0000 |
| `1011` | H204 | 000.000 |
| `0111` | H205 | 0000.00 |

#### Codes
The digits 0-9 come from the table `SevenSegmentPatterns` (0x0800); the other codes are written directly by the firmware.

| Shows | Code | Bits | Segments on | Used by |
| :-: | :-: | :-: | - | - |
| 0 | 0x40 | `0100:0000` | a b c d e f | Reading |
| 1 | 0x79 | `0111:1001` | b c | Reading |
| 2 | 0x24 | `0010:0100` | a b d e g | Reading |
| 3 | 0x30 | `0011:0000` | a b c d g | Reading |
| 4 | 0x19 | `0001:1001` | b c f g | Reading |
| 5 | 0x12 | `0001:0010` | a c d f g | Reading |
| 6 | 0x02 | `0000:0010` | a c d e f g | Reading |
| 7 | 0x78 | `0111:1000` | a b c | Reading |
| 8 | 0x00 | `0000:0000` | all | Reading |
| 9 | 0x10 | `0001:0000` | a b c d f g | Reading |
| (blank) | 0x7F | `0111:1111` | none | Blank digits (table entry for 0xF) |
| - | 0x3F | `0011:1111` | g | All dashes, e.g. while N27 waits for a peak (`ShowAllDashes`, 0x03a0) |
| L | 0x47 | `0100:0111` | d e f | Overload: `0L` on digits 3 and 2 (0x0fdc) |
| upper c | 0x1E | `0001:1110` | a f g | Crest-factor mark on digit 0 (0x0ffa) |

The [Firmware: Display](../../PhilipsFirmware/Display.md#digits) page describes when each one is shown.

### The indicators
| Driven by | Through | Shows |
| - | - | - |
| D202 P4 | D211 (74LS145, BCD decoder) | Unit: Ω, kΩ, MΩ, °C, µA, mA, mV, V |
| D202 P5 | D210 (74LS145, BCD decoder) | Function: V DC, V AC, V DC+AC, Ω2W, Ω4W, A DC, A DC+AC, °C, Vhf, Vpeak |
| D202 P6 | D203 (ULN2003) | Sign lamps + and -, Vpeak high and low marks (▲, ▼) |
| D202 P7 | R210-R213 | Decimal points of H202-H205 |
| D201 P6 | directly, and D203 for REM | OFFSET, HR, REMOTE |
| D201 P7 | directly | INT, EXT, MAN, AUTO |

The decoders light one lamp per 4-bit code. Code 4 and 5 both light µA, because outputs Q4 and Q5 of D211 are joined.

### The keyboard
The 18 keys form a matrix of five columns and four rows:
- **Columns:** D201 P40-P43 and P60, each through a diode (V201-V205).
- **Rows:** D201 P50-P53, pulled up by R202-R205.
- A key press connects its row to its column and also to **/INTX**. That pulls **/INTX** low and interrupts the CPU.
- About 10 ms later (debounce), the CPU walks a 0 across the columns and reads the rows, to find out which key it was.

| Column | Row P50 | Row P51 | Row P52 | Row P53 |
| - | - | - | - | - |
| P40 | V DC | V AC | V DC+AC | Ω2W |
| P41 | Ω4W | A DC | A DC+AC | °C |
| P42 | Vhf | Vpeak | - | - |
| P43 | MAN | EXT | INT | HR |
| P60 | OFFSET | UP | DOWN | AUTO |

---
<!-- menu: made by a script, do not edit -->
**N2:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md)
<!-- /menu -->
