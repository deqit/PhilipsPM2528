# The instrument · How it works
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [**Instrument**](README.md) · [Hardware](../Hardware/README.md) · [Philips firmware](../PhilipsFirmware/README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Instrument:** [Overview](README.md) · **How it works** · [ADC](ADC.md) · [Zeros](Zeros.md) · [Glossary](Glossary.md)
<!-- /menu -->

This page follows a measurement through the meter, from the input to the display, board by board. The functional blocks are described on the [Overview](README.md) page. The [Hardware](../Hardware/README.md) part describes each board.

## Block diagram
```mermaid
flowchart TB
    subgraph AFE["Analog front-end"]
        CS["Current source<br/>N23"]
        IN(["Input terminals<br/>V/Ω, A, 0"])
        PROBE(["Probe socket"])
        REL["Input circuits<br/>relays, divider, shunts<br/>N1"]
        DCA["DC amplifier<br/>N22"]
        HF["HF unit<br/>N26"]
        ACA["AC amplifier<br/>N24"]
        RMS["RMS converter<br/>N25"]
        PEAK["Peak detector<br/>N27"]
        MUX["ADC input multiplexer<br/>N1"]
    end
    ADC["Analog-to-digital converter<br/>N21, N20 and the counter on N1"]
    CPU["Control logic<br/>CPU 8035 and firmware<br/>N1"]
    DU["Display and user interface<br/>digits, lamps, keys<br/>N2"]
    SEP["Galvanic separation<br/>N30"]
    subgraph OG["Outguard (isolated)"]
        AO["Analog output<br/>N31"]
        DIG["IEC bus N32<br/>or BCD output N34"]
    end
    CS -- "Ω, °C" --> REL
    IN <--> REL
    PROBE <-- "Ω 4-wire, °C" --> REL
    PROBE <-- "Vhf" --> HF
    REL -- "Ω, °C" --> MUX
    REL -- "V DC, A DC,<br/>A DC+AC" --> DCA
    REL -- "V AC, V DC+AC,<br/>Vpeak" --> ACA
    DCA -- "A DC+AC" --> ACA
    HF -- "Vhf" --> ACA
    DCA -- "V DC, A DC" --> MUX
    ACA --> RMS
    ACA -- "Vpeak" --> PEAK
    RMS --> MUX
    PEAK --> MUX
    MUX --> ADC
    ADC --> CPU
    CPU <--> DU
    CPU <--> SEP
    SEP --> AO
    SEP <--> DIG
    classDef option stroke-dasharray: 5 4
    class PEAK,HF,SEP,AO,DIG option
```

The dashed boxes are options. The boards are not wired to each other directly: all signals run over the motherboard N1. Its [Overview](../Hardware/N1/README.md#signal-flow) shows the sockets.

The CPU also sets the relays and the multiplexer. Those lines are left out of the diagram.

## From input to 2 V
The converter works best with one fixed range: 2 V at full scale. The input can be anything from 200 mV to 2000 V, or a current, or a resistance. So the job of the front-end is to turn the top of every range into 2 V:
- a voltage that is too high is divided,
- a voltage that is too low is amplified,
- a current is turned into a voltage by a shunt, a resistor that the current flows through,
- a resistance is turned into a voltage by sending a known current through it.

The digits are then the same in every range, and the CPU only has to put the decimal point in the right place.

> [!NOTE]
> In the highest resistance ranges, the calculated voltage is far below 2 V. How the meter makes up for this is still open: see [N23 Operation](../Hardware/N23/Operation.md#how-it-works).

## The path per function
### DC voltage
In the 200 mV and 2 V ranges, the signal goes straight to the DC amplifier N22. In the higher ranges, the divider on the motherboard first makes it 10, 100 or 1000 times smaller. N22 loads the input as little as possible. It amplifies 10 times in the 200 mV range and passes the signal unchanged in the others.

### DC current
The current flows through a shunt on the motherboard, and N22 amplifies the small voltage across it 10 times. Each range uses its own part of the shunt, so the voltage stays low. The µA ranges use a separate set of resistors.

### AC voltage and current
AC voltage goes to the AC amplifier N24. The relays choose the feedback network that gives the right gain for the range. The RMS converter N25 then turns the signal into a DC voltage equal to its true RMS value, because the ADC can only measure DC.

AC current takes the same route, but passes the shunts and N22 first. V AC measures only the AC part of the signal. V DC+AC and A DC+AC include the DC part.

### Resistance and temperature
The meter can't measure a resistance directly. The current source N23 sends a known current through the resistor, from 10 mA in the lowest range down to 1 nA in the highest, and the ADC measures the voltage across it. In Ω 4-wire, separate wires sense this voltage, so the resistance of the test leads doesn't count.

Temperature works in the same way, with a Pt100 sensor as the resistor. The CPU calculates the temperature from the resistance.

### Peak and high-frequency voltage (options)
- **Vpeak:** the peak detector N27 holds the highest or the lowest value of the signal from N24, long enough for the ADC to measure it.
- **Vhf:** the probe and the HF unit N26 make a 100 kHz signal that is as strong as the high-frequency signal at the probe. N24 and N25 measure that signal instead.

## From voltage to reading
The multiplexer connects one of these signals to the converter. The converter goes through three steps:
1. **Auto-zero:** between conversions, the converter measures zero and stores a correction for its own offset.
2. **Ramp-up:** the input voltage charges a capacitor for a fixed time, 200 000 clock pulses or 100 ms. A higher voltage gives a higher charge.
3. **Ramp-down:** a reference voltage of 2 V, with the opposite polarity, discharges the capacitor again. The counter counts the clock pulses until it is empty.

The number of pulses in the ramp-down is the measured value: 200 000 pulses stand for 2 V. The ramp-up takes exactly five periods of a 50 Hz mains voltage, so hum from the mains cancels out. The [ADC](ADC.md) page shows this with scope traces.

The CPU reads the counter and checks whether the value fits the range. Then it applies corrections if needed, such as OFFSET, and sends the digits to the display. If options are fitted, the same reading goes through the galvanic separation N30 to the analog output N31, and to the IEC bus N32 or the BCD output N34.

## Example: 9.788 V in the 20 V range
| Step | What happens | Value |
| - | - | -: |
| Input | V/Ω terminal, function V DC | 9.788 V |
| Divider | Relay K1202 selects the ÷10 tap | 0.9788 V |
| N22 | Passes the signal unchanged | 0.9788 V |
| Ramp-up | Fixed time: 200 000 pulses | 100 ms |
| Ramp-down | 0.9788 V / 2 V × 200 000 pulses | 97 880 pulses, 49 ms |
| Counter | 4 × 20 000, counted by the CPU, and 17 880 in the counter itself | 97 880 |
| Range check | Between 20 000 and 220 000: the range is right | 20 V range |
| Display | Six digits, 097880, with the decimal point of the 20 V range. The last digit only shows with HR on | 9.788 V |

The example of the [PM2528 N34 decoder](../Tools/DSView/N34.md#example) shows the same reading on its way to the BCD output.

## What happens when you press a key
1. The key interrupts the CPU, which stores the new function or range.
2. The CPU sets the relays and the multiplexer for the new signal path.
3. It waits for the signal to settle. After a manual or external start that is 30 ms for DC and 400 ms for AC; with the internal trigger there is only a short fixed wait.
4. It waits for the right moment in the mains period, and starts the conversion.
5. With autoranging on, it goes one range up above 220 000 pulses, or one down below 20 000, and starts again at step 2. After such a step it first makes a quick conversion that is not shown.
6. It shows the reading. With the internal trigger, the next measurement then starts by itself.

The [Philips firmware](../PhilipsFirmware/README.md) part describes each of these steps, starting with the [Program flow](../PhilipsFirmware/ProgramFlow.md).

---
<!-- menu: made by a script, do not edit -->
**Instrument:** [Overview](README.md) · **How it works** · [ADC](ADC.md) · [Zeros](Zeros.md) · [Glossary](Glossary.md)
<!-- /menu -->
