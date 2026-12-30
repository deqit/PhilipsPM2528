# Tools · DSView decoders · Problems
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [Risercard](../Risercard/README.md) · [Reed relay](../ReedRelay/README.md) · [**DSView decoders**](README.md)<br>
**DSView decoders:** [Overview](README.md) · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · [PM2528 SA](SA.md) · **Problems**
<!-- /menu -->

The Decoder column shows which decoder gives the message. The N31, N32 and N34 decoders always run together with PM2528 N30, so its messages can appear there too.

| Decoder | What you see | Cause and remedy |
| - | - | - |
| [N30](N30.md) | "... are always equal: check the channel settings" | Two signals are assigned to the same channel, or a probe is loose. Each PM2528 N30 decoder that is added has its own channel settings |
| [N30](N30.md) | The Strap row shows 0, and there is a reading about every 70 ms | High Speed Mode: see [The resistor on D6](Connecting.md#the-resistor-on-d6) |
| [N31](N31.md) | The output is 0 V, with "18 clocks instead of 24" | **D7** is on the wrong channel |
| [N32](N32.md) | "Words for the BCD output (N34) ..." | The firmware found no IEC board at start-up |
| [N34](N34.md) | "... not a reading (traffic for N32?)" | There is an IEC board in the meter, or the capture started in the middle of a reading |
| [SA](SA.md) | The signature is wrong, and the number of clocks is too high, for example 112 instead of 48 | QUAL is not assigned, so the clocks of the other expanders count too. Set QUAL to the channel of /CS |
| [N30](N30.md), [SA](SA.md) | "... raise the sample rate" | The sample rate is too low: use 20 MHz for N30 and the decoders stacked on it, and at least 5 MHz for SA |
| All | "returned a result with an error set" | An old version of the decoder is still installed. Copy the folders again and restart DSView |

---
<!-- menu: made by a script, do not edit -->
**DSView decoders:** [Overview](README.md) · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · [PM2528 SA](SA.md) · **Problems**
<!-- /menu -->
