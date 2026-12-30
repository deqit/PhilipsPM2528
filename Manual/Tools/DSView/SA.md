# Tools · DSView decoders · PM2528 SA
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [Risercard](../Risercard/README.md) · [Reed relay](../ReedRelay/README.md) · [**DSView decoders**](README.md)<br>
**DSView decoders:** [Overview](README.md) · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · **PM2528 SA** · [Problems](Problems.md)
<!-- /menu -->

This decoder is a signature analyser for the tests of the [dIAG28 Testrom](../../CustomFirmware/dIAG28/README.md). It is based on the Signature decoder of sigrok, and can be installed alongside it. What signatures are and how to read them is on the [Signature analysis](../../CustomFirmware/dIAG28/SignatureAnalysis.md) page.

> [!IMPORTANT]
> PM2528 SA works on its own, without PM2528 N30, and it isn't connected to socket X30. How to connect it is described on the dIAG28 pages: see [Connecting the analyser](../../CustomFirmware/dIAG28/Manual.md#connecting-the-analyser), and the page of each test for the pins to measure. The configuration `Configurations/PM2528-SA.dsc` names the channels and adds the decoder.

| Row | Shows |
| - | - |
| Bits | START, STOP and the value of DATA at each counted clock, only with the option *Enable bit level annotations* on |
| Signatures | The signature of each round with the number of counted clocks, for example `54H9 (48 clocks)` |
| Warnings | A signature that is unstable, a sample rate that is too low, or a line that is always 0 or 1: see [Warnings](#warnings) |

- **Options:** the edges of START, STOP and CLOCK, the active level of QUAL, and the bit level annotations. By default START and STOP work on the rising edge, CLOCK on the falling edge, and QUAL is active low.
- **QUAL** is optional. Without it, every clock counts.
- **STOP** is optional too: connect **SRUP** to START only, and it's used for both.
- **Sample rate:** 5 MHz or more. A **PROG** pulse is only about 1.8 µs low: at 1 MHz it's just 1-2 samples, and a pulse can fall between samples, which gives a wrong signature.
- **Number of clocks:** a round has 16 steps, and each step writes every port of the device once. A device with three ports written gives 48 clocks, one with four ports 64.
- **Differences with the original decoder:** that one has no QUAL input, and it only looks at START and STOP on clock edges, so it misses the short **SRUP** pulse. PM2528 SA remembers the START and STOP edges.

## Warnings
| Warning | Meaning |
| - | - |
| Unstable | The signature differs from the one in the previous round: a bad probe contact or sampling rather than a fault |
| Sample rate too low | A CLOCK pulse is shorter than 3 samples (given once) |
| Logic 0, Logic 1 | The signature is `0000`, or the logic-1 value for the counted clocks (for example 17: `UFP6`, 48: `59A4`, 64: `A70F`): a stuck line, or the probe on ground or the logic-1 reference |

## Configuration
`Configurations/PM2528-SA.dsc` sets a sample rate of 5 MHz and a threshold of 2.0 V. Open it with *File › Load Configuration*. The page of each test gives the changes it needs.

| Signal | Input of the decoder | Channel |
| - | - | -: |
| **SRUP** | START | 0 |
| **PROG** | CLOCK | 1 |
| /CS | QUAL | 2 |
| DATA | DATA | 4 |

## Example
![DSView: PM2528 SA on D201 pin 2](assets/SA_D201.2.png "DSView: the signature of D201 pin 2 during test 2, with the decoder PM2528 SA")

The signature of D201 pin 2 (P40) during [test 2](../../CustomFirmware/dIAG28/Test02.md), with QUAL on /CS, pin 6 of D201:
- Each **SRUP** pulse ends a round and starts the next one.
- Every round gives the same signature, `54H9` with 48 clocks, so the signal is stable.
- The capture is in `Captures/Testrom_D201.2.dsl`: open it with *File › Open*.

---
<!-- menu: made by a script, do not edit -->
**DSView decoders:** [Overview](README.md) · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · **PM2528 SA** · [Problems](Problems.md)
<!-- /menu -->
