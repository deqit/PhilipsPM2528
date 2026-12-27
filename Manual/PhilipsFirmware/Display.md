# Firmware · Task: Display
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [**Philips firmware**](README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · **Display** · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->

`TaskDisplay` (0x0f71, TaskFlags bit 4) shows the reading on N2 and sends it to the option boards. It ends in `FinishReadingOutput` (0x0735), which also decides whether the next measurement starts by itself. The task runs with the interrupt off.

## Flow
```mermaid
flowchart TD
    START(["Display"]) --> SNAP["Snapshot FuncRange and Mode<br/>for this reading"]
    SNAP --> REF["OFFSET off: keep a copy<br/>as relative reference"]
    REF --> DIG["Digits on N2<br/>blanking, overload, CFI"]
    DIG --> DP["Decimal point and sign"]
    DP --> OPT{"IEC board<br/>fitted?"}
    OPT -- "yes" --> IEC["IEC: talk the reading<br/>or raise SRQ"]
    OPT -- "no" --> BCD["BCD output N34<br/>(DLEN2, DLEN3)"]
    IEC --> AN["Analog output N31<br/>(DLEN1)"]
    BCD --> AN
    AN --> TRIG{"Internal<br/>trigger?"}
    TRIG -- "yes" --> NEXT(["Start request + Reconfigure"])
    TRIG -- "no" --> IDLE(["Idle until the next start"])
```

## Snapshot
The settings can change while the reading is on its way: a key press or an IEC command changes FuncRange and Mode at once. So the task first copies them into 0x2E and 0x2F, and into TalkFuncRange (0x3E) for the IEC talker, and uses only these copies for this reading. See [Memory](Memory.md#0x2e-0x2f-during-the-display-task).

## Relative reference
As long as OFFSET is off (Mode bit 4 = 0), the task copies every reading into 0x29-0x2B. Pressing OFFSET (or IEC `O1`) freezes that copy, and from then on [Compute](Compute.md#relative-reference) subtracts it.

## Digits
- **AC functions** can't be negative: a negative reading, a little noise around zero, is shown as 0.
- **Resolution:** the ADC always delivers six digits. V DC, Ω2W, Ω4W, A DC and A DC+AC show 5½ digits with HR and blank the last digit without HR. The other functions, and Ω2W ranges 6 and 7, show one digit less: one blank digit with HR, two without.
- **Overload** (F0 from [Measure](Measure.md#range-check)): the display shows `0L` and the IEC status gets the overload code.
- **CFI:** in the AC functions a crest-factor overload (F1, the **/CFI** latch D1801) lights a mark on digit 0.

Then `FinishReadingOutput` sets the decimal point, unit and sign through D202 (`ShowDecimalPointAndSign`, from the snapshot in 0x2E). With OFFSET on, every function shows a sign.

## Reading output to the option boards
After each reading, the display task sends Result to the outguard option boards through N30:

| Option | Select | What is sent |
| - | - | - |
| Analog output N31 | **DLEN1** | 0x37, 0x36, 0x35, LSB first (24 bits); blank digits cleared to 0 |
| BCD output N34 (only without an IEC board) | **DLEN2** | One SAA1060 word: 0x37, 0x36 (digits D0-D3) |
|  | **DLEN3** | One SAA1060 word: D4, D5 bits 0-1, overload, polarity, function code (table at 0x0729) and range code (9 - range); blank digits stay 1111 |
| IEC interface N32 (when fitted) | **DLEN2**/**DLEN3** | The reading as text, over the IEC bus handshake |

The codes are described on the [N34 Operation page](../Hardware/N34/Operation.md#the-codes), the analog output on the [N31 Operation page](../Hardware/N31/Operation.md).

With an IEC board, the reading goes out right away in mode `D0` when the meter is addressed as talker (`IecTalkReading`, 12 characters). In mode `D1` the task raises a service request instead, and the reading goes out when the controller asks for it. See [IEC](IEC.md#talking).

The analog output gets the reading in every case, with or without an IEC board. Without the card nobody listens, and the **DLEN1** pulse does nothing.

## Next measurement
At the end `FinishReadingOutput` clears the start request and TaskFlags bit 4. Then:
- **Internal trigger:** it sets the start request (Mode bit 7) and requests a reconfigure, so the next measurement follows straight away.
- **MAN or EXT:** nothing is requested; the instrument waits for the next start (see [Interrupts](Interrupts.md#external-start)).
- **Vpeak high or low with MAN or EXT,** while the peak detector is still armed (RangeFlags bit 0): it requests a reconfigure without a start request, so the peak hold goes on (see [Reconfigure](Reconfigure.md#vpeak-with-man-or-ext)).

---
<!-- menu: made by a script, do not edit -->
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · **Display** · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->
