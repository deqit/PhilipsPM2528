# Firmware · Task: Measure
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [**Philips firmware**](README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · **Measure** · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->

`TaskMeasure` (0x0c3f, TaskFlags bit 2) runs one measurement: it waits for the input to settle, synchronises with the mains, runs the A/D conversion and checks the range. The task is a sequencer: [MeasurementSequencer](Memory.md#0x23-taskflags-and-0x24-measurementsequencer) (0x24) holds one bit per step, and each pass through the main loop runs one step (or one 10 ms tick of a wait). So keys and the IEC bus stay responsive during a measurement.

## Flow
```mermaid
flowchart TD
    INIT["Init<br/>clear Acc, pick the wait, pulse SAZ"] --> SETTLE["Settle<br/>wait in 10 ms ticks"]
    SETTLE --> SYNC["Mains sync<br/>pre-wait, then wait for D7 or D6"]
    SYNC --> CONV["Convert<br/>PerformOneMeasurement"]
    CONV --> RANGE{"Range check"}
    RANGE -- "too high or too low,<br/>autorange" --> STEP["Next range, HSM,<br/>settle check"]
    STEP --> RECONF(["Reconfigure"])
    RANGE -- "in range or overload" --> EVAL{"Evaluate"}
    EVAL -- "HR: second conversion" --> SETTLE
    EVAL -- "settle check: not stable yet" --> INIT
    EVAL -- "done" --> COMP(["Compute"])
```

## Init
Step 0x01 (`stepInit`) clears the accumulator Acc (0x30-0x33), which collects the conversions of one measurement, and chooses the wait for the next step:
- normally the settling time from [Reconfigure](Reconfigure.md#settling-time) (SettleDelay10ms, 0x22);
- during a settle check, a short wait before the first conversion only: 250 ms for AC functions, 50 ms in Ω2W range 5, 500 ms in Ω2W range 6, none otherwise. The same short table is used when SettleDelay has bit 7 set (high Ω with MAN or EXT).

It then pulses **SAZ** to put the ADC (N20) in auto-zero, and moves on to Settle.

> [!NOTE]
> The normal settling time is only waited when RangeFlags (0x25) bit 1 is set. Reconfigure sets that bit for Vpeak and for MAN/EXT starts; with the internal trigger the conversion only gets the fixed pre-wait of the next step. This is how the code reads, but the exact use of bit 1 still has to be checked.

## Settle
Step 0x02 (`stepSettle`) counts the wait down, one `Delay10msecs` per pass through the main loop. Then it loads the pre-wait for the mains sync: 30 ms when the conversion runs in High Speed Mode (HSM, R7 bit 2), 80 ms otherwise.

## Mains sync
Step 0x04 (`stepMainsSync`) first counts the pre-wait down. An HSM conversion starts right after it. Otherwise the step waits for a mains edge on the status port D1814 (MOVX 0x20): D7 low, or D6 low. [RangeFlags](Memory.md#0x25-rangeflags) bit 2 chooses which one, and it toggles after every sync, so successive conversions start alternately on D7 and D6.

The ramp-up of a normal conversion lasts 100 ms, five mains periods at 50 Hz (and at 60 Hz, because the ADC clock changes with S1801A), so mains hum integrates to zero.

## Convert
Step 0x08 (`stepConvert`) calls `PerformOneMeasurement` (0x087f):
1. Pulse **SRUP**: N20 starts the ramp-up.
2. Clear the CPU's timer and start counting on T1: it counts the **XC20** overflows of the counter, one per 20 000 clock pulses.
3. With R7 bit 2 set, switch **HSM** on (P1.3): a 20 ms ramp-up instead of 100 ms.
4. Poll **AZ** on P1.0 until N20 reports the end of the ramp-down. No **AZ** within 326 ms means overload (F0 = 1).
5. Stop the timer, take the polarity from **POL** (P1.4) and the crest-factor flag **/CFI** from D1703 P4 bit 3 (F1 = 1).
6. Pulse **SAZ** (and switch **HSM** off).
7. Combine the timer (steps of 20 000, converted to BCD and doubled) with the five digits of the counter D1806 (MOVX 0x00-0x04) into Reading (0x2C-0x2F). With **HSM** the result is halved and multiplied by 10, a net ×5, to make up for the shorter ramp-up.

The ADC itself is described on the [ADC](../Hardware/ADC/README.md) page.

For Vpeak with MAN or EXT, the step then reads N27's **/BSY** (D1703 P4 bit 1). When the peak changed during the conversion, the reading is thrown away and Reconfigure waits for the next stable peak.

## Range check
Step 0x10 (`stepRangeCheck`) runs with the interrupt off and compares the top byte of the reading (0x2D, the two highest digits) with fixed limits:

| Reading | Autorange on | Autorange off |
| - | - | - |
| 240 000 counts or more | Next range up, or overload at the highest range | Overload (F0) |
| 220 000 up to 240 000 | Next range up | Kept |
| 20 000 up to 220 000 | Kept | Kept |
| Below 20 000 | Next range down (Ω2W ranges 6 and 7 jump straight to range 4) | Kept |

The top of the scale of the 2 V range is 200 000 counts, so the instrument steps up at 110 % and down at 10 % of the range. That's the manual's overrange of 24 000 in 4½-digit counts.

After a range step, the step sets R7 = 4 (the next conversion with **HSM**, no mains sync), requests a [settle check](#settle-check) and a new measurement, and the main loop goes back through Reconfigure to set the new range. Otherwise the reading is added to Acc and the sequencer moves on to Evaluate.

## Evaluate
Step 0x20 (`stepEvaluate`) decides what happens with the reading:
- **Settle check pending:** see below.
- **Overload:** straight to Compute, which passes the overload on to the display.
- **HR in V DC, Ω2W, Ω4W or A DC** (two-sample flag, Mode bit 0): a second conversion follows, without a new settling time. After it, Acc holds the sum of both and is halved: the reading is the average of two conversions.
- **Otherwise:** the start request is cleared, TaskFlags bit 2 is cleared and bit 3 set: on to [Compute](Compute.md).

### Settle check
After every autorange step, and for an external, MAN or IEC start in Ω2W ranges 5-7, TaskFlags bit 7 asks for a settle check: HSM conversions (without mains sync) until the reading is stable.
- With the internal trigger the check ends after the first HSM conversion: the bit is cleared and a normal measurement is requested. The HSM reading is not shown.
- With MAN or EXT, in Ω2W ranges 5-7 and in the AC functions, each HSM reading is compared with the previous one. When the sign and the first digit pair are equal and the next digit pair is 0 to 3 higher than before, the check ends and a normal measurement starts. Otherwise the new reading is kept and another HSM conversion follows.
- An overload during the check restarts it; after 70 conversions it gives up and the overload is shown.

> [!NOTE]
> The stability test is one-sided: a reading that keeps falling never counts as stable, and it subtracts the BCD digits as a binary number (49 to 50 counts as 7). There is no retry limit for this case. See [Bugs and quirks](ProgramFlow.md#bugs-and-quirks).

After power-on, when the first reading needs an autorange step, the next conversions are fast ones, 30 ms after the relays change.

### Vpeak amplitude
In Vpeak amplitude (ID 11), N27 measures the high and the low peak one after the other. After the first conversion (SEL = 0, high peak) the task switches N27 to the low peak (D1703 P50 = SEL = 1), waits 200 ms and converts again. Acc collects both, so the result is the peak-to-peak value.

---
<!-- menu: made by a script, do not edit -->
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · **Measure** · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->
