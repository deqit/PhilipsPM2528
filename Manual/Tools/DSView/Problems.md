# Tools · DSView decoders · Problems
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [Risercard](../Risercard/README.md) · [**DSView decoders**](README.md)<br>
**DSView decoders:** [Overview](README.md) · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · [PM2528 SA](SA.md) · **Problems**
<!-- /menu -->

| What you see | Cause and remedy |
| - | - |
| "... are always equal: check the channel settings" (N30) | Two signals are assigned to the same channel, or a probe is loose. Each PM2528 N30 decoder that is added has its own channel settings |
| N31 shows 0 V and "18 clocks instead of 24" | **D7** is on the wrong channel |
| "Words for the BCD output (N34)" (N32) | The firmware found no IEC board at start-up |
| "Not a reading (traffic for N32?)" (N34) | There is an IEC board in the meter, or the capture started in the middle of a reading |
| The Strap row shows 0, and there is a reading about every 70 ms | High Speed Mode: see [The resistor on D6](Connecting.md#the-resistor-on-d6) |
| The signature is wrong, and the number of clocks is too high, for example 112 instead of 48 (SA) | QUAL is not assigned, so the clocks of the other expanders count too. Set QUAL to the channel of /CS |
| "returned a result with an error set" | An old version of the decoder is still installed. Copy the folders again and restart DSView |

---
<!-- menu: made by a script, do not edit -->
**DSView decoders:** [Overview](README.md) · [Connecting](Connecting.md) · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · [PM2528 SA](SA.md) · **Problems**
<!-- /menu -->
