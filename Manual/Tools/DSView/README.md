# Tools · DSView decoders
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [Risercard](../Risercard/README.md) · **DSView decoders**<br>
**DSView decoders:** **Overview** · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · [PM2528 SA](SA.md) · [Problems](Problems.md)
<!-- /menu -->

This chapter describes the DSView decoders that were made for the PM2528: how to install and connect them, and what they show. [DSView](../Equipment/Bench.md#dslogic-plus-and-dsview) is the program of the DreamSourceLab logic analysers.

There are two groups. **PM2528 SA** is a signature analyser for the dIAG28 Testrom. The others show what the CPU sends to the option boards behind the galvanic separation, and most of them work without those boards.

## Overview
| Decoder | Shows | Stacked on | Boards needed |
| - | - | - | - |
| [PM2528 SA](SA.md) | Signatures of the dIAG28 Testrom | - | - |
| [PM2528 N30](N30.md) | The serial lines that the galvanic separation [N30](../../Hardware/N30/README.md) makes of the CPU bus | - | None |
| [PM2528 N31](N31.md) | The reading and the output voltage of the analog output [N31](../../Hardware/N31/README.md) | PM2528 N30 | None |
| [PM2528 N32](N32.md) | The traffic with the IEC bus interface [N32](../../Hardware/N32/README.md) | PM2528 N30 | N30 and N32 |
| [PM2528 N34](N34.md) | The reading, the codes and **PRINT** of the BCD output [N34](../../Hardware/N34/README.md) | PM2528 N30 | None |

Everything is in `Data/DSView`: the decoders in `Decoders`, ready settings in `Configurations` and an example in `Captures`.

> [!NOTE]
> The decoders for N30, N31, N32 and N34 have not been compared with the real boards. PM2528 N32 has decoded readings on a meter without the cards, with a temporarily changed firmware; commands and serial polls only in an emulator, with a model of the card.

## Installing
1. Copy the folders from `Data/DSView/Decoders` into DSView's `decoders` folder (on Windows usually `C:\Program Files\DSView\decoders`). The stacked decoders also need `pm2528-N30`, from the same version of this repository.
2. Restart DSView.
3. Connect the analyser: see [Connecting to socket X30](Connecting.md), or for PM2528 SA the [dIAG28 manual](../../CustomFirmware/dIAG28/Manual.md#connecting-the-analyser).

---
<!-- menu: made by a script, do not edit -->
**DSView decoders:** **Overview** · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · [PM2528 SA](SA.md) · [Problems](Problems.md)
<!-- /menu -->
