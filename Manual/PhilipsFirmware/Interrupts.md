# Firmware · Interrupts
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [**Philips firmware**](README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · **Interrupts** · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->

The 8035 has one external interrupt input, and everything that doesn't come from the main loop arrives there: key presses, the external start, IEC board events and the watchdog. `EXTIRQ` (0x003) switches to register bank 1 and saves A; `ExtIrqHandler` (0x0007) finds the source and acts on it. The handler never runs a task itself: it changes the settings and sets task flags, and the main loop does the rest.

## Flow
```mermaid
flowchart TD
    IRQ(["External interrupt"]) --> INT0{"P1.7 /INT0<br/>low?"}
    INT0 -- "yes" --> DA1["Pulse DLEN2,<br/>read 10 bits of DA1"]
    DA1 -- "all 0" --> T12["External start<br/>(T1, T2, EXT)"]
    DA1 -- "all 1" --> T2["External start<br/>rear BNC (T2, EXT)"]
    DA1 -- "mixed" --> IEC["IEC board event"]
    T12 --> IDLE{"Trigger mode accepts it<br/>and no task pending?"}
    T2 --> IDLE
    IDLE -- "yes" --> REQ["Start request<br/>+ reconfigure"]
    IEC --> TIEC["Request the IEC task<br/>(serial poll answered here)"]
    INT0 -- "no" --> WD{"Status 0x20<br/>bit 5 low?"}
    WD -- "yes" --> REC["Watchdog recovery<br/>restart at 0x0986"]
    WD -- "no" --> KEYS["Scan the keys on N2"]
    KEYS --> APPLY["Change function, range or mode<br/>+ reconfigure"]
```

## Recognising the source
| Source | How the handler recognises it |
| - | - |
| External start (rear BNC), IEC bus or BCD START DVM | P1.7 (**/INT0**) low. It then pulses **DLEN2** and reads 10 bits of **DA1** to find out which: all 0 = start (T1/T2), all 1 = start in T2 only (BNC), mixed = IEC board event |
| Key press | P1.7 high; the keyboard is scanned |
| Watchdog | Status port 0x20 bit 5 low; the firmware restarts the main loop (0x084) |

Every exit pulses **ENI** on P1 to re-arm the interrupt, and restores A and P2 (`irqExit`, 0x0060).

## External start
The trigger mode is `.11.:....` of [Mode](Memory.md#0x21-mode) (0x21). Front panel and IEC bus use the same codes:

| Mode bits 6:5 | Set by | Starts on |
| - | - | - |
| 00 | INT key, IEC `T0` | Nothing: the display task starts the next reading itself |
| 01 | MAN key | Each press of the MAN key |
| 10 | IEC `T1` | A start from the IEC board, or START DVM of the BCD board |
| 11 | EXT key, IEC `T2` | The same, plus the rear BNC |

The **DA1** pattern tells the handler where the start came from. All zeros (`triggerT1T2`) is accepted when bit 6 is set; all ones (`triggerT2Bnc`, the rear BNC) only when both bits are set. A start is only taken when no task is pending (TaskFlags = 0), so a start during a running measurement is ignored. Then `startIfIdle` (0x0072):
- `RequestMeasurement`: sets the start request (Mode bit 7) and requests a reconfigure;
- `SettleCheckForHighOhm`: in Ω2W ranges 5-7, also requests a settle check (see [Measure](Measure.md#settle-check));
- `SetIecBusy`: sets BSY in the IEC status.

## Keys
The keys are a matrix on N2: D201 P4 drives the key columns with a walking 0, P5 returns the rows (see [Ports](Ports.md#n2-d201-keyboard-and-mode-leds)). The handler reads all rows and then checks the keys in a fixed order; the first key found is handled.

### Function keys
The eight standard function keys (V DC, V AC, V DC+AC, Ω2W, Ω4W, A DC, A DC+AC, °C) give function IDs 0-7. The handler stores the ID in FuncRange, then `ClampRangeToFunction` limits the range to what the function allows and switches the relative reference off.

The option keys first check that the card is there:
- **Vhf** (ID 8): reads D1702 P7 bit 3 (K2601 on N26). Without N26 the key is ignored.
- **Vpeak** (IDs 9, 10, 11): reads D1703 P5 bit 3 (**/RESET** of N27). Without N27 the key is ignored. With the card, each press steps 9 → 10 → 11 → 9: Vpeak high, Vpeak low and amplitude.

### Range keys
- **DOWN** and **UP** step the range by one, unless [RangeFlags](Memory.md#0x25-rangeflags) (0x25) bit 6 (lowest range) or bit 7 (highest range) says the end is reached (`UpdateRangeLimitFlags`).
- **AUTO** toggles autoranging (FuncRange bit 3) and switches the relative reference off.

### Mode keys
- **INT**, **MAN**, **EXT** set the trigger mode (table above). INT and MAN also set the start request, so they start a measurement straight away; MAN in Ω2W ranges 5-7 requests a settle check too.
- **HR** toggles high resolution (Mode bit 3).
- **OFFSET** goes to `HandleOffsetKey`: relative reference on or off, or the two-step input offset compensation (see [Compute](Compute.md#zero-trim)).

### After every key
Whatever key was pressed, the handler then:
1. switches High Speed Mode (HSM, Mode bit 2) on for the Vpeak functions and off for all others;
2. updates the two-sample flag (`UpdateTwoSampleFlag`: Mode bit 0 = HR on in V DC, Ω2W, Ω4W or A DC);
3. refreshes the LEDs (`ShowModeIndicators`);
4. requests a reconfigure, so the main loop sets the new signal path.

## IEC board events
When **DA1** shows a mixed pattern, the IEC board has something to report. `HandleIecBoardEvent` (0x0190) reads the board's status into InterfaceStatus (0x3A), updates the talker and listener bits and requests the [IEC task](IEC.md). A serial poll can't wait for the main loop, so the handler answers it straight away: it builds the serial-poll status byte and hands it to the board with the HS handshake (0x0028-0x005e). The byte is described on the [IEC](IEC.md#serial-poll) page.

## Watchdog
When the main loop stops pulsing the watchdog, the interrupt arrives with status port 0x20 bit 5 low. The handler then restarts the firmware at 0x0986, see [Boot](Boot.md#watchdog-restart).

## Interrupts off
The tasks disable the interrupt (`DIS I`) around timing-critical code: the data-hold sample in Reconfigure, the range check in Measure, the display task and the IEC task (which also runs in register bank 1).

---
<!-- menu: made by a script, do not edit -->
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · **Interrupts** · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->
