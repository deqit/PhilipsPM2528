# Tools · DSView decoders
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [Philips firmware](../PhilipsFirmware/README.md) · [Custom firmware](../CustomFirmware/README.md) · [**Tools**](README.md)<br>
**Tools:** [Overview](README.md) · [Equipment and software](Equipment/README.md) · [Risercard](Risercard/README.md) · **DSView decoders**
<!-- /menu -->

This page describes the DSView decoders that were made for the PM2528: how to install and connect them, and what they show. [DSView](Equipment/Bench.md#dslogic-plus-and-dsview) is the program of the DreamSourceLab logic analysers.

There are two groups. **PM2528 SA** is a signature analyser for the dIAG28 Testrom. The others show what the CPU sends to the option boards behind the galvanic separation, and most of them work without those boards.

## Overview
| Decoder | Shows | Stacked on | Boards needed |
| - | - | - | - |
| [PM2528 SA](#pm2528-sa) | Signatures of the dIAG28 Testrom | - | - |
| [PM2528 N30](#pm2528-n30) | The serial lines that the galvanic separation [N30](../Hardware/N30/README.md) makes of the CPU bus | - | None |
| [PM2528 N31](#pm2528-n31) | The reading and the output voltage of the analog output [N31](../Hardware/N31/README.md) | PM2528 N30 | None |
| [PM2528 N32](#pm2528-n32) | The traffic with the IEC bus interface [N32](../Hardware/N32/README.md) | PM2528 N30 | N30 and N32 |
| [PM2528 N34](#pm2528-n34) | The reading, the codes and **PRINT** of the BCD output [N34](../Hardware/N34/README.md) | PM2528 N30 | None |

Everything is in `Data/DSView`: the decoders in `Decoders`, ready settings in `Configurations` and an example in `Captures`.

> [!NOTE]
> The decoders for N30, N31, N32 and N34 have not been compared with the real boards. PM2528 N32 has only run on the firmware in an emulator, with a model of the card.

## Installing
1. Copy the folders from `Data/DSView/Decoders` into DSView's `decoders` folder (on Windows usually `C:\Program Files\DSView\decoders`). The stacked decoders also need `pm2528-N30`, from the same version of this repository.
2. Restart DSView.

## Connecting to socket X30
This is the setup for PM2528 N30 and the decoders stacked on it. The connections for PM2528 SA are in the [dIAG28 manual](../CustomFirmware/dIAG28/Manual.md#connecting-the-analyser).

> [!WARNING]
> **-5V** belongs to the measuring circuit, which floats with the input terminals. The analyser connects it to the ground of the computer, so whatever is on the 0 socket ends up at computer ground too. Leave the input terminals open, or use only a floating low-voltage source such as a battery. Never measure mains or other high voltages with the analyser connected.

1. Switch the meter off and pull the mains plug. Put the [Risercard](Risercard/README.md#n30-in-socket-x30) in socket X30, without N30 in it. The jumpers don't matter, and the two power LEDs stay dark in this slot.
2. Fit a resistor of 4.7 to 10 kΩ (for example 6k8) between TPA16 (**D6**) and TPA11 (supply zero). Without it the meter can switch to High Speed Mode: see [The resistor on D6](#the-resistor-on-d6).
3. Connect the six signals below to the pins on the instrument side of the riser, with the analyser ground on **-5V** (TPA12), the logic 0 of the CPU side. In X30, TPA02 is not -5V.
4. Load `Configurations/PM2528-N30.dsc` with *File › Load Configuration*. It names the channels as in the table, sets the sample rate and the threshold, and adds the decoder PM2528 N30.
5. Add a stacked decoder if needed.

| Signal | X30 pin | Risercard | Channel |
| - | -: | - | -: |
| **A3** | 19 | TPA19 | 0 |
| **A4** | 17 | TPA17 | 1 |
| **D6** | 16 | TPA16 | 2 |
| **D7** | 14 | TPA14 | 3 |
| **/WR** | 15 | TPA15 | 4 |
| **READ** | 18 | TPA18 | 5 |
| Ground (**-5V**) | 12 | TPA12 | GND |

![Risercard analyser connection points for the PM2528 N30 decoder](assets/N30_Riser_AnalyserPoints.png "Risercard in socket X30: the connection points of the logic analyser")

**Without the configuration file:** sample at **20 MHz** (the strobes are 1.3 µs long), with the threshold at **2.0 V**: the CPU drives a 1 to at least 2.4 V and a 0 to at most 0.45 V. Then add the decoder and assign the channels: it asks for the signals in the order of the table, so channel 0 to 5 from top to bottom.

**With N30 in place** the riser first needs a small change, and the resistor has to come out: see [N30 in socket X30](Risercard/README.md#n30-in-socket-x30).

### The resistor on D6
The firmware reads the [option strap](../Hardware/N30/Operation.md#option-strap) of N30 on D6 before each measurement. With X30 empty, only the pull-up R1818 (51k1) on N1 drives D6, and that is too slow for the 1.3 µs strobe. The CPU can then read a 0, and the firmware switches High Speed Mode (HSM) on. The meter gives a reading about every 70 ms (170 ms with HR), and the last digit with HR goes in steps of 5.

One such read is enough: the firmware switches HSM on, but never off. It stays on until a function or mode key is pressed or the meter is switched off.

| From | To |
| - | - |
| X30 pin 16 (**D6**), TPA16 on the riser | X30 pin 11 (supply zero ▽2), TPA11 on the riser |

- The CPU logic runs between -5 V and 0 V, so supply zero is logic 1. Don't use pin 7 or 8: those belong to the outguard side.
- Fit it with the meter off and the mains plug out.
- It does the same as strap X3010-X3011 on the card. Remove it when N30 goes back in.

## PM2528 N30
This decoder takes the place of the card N30: it reads the CPU bus and shows the serial lines that N30 would make of it. How the card does that is on the [N30 Operation](../Hardware/N30/Operation.md) page.

| Row | Shows |
| - | - |
| DA0 | Level of **DA0**, from the first write to 0x08 |
| CLOCK | Each **CLOCK** pulse, numbered from the last change of the device select |
| DLEN1, DLEN2, DLEN3 | Level of each select line, from the first write to 0x10 |
| DA1 | The bit on D7 at each read of 0x08, drawn up to the **CLOCK** pulse that follows |
| Strap | The [option strap](../Hardware/N30/Operation.md#option-strap) on D6 at each read of 0x08 |
| Warnings | An access that makes no **CLOCK** pulse because the one-shot is still running, a sample rate that is too low, or two channels that are equal during the whole capture |

- **Option** *One-shot delay to CLOCK*: the time from the end of an access to the **CLOCK** pulse, 15 µs by default.
- A **CLOCK** pulse can come after the CPU has already changed the device select; the decoder keeps that order, as the card does. The delay of the optocouplers is not included.
- With X30 empty, **DA1** has no meaning, and the Strap row shows the resistor instead of a strap.
- If the firmware finds no IEC board at start-up, it sends each reading in the format of N34. N31 always gets it.

## PM2528 N31
This decoder shows what the analog output receives over **DLEN1**, and the output voltage it would make of it. See [N31 Operation](../Hardware/N31/Operation.md).

| Row | Shows |
| - | - |
| Bits | **DA0** at each **CLOCK** pulse while **DLEN1** is high |
| Digits | The six digits, D0 first. The digits that DIGIT SELECT passes on have another colour |
| Reading | The digits in the order of the display (D5 ... D0), without sign and decimal point: these are not sent |
| Output HI | The calculated voltage on **HI**, from the end of a transfer to the end of the next, with the number N in the counters |
| Warnings | A transfer that does not have 24 clocks, or a digit above 9 |

- **Option** *DIGIT SELECT (S3101)*: the position of the switch to be simulated, A to G.
- The settling time of the output filter is not included.
- A blank digit on the display is sent as 0.

## PM2528 N32
This decoder shows the traffic between the CPU and the IEC bus interface: the words, the characters on the bus and the messages they make. The firmware only uses this protocol when it finds the card at start-up, so N30 and N32 have to be fitted. See [N32 Operation](../Hardware/N32/Operation.md).

| Row | Shows |
| - | - |
| Bits | **DA0** at each **CLOCK** pulse of a word to the card, and **DA1** at each read |
| Words | The data and control byte to the card, the status and the received byte from the card, with their [signals](../Hardware/N32/Operation.md#status-and-control-words) |
| Characters | Each character that goes to the bus or comes from it |
| Messages | Complete readings, commands with their meaning, serial polls with the status byte, a device trigger (GET), and a start from the rear BNC |
| SRQ | The time that the CPU requests service (`rsv` = 1) |
| Warnings | A word that the SAA1060 would not accept, an illegal digit in a command, a reading that the controller stopped, or words that are meant for N34 |

- There are no options.
- The decoder sees the bus only through the CPU: addressing and the handshake lines are handled by the HEF4738V and are not visible here.

## PM2528 N34
This decoder shows what the BCD output receives over **DLEN2** and **DLEN3**: the digits, the codes, the reading they make together and the **PRINT** pulse. See [N34 Operation](../Hardware/N34/Operation.md).

| Row | Shows |
| - | - |
| Bits | **DA0** at each **CLOCK** pulse of a word, and the load clock after it |
| Digits and codes | D0 to D3 in the **DLEN2** word; D4, D5, polarity, function and range in the **DLEN3** word, with their [codes](../Hardware/N34/Operation.md#the-codes). Blanked digits have another colour |
| Reading | The complete reading, for example `+16.288 V (V DC, 20 V range)`, from the load clock to the next reading |
| PRINT | The **PRINT** pulse, calculated from the typical values: 40 µs after **DLEN3** drops, 900 µs long |
| Warnings | A word that the SAA1060 would not accept, a digit or code that is not valid, or a **DLEN3** word that isn't a reading |

- There are no options.
- The decimal point and the unit are not sent to N34. The decoder adds them from the function and range codes, as the firmware does for the display.
- Function code 4 is used for both V AC and Vhf, code 1 for Ω 2-wire and 4-wire, and code 7 for all Vpeak functions. The decoder can't tell these apart.
- With an IEC board in the meter, the same select lines carry another protocol, and the decoder shows no readings.

## PM2528 SA
This is a signature analyser for the tests of the [dIAG28 Testrom](../CustomFirmware/dIAG28/README.md), based on the Signature decoder of sigrok. What signatures are and how to read them is on the [Signature analysis](../CustomFirmware/dIAG28/SignatureAnalysis.md) page. It can be installed alongside the original decoder.

**What it adds.** The original has no QUAL input, and it only looks at START and STOP on clock edges, so it misses the short **SRUP** pulse. PM2528 SA has an optional QUAL channel (active level selectable, low by default) and latches the START and STOP edges. STOP is optional too: connect **SRUP** to START only, and it's used for both.

**Sample rate.** Sample at **5 MHz or more**. A **PROG** pulse is only about 1.8 µs low: at 1 MHz it's just 1-2 samples, and a pulse can fall between samples, which gives a wrong signature.

**What it shows.** Each signature comes with the number of counted clocks, e.g. `54H9 (48 clocks)`. A round has 16 steps, and each step writes every port of the device once, so a device with three ports written gives 48 clocks and one with four ports 64. The Warnings row shows:

| Warning | Meaning |
| - | - |
| Unstable | The signature differs from the one in the previous window: a bad probe contact or sampling rather than a fault |
| Sample rate too low | A CLOCK pulse is shorter than 3 samples (given once) |
| Logic 0, Logic 1 | The signature is `0000`, or the logic-1 value for the counted clocks (for example 17: `UFP6`, 48: `59A4`, 64: `A70F`): a stuck line, or the probe on ground or the logic-1 reference |

**Configuration and example**
- `Configurations/PM2528-SA_DSView.dsc`: open it with *File › Load Configuration*. It names the channels (0 **SRUP**, 1 **PROG**, 2 /CS, 4 DATA), sets 5 MHz and a threshold of 2.0 V, and adds the decoder with START = **SRUP**, CLOCK = **PROG**, QUAL = /CS and DATA. The page of each test gives the changes it needs.
- `Captures/Testrom_D201.2.dsl`: a capture of D201 pin 2 (P40) during test 2, with /CS on D201 pin 6. Open it with *File › Open*; it decodes to `54H9 (48 clocks)` every round.

![DSView: PM2528 SA on D201 pin 2](assets/Testrom_D201.2_screenshot.png)

## Problems
| What you see | Cause and remedy |
| - | - |
| "... are always equal: check the channel settings" (N30) | Two signals are assigned to the same channel, or a probe is loose. Each PM2528 N30 decoder that is added has its own channel settings |
| N31 shows 0 V and "18 clocks instead of 24" | **D7** is on the wrong channel |
| "Words for the BCD output (N34)" (N32) | The firmware found no IEC board at start-up |
| "Not a reading (traffic for N32?)" (N34) | There is an IEC board in the meter, or the capture started in the middle of a reading |
| The Strap row shows 0, and there is a reading about every 70 ms | High Speed Mode: see [The resistor on D6](#the-resistor-on-d6) |
| "returned a result with an error set" | An old version of the decoder is still installed. Copy the folders again and restart DSView |

---
<!-- menu: made by a script, do not edit -->
**Tools:** [Overview](README.md) · [Equipment and software](Equipment/README.md) · [Risercard](Risercard/README.md) · **DSView decoders**
<!-- /menu -->
