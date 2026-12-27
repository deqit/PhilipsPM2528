# Firmware · Boot
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [**Philips firmware**](README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · **Boot** · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->

After reset the CPU jumps from 0x000 to `Boot` (0x096b). Boot sets the defaults, finds out whether an IEC board is fitted, checks the TEST ADC switch and then falls into the main loop. A watchdog restart re-enters Boot halfway, at 0x0986.

## Flow
```mermaid
flowchart TD
    RESET(["Reset (0x000)"]) --> DEF["Defaults<br/>V DC, autorange, range 5, internal trigger"]
    DEF --> IND["Mode LEDs on N2<br/>(0x0986)"]
    WD(["Watchdog restart"]) -.-> IND
    IND --> IEC{"IEC board<br/>answers?"}
    IEC -- "yes" --> INIT["Initialise the IEC board"]
    IEC -- "no" --> TEST
    INIT --> TEST{"S1801B<br/>TEST ADC?"}
    TEST -- "yes" --> TLOOP["ADC test loop"]
    TLOOP --> TEST
    TEST -- "no" --> MAIN(["Main loop"])
```

## Defaults
`Boot` (0x096b-0x0985) puts the instrument in a known state. The bits of each byte are listed on the [Memory](Memory.md#internal-memory-ram) page:

| What | Value | Meaning |
| - | - | - |
| P1 | watchdog, **HSM** and **SRUP** low | ADC idle |
| FuncRange (0x20) | 0x0D | V DC, autorange on, range 5 (20 V) |
| Mode (0x21) | 0x80 | HR off, OFFSET off, internal trigger, start request set |
| ZeroTrim (0x28) | 0 | No input offset compensation |
| TaskFlags (0x23) | 0x02 | Reconfigure requested |
| MeasurementSequencer (0x24), RangeFlags (0x25) | 0 | |
| N2 D201 | keyboard rows off, OFFSET and HR LEDs off | |

So the instrument always starts in V DC, autorange. The first relay writes after power-on are those of V DC range 5.

## IEC board detection
From 0x0986 the code is shared with the watchdog restart:
1. `ShowModeIndicators` lights the function, trigger, AUTO, HR and OFFSET LEDs on N2.
2. `ReadInterfaceStatus` pulses **DLEN2** on N30 and reads 8 bits of **DA1** from the option bus. A status of 0x00 or 0xFF means nobody answered: no IEC board. That's also what an N34 BCD board returns, so N34 isn't detected; it simply gets the readings when no IEC board was found.
3. With an IEC board, InterfaceCtrl (0x3B) is set to 0x12 (board present), the IEC status and parser state are cleared, the control byte is written to the board and `HandleIecBoardEvent` reads its first status.

N26 (Vhf) and N27 (Vpeak) are not detected here. They are checked when their key is pressed, see [Interrupts](Interrupts.md#keys).

## ADC test loop
Bit 4 of the status port D1814 (MOVX 0x20) is the TEST ADC switch S1801B. When it's set to test, Boot doesn't start the main loop but runs `testAdcMode` (0x09b0):
1. D1702 P6 = 0001: enables the external supply line **/ES_Enable** and makes the ADC multiplexer D1101 select Y0 (ADC TEST, R1104/R1105 to measuring zero).
2. Wait 3 × 10 ms.
3. Run one conversion in High Speed Mode (HSM) (`PerformOneMeasurement`, R7 = 4) and show the raw reading (0x2D-0x2F) and its sign on the display.
4. Read the switch again: still on test, repeat from step 1; switched back, continue with the normal start.

The loop runs without interrupts, keys or tasks, so it tests the ADC (N20/N21) on its own, without the input path and the signal cards.

> [!NOTE]
> The 50/60 Hz part of the same switch (S1801A) isn't read by the firmware at all: it only selects the ADC clock in hardware.

## Into the main loop
`normalStartup` (0x09d5) pulses **ENI**, the watchdog and **SAZ**, then falls into `MainLoop` (0x09d9). The main loop selects register bank 0, enables the external interrupt, starts the 2 MHz ADC clock on T0, pulses the watchdog and runs the task of the lowest set bit in TaskFlags. Because Boot left TaskFlags at 0x02 and the start request set, the first task is [Reconfigure](Reconfigure.md), which sets the relays for V DC range 5 and starts the first measurement.

## Watchdog restart
The watchdog D1807 needs a pulse from the main loop. When it fires, its interrupt lands in `ExtIrqHandler`, which recognises it (status port bit 5 low) and recovers at `watchdogRecovery` (0x0084):
- requests a reconfigure and clears the measurement sequencer;
- with the internal trigger, sets the start request (Mode bit 7);
- rewrites its own return address on the stack to 0x0986 (stack pointer 1) and returns with `RETR`.

The CPU then continues at 0x0986: LEDs, IEC board detection, test switch and the main loop. FuncRange and Mode are kept, so the instrument carries on in the function and range it was in.

---
<!-- menu: made by a script, do not edit -->
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · **Boot** · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->
