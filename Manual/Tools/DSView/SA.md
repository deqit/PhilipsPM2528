# Tools · DSView decoders · PM2528 SA
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [Risercard](../Risercard/README.md) · [**DSView decoders**](README.md)<br>
**DSView decoders:** [Overview](README.md) · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · **PM2528 SA** · [Problems](Problems.md)
<!-- /menu -->

This is a signature analyser for the tests of the [dIAG28 Testrom](../../CustomFirmware/dIAG28/README.md), based on the Signature decoder of sigrok. What signatures are and how to read them is on the [Signature analysis](../../CustomFirmware/dIAG28/SignatureAnalysis.md) page. It can be installed alongside the original decoder.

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

---
<!-- menu: made by a script, do not edit -->
**DSView decoders:** [Overview](README.md) · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · **PM2528 SA** · [Problems](Problems.md)
<!-- /menu -->
