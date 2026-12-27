# Firmware · Task: Reconfigure
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [**Philips firmware**](README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · **Reconfigure** · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->

`TaskReconfigure` (0x09fa, TaskFlags bit 1) turns the settings in [FuncRange](Memory.md#0x20-funcrange) (0x20) and [Mode](Memory.md#0x21-mode) (0x21) into relay and multiplexer settings, writes them to the expanders D1701-D1703, and then decides whether a measurement can start. It runs after every key press and IEC command, and before every measurement: even with nothing changed, each reading starts by writing the relays again.

## Flow
```mermaid
flowchart TD
    START(["Reconfigure"]) --> CLR["Clear task flags 0-4"]
    CLR --> STRAP["Read option strap on N30<br/>D6 = 0: force HSM"]
    STRAP --> WAIT{"Vpeak waiting<br/>for a trigger?"}
    WAIT -- "no" --> PATH["BuildSignalPath<br/>relay bytes + settle time"]
    PATH --> WRITE["Write D1701, D1702, D1703"]
    WRITE --> DH{"Data hold active?<br/>(internal trigger, not Vhf)"}
    DH -- "yes" --> AGAIN["Request reconfigure again<br/>(reading frozen)"]
    DH -- "no" --> FUNC{"Function"}
    WAIT -- "yes" --> VP
    FUNC -- "Vpeak high/low,<br/>MAN or EXT" --> VP["Arm N27, wait for /STADC<br/>blink the trigger LED"]
    FUNC -- "other" --> REQ{"Start request?"}
    VP -- "stable peak" --> GO
    REQ -- "yes" --> GO["Start the measurement<br/>sequencer = init, TaskFlags bit 2, IEC BSY"]
    REQ -- "no" --> IDLE(["Main loop: idle until a start"])
```

## Option strap
Every pass reads the N30 option bus (MOVX 0x08). D6 is the option strap X3010 on N30: with R3019 on -5 V (D6 = 0) the firmware switches High Speed Mode (HSM, Mode bit 2) on every time, so the instrument always measures with 20 ms integration. With the strap on LGND2 (D6 = 1) nothing changes. See [N30 Schematics](../Hardware/N30/Schematics.md#read-buffer-and-strap).

## Signal path
`BuildSignalPath` (0x0b21) jumps through `SignalPathJumpTable` (0x0b3f) to a case per function and returns the relay bytes in R2-R7:

| Register | Expander port | What it switches |
| - | - | - |
| R2 | D1701 P4, P5 | N23 current source, K1307 |
| R3 | D1701 P6, P7 | Current shunt relays K1606-K1610 |
| R4, R5 | D1702 P4-P7 | Relays via the ULN2003, ADC multiplexer D1101, N26 relays |
| R6, R7 | D1703 P5-P7 | N27, N25 and K1609; the high nibble of R7 holds the conversion flags (**HSM**) |

| Function | Case | Notes |
| - | - | - |
| V DC | `caseVdc` | Divider and N22 gain by range; ADC input NORM, or FAST in HSM |
| V AC, V DC+AC | `BuildAcPath` | N24 and the RMS converter N25 |
| Ω2W, Ω4W | `BuildOhmPath` | N23 current per range |
| A DC, A DC+AC | `caseAdc`, `caseAdcAc` | Shunt relays per range (0x0aba) |
| °C | `caseTemp` | Ω4W path with the Pt100 range |
| Vhf | `caseVhf` | N26 relays, ADC input RMS |
| Vpeak | `caseVpeak` | N27 high, low or amplitude |

The port bits are listed on the [Ports](Ports.md#expander-ports-8243) page, and the resulting relay states per function and range in the Switching pages of the cards.

### Settling time
`BuildSignalPath` also returns a settling time in 10 ms steps, which Reconfigure stores in SettleDelay10ms (0x22). The [Measure](Measure.md#settle) task waits this long before it converts:

| Function | Settling time |
| - | - |
| DC (V DC, A DC) | 30 ms |
| AC (V AC, V DC+AC, A DC+AC, Vhf) | 400 ms |
| Vpeak | 200 ms |
| Ω2W, Ω4W, °C | none |
| Ω2W, Ω4W from range 6, with MAN or EXT | 1.28 s |

## Data hold
With the internal trigger, and in every function except Vhf, Reconfigure samples the data-hold line from the probe socket: it pulls **/DH_SAMPLE** (D1702 P70) low for 20 µs and reads **/DATAHOLD** on D1703 P4 bit 0. When the hold button of the probe is pressed, no measurement starts: Reconfigure requests itself again and returns, so the display keeps the last reading until the button is released. Vhf skips the check: the HF probe uses the same socket line, and according to the owner's manual it forces data hold in the other functions (with INT start), not in its own.

## Starting the measurement
For all functions except Vpeak high and low with MAN/EXT, the start is simple: when the start request (Mode bit 7) is set, `startMeasurement` (0x0a84) sets the sequencer to init, sets TaskFlags bit 2, clears the conversion counter and sets BSY for the IEC bus. Without a start request the task ends, and the main loop idles until a start arrives.

The start request is set by the display task after every reading (internal trigger), by the INT and MAN keys, by an external start, by the IEC bus and by the watchdog recovery.

> [!NOTE]
> During a settle check with MAN or EXT, Reconfigure sets R7 = 4: the next conversion runs with **HSM** and without mains sync. See [Measure](Measure.md#settle-check).

## Vpeak with MAN or EXT
With a manual or external trigger, Vpeak high and low measure a single event. The trigger doesn't start a conversion, it arms the peak detector:
1. The first pass after the trigger sets RangeFlags (0x25) bit 0 (waiting), clears the start request, presets the result to 45000 (negative for Vpeak high), releases the reset of N27 and shows dashes.
2. Every following pass skips the relays and reads **/STADC** (D1703 P4 bit 2). N27 pulls it low once it has captured a stable peak.
3. Until then the EXT or MAN LED blinks (on and off every 25 × 10 ms), and Reconfigure requests itself again after each 10 ms tick.
4. When **/STADC** goes low, or a new start arrives, the measurement starts.

During the conversion, [Measure](Measure.md#convert) checks N27's **/BSY**: when the peak changed while converting, the reading is discarded and Reconfigure waits for the next **/STADC**.

---
<!-- menu: made by a script, do not edit -->
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · **Reconfigure** · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->
