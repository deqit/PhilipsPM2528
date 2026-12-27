# Glossary
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [**Instrument**](README.md) · [Hardware](../Hardware/README.md) · [Philips firmware](../PhilipsFirmware/README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Instrument:** [Overview](README.md) · [Introduction](Introduction.md) · **Glossary**
<!-- /menu -->

The terms and signal names that are used throughout this manual. The last column leads to the page with the full explanation.

## Terms
| Term | Meaning | More |
| - | - | - |
| **8243** | I/O expander chip: gives the CPU four extra 4-bit ports. There are three on the motherboard (D1701-D1703) and two on the display unit (D201, D202) | [Ports](../PhilipsFirmware/Ports.md#expander-ports-8243) |
| **A DC, A DC+AC** | The functions for direct current, and for the RMS value of direct and alternating current together. In names from the firmware they are written as "Adc", such as `caseAdc` | [N1](../Hardware/N1/MainSheet.md#current-shunts) |
| **ADC** | Analog-to-digital converter: N20, N21 and the counter on the motherboard | [ADC](../Hardware/ADC/README.md) |
| **ADC TEST** | Switch S1801B on the motherboard. In the TEST position the firmware runs the ADC in a loop, apart from normal measuring | [Boot](../PhilipsFirmware/Boot.md#adc-test-loop) |
| **Auto-zero** | The resting phase of the ADC, between conversions. The ADC looks at measuring zero and stores a correction for its own offset | [N21](../Hardware/N21/Switching.md#auto-zero-switch-v2102-bsv80) |
| **Autorange** | The meter chooses the range itself | [Measure](../PhilipsFirmware/Measure.md#range-check) |
| **BCD** | Binary Coded Decimal: each decimal digit in four bits. The counter, the firmware and the output of N34 work with it | [N34](../Hardware/N34/README.md) |
| **Bitwise notation** | How this manual writes the bits of a byte, for example `1...:....`: bit 7 on the left, a dot for a bit that doesn't matter | [Memory](../PhilipsFirmware/Memory.md) |
| **Chopper** | A switch that shorts a signal to zero at a fixed rate, so a slow DC error can be amplified as AC. N22 uses it to correct its own offset and drift | [N22](../Hardware/N22/Operation.md#the-chopper-channel) |
| **Conversion** | One run of the ADC: ramp-up, then ramp-down. The reading is computed from one conversion, or from two with HR | [ADC](../Hardware/ADC/README.md#the-theory) |
| **Crest factor** | The ratio between the peak and the RMS value of a signal. If the peaks are too high for N24, the crest factor indicator (CFI) warns that the reading isn't reliable | [N24](../Hardware/N24/Operation.md#crest-factor-indicator) |
| **Data hold** | The display keeps the last reading while the hold button of the probe is pressed | [Reconfigure](../PhilipsFirmware/Reconfigure.md#data-hold) |
| **DBZ** | Text on the Philips drawing of N21, without explanation. In this manual it is read as a small shift of the comparator threshold | [N21](../Hardware/N21/Schematics.md#comparator) |
| **Dual-slope** | Type of ADC that charges a capacitor from the input for a fixed time, and then measures how long a reference takes to discharge it | [ADC](../Hardware/ADC/README.md#the-theory) |
| **Expansion board, card** | A plug-in board, N20 to N34. The number is also that of its socket: N21 goes in X21 | [Hardware](../Hardware/README.md) |
| **EXT** | Trigger mode: a measurement starts on a signal from outside, for example on the BNC at the back | [Interrupts](../PhilipsFirmware/Interrupts.md#external-start) |
| **Galvanic separation** | No electrical connection between two circuits: signals cross by optocoupler. N30 separates the measuring circuit from the option boards at the back | [N30](../Hardware/N30/README.md) |
| **High Speed Mode (HSM)** | Mode of the ADC with a ramp-up of 20 ms instead of 100 ms: faster, with less resolution | [ADC](../Hardware/ADC/README.md#high-speed-mode-hsm) |
| **HR** | High resolution: key that shows one more digit. In the DC and resistance functions the reading is then the average of two conversions | [Measure](../PhilipsFirmware/Measure.md#evaluate) |
| **IEC bus** | The European name of the GPIB (IEEE-488) bus, for controlling instruments with a computer. The PM2528 needs option board N32 for it | [N32](../Hardware/N32/README.md) |
| **Inguard** | The side of the measuring circuit and the CPU. It floats with the input terminals. Its logic runs between -5 V (0) and 0 V (1) | [N1 Power](../Hardware/N1/Power.md#supply-rails) |
| **INT** | Trigger mode: the meter starts the next measurement by itself | [Interrupts](../PhilipsFirmware/Interrupts.md#external-start) |
| **Mains sync** | Starting a conversion at a fixed point of the mains period. The ramp-up lasts exactly five periods, so hum averages out | [Measure](../PhilipsFirmware/Measure.md#mains-sync) |
| **MAN** | Trigger mode: each press of the MAN key starts a measurement | [Interrupts](../PhilipsFirmware/Interrupts.md#external-start) |
| **Measuring zero (▽1)** | The zero that the measured signal is taken against. It carries only small signal currents | [Introduction](Introduction.md#measuring-zero-and-supply-zero) |
| **MOVX** | 8035 instruction for external memory. In the PM2528 it reaches the I/O devices, such as the counter and N30 | [Memory](../PhilipsFirmware/Memory.md#io-addresses-movx) |
| **OFFSET** | Key that takes the present reading as reference: later readings show the difference (relative reference) | [Compute](../PhilipsFirmware/Compute.md#relative-reference) |
| **One ROM** | Open-source ROM replacement: a small board in a ROM socket that behaves like the original chip | [Equipment](../Tools/Equipment.md#one-rom) |
| **One-shot** | Circuit that gives a single pulse of a fixed length after a trigger | [N30](../Hardware/N30/Operation.md#a-serial-transfer) |
| **Option strap** | Wire link on N30 that can force High Speed Mode | [N30](../Hardware/N30/Operation.md#option-strap) |
| **Outguard** | The isolated side, with the option boards N31, N32 and N34. It has its own supply and zero (GNDOG) | [Introduction](Introduction.md#outguard-zero) |
| **Pt100** | Temperature sensor of platinum, 100 Ω at 0 °C. The meter measures its resistance and converts it to °C | [Compute](../PhilipsFirmware/Compute.md#pt100-linearizer) |
| **Ramp-up, ramp-down** | The two phases of a conversion: charging the integrator from the input, and discharging it with a reference | [ADC](../Hardware/ADC/README.md#the-theory) |
| **Reference unit, reference card** | The PM2528 that was examined and measured for this manual, and a card of that unit | [Instrument](README.md) |
| **Riser, risercard** | Board that lifts a card out of the meter and brings all its signals to test pins | [Risercard](../Tools/Risercard/README.md) |
| **RMS** | Root Mean Square: the value of a DC voltage that gives the same heat. N25 computes the true RMS value, so it is also right for signals that aren't sine waves | [N25](../Hardware/N25/Operation.md#how-it-works) |
| **Serial poll** | The way a controller on the IEC bus asks a device for its status byte | [IEC](../PhilipsFirmware/IEC.md#serial-poll) |
| **Settle check** | Quick conversions that the firmware repeats until the reading is stable, for example after a change of range | [Measure](../PhilipsFirmware/Measure.md#settle-check) |
| **Signature analysis (SA)** | Test method: the firmware sends a known pattern, and an analyser turns the bits on a line into four characters. A different signature means a fault | [Signature analysis](../CustomFirmware/dIAG28/SignatureAnalysis.md) |
| **Supply zero (▽2)** | The common of the ±15 V and ±5 V supplies, for the logic and the relay coils | [Introduction](Introduction.md#measuring-zero-and-supply-zero) |
| **Task** | Part of the firmware with one job, such as Measure or Display. The main loop runs the tasks in a fixed order of priority | [Program flow](../PhilipsFirmware/ProgramFlow.md#main-loop) |
| **Testrom** | Firmware that replaces the Philips EPROMs to test the meter: dIAG28 for the digital part, cAL28 for the analog part | [Custom firmware](../CustomFirmware/README.md#which-one-to-use) |
| **Vhf** | Function for high-frequency AC voltage, with option board N26 and the probe PM9211 | [N26](../Hardware/N26/README.md) |
| **Vpeak** | Function for the highest or lowest value of a signal, or the difference (amplitude), with option board N27 | [N27](../Hardware/N27/README.md) |
| **Watchdog** | Timer that restarts the firmware when the main loop stops running | [Boot](../PhilipsFirmware/Boot.md#watchdog-restart) |
| **Zero trim** | Small stored correction that is subtracted from every reading in the 200 mV DC range, set by pressing OFFSET twice (with autorange and HR on) | [Compute](../PhilipsFirmware/Compute.md#zero-trim) |
| **▽3 and up** | Zero of a single card. The number has a meaning only on that card | [Introduction](Introduction.md#card-local-zeros) |

## Signals
A "/" in front of a name means the inverted signal, usually active low. The complete lists are in the connector tables on the pages of each board.

| Signal | Meaning | Comes from |
| - | - | - |
| **AZ** | Auto-zero phase of the ADC | [N20](../Hardware/N20/README.md) |
| **CFI** | Crest factor indicator | [N24](../Hardware/N24/README.md) |
| **CLOCK** | Clock for the serial data to the option boards | [N30](../Hardware/N30/README.md) |
| **COMP** | Output of the comparator: the sign of the integrator | [N21](../Hardware/N21/README.md) |
| **CP** | Clock of the ADC: 2 MHz at 50 Hz mains, 2.4 MHz at 60 Hz | [N1](../Hardware/N1/README.md) |
| **CPC** | The clock pulses that go to the counter during the ramp-down | [N20](../Hardware/N20/README.md) |
| **DA0, DA1** | Serial data to an option board, and back from it | [N30](../Hardware/N30/README.md) |
| **DLEN1, DLEN2, DLEN3** | Select the option board or register for a serial transfer | [N30](../Hardware/N30/README.md) |
| **DN+, DN-** | Ramp-down with the +2 V or the -2 V reference | [N20](../Hardware/N20/README.md) |
| **HSM** | High Speed Mode on | CPU |
| **PROG** | Strobe of a write to an 8243 expander | CPU |
| **RC** | Reset of the counter | [N20](../Hardware/N20/README.md) |
| **SAZ** | Start of auto-zero | CPU |
| **SRUP** | Start of ramp-up: starts a conversion | CPU |
| **UP** | Ramp-up phase of the ADC | [N20](../Hardware/N20/README.md) |
| **/WDTO** | Time-out of the watchdog (logic 1 = time-out) | [N1](../Hardware/N1/README.md) |
| **XC20** | Overflow of the counter (20 000 counts) during ramp-down. The dIAG28 Testrom uses this line for its button | [N20](../Hardware/N20/README.md) |

## Part numbers
The number of a part shows its board:
- **Expansion boards:** four digits, starting with the board number. D2101 is on N21.
- **Motherboard N1:** four digits, starting with 1, such as R1805.
- **Display unit N2:** three digits, starting with 2, such as D201.

The letter shows the kind of part:

| Letter | Part |
| - | - |
| A | Analog IC, such as an op-amp |
| B | Optocoupler |
| C | Capacitor |
| D | Digital IC |
| H | Lamp, LED or digit |
| JP | Jumper (link) |
| K | Relay |
| N | Board |
| R | Resistor |
| S | Switch |
| TP | Test point |
| TR | Transformer |
| V | Diode, transistor, FET or triac |
| X | Connector or socket |

---
<!-- menu: made by a script, do not edit -->
**Instrument:** [Overview](README.md) · [Introduction](Introduction.md) · **Glossary**
<!-- /menu -->
