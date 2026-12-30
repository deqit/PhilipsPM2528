# Tools · DSView decoders · Connecting to socket X30
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · [Risercard](../Risercard/README.md) · [Reed relay](../ReedRelay/README.md) · [**DSView decoders**](README.md)<br>
**DSView decoders:** [Overview](README.md) · **Connecting** · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · [PM2528 SA](SA.md) · [Problems](Problems.md)
<!-- /menu -->

This is the setup for PM2528 N30 and the decoders stacked on it. The connections for PM2528 SA are in the [dIAG28 manual](../../CustomFirmware/dIAG28/Manual.md#connecting-the-analyser).

> [!WARNING]
> **-5V** belongs to the measuring circuit, which floats with the input terminals. The analyser connects it to the ground of the computer, so whatever is on the 0 socket ends up at computer ground too. Leave the input terminals open, or use only a floating low-voltage source such as a battery. Never measure mains or other high voltages with the analyser connected.

1. Switch the meter off and pull the mains plug. Put the [Risercard](../Risercard/README.md#n30-in-socket-x30) in socket X30, without N30 in it. The jumpers don't matter, and the two power LEDs stay dark in this slot. Leave the plug off the switch connector **J1**: pin 15 is **/WR** here.
2. Fit a resistor of 4.7 to 10 kΩ (for example 6k8) between TPA16 (**D6**) and TPA11 (supply zero). Without it the meter can switch to High Speed Mode: see [The resistor on D6](#the-resistor-on-d6).
3. Connect the six signals below to the pins on the instrument side of the riser, with the analyser ground on **-5V** (TPA12), the logic 0 of the CPU side. In X30, TPA02 is not -5V.
4. Load `Configurations/PM2528-N30.dsc` with *File › Load Configuration*. It names the channels as in the table, sets the sample rate and the threshold, and adds the decoder PM2528 N30.
5. Add a stacked decoder if needed. For N31, N32 and N34 there are ready configurations, to load instead of the one in step 4:

| Configuration | Decoders | Capture |
| - | - | - |
| `PM2528-N30.dsc` | PM2528 N30 | 5 ms, from a falling edge of **/WR** |
| `PM2528-N31.dsc` | PM2528 N30 and N31, DIGIT SELECT in position A | 20 ms, from a falling edge of **/WR** |
| `PM2528-N32.dsc` | PM2528 N30 and N32 | 100 ms, from a falling edge of **/WR** |
| `PM2528-N34.dsc` | PM2528 N30 and N34 | 20 ms, from a falling edge of **/WR** |

That is enough for one reading. To follow several readings, or the start-up of the meter, set a longer time in DSView and keep the sample rate at 20 MHz.

The six connections are the same for all four:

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

**With N30 in place** remove the LED jumpers **JP20** and **JP21** from the riser first, and take the resistor out: see [N30 in socket X30](../Risercard/README.md#n30-in-socket-x30).

## The resistor on D6
The firmware reads the [option strap](../../Hardware/N30/Operation.md#option-strap) of N30 on D6 before each measurement. With X30 empty, only the pull-up R1818 (51k1) on N1 drives D6, and that is too slow for the 1.3 µs strobe. The CPU can then read a 0, and the firmware switches High Speed Mode (HSM) on. The meter gives a reading about every 70 ms (170 ms with HR), and the last digit with HR goes in steps of 5.

One such read is enough: the firmware switches HSM on, but never off. It stays on until a function or mode key is pressed or the meter is switched off.

| From | To |
| - | - |
| X30 pin 16 (**D6**), TPA16 on the riser | X30 pin 11 (supply zero ▽2), TPA11 on the riser |

- The CPU logic runs between -5 V and 0 V, so supply zero is logic 1. Don't use pin 7 or 8: those belong to the outguard side.
- Fit it with the meter off and the mains plug out.
- It does the same as strap X3010-X3011 on the card. Remove it when N30 goes back in.

---
<!-- menu: made by a script, do not edit -->
**DSView decoders:** [Overview](README.md) · **Connecting** · [PM2528 N30](N30.md) · [PM2528 N31](N31.md) · [PM2528 N32](N32.md) · [PM2528 N34](N34.md) · [PM2528 SA](SA.md) · [Problems](Problems.md)
<!-- /menu -->
