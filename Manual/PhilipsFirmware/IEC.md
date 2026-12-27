# Firmware · Task: IEC
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [**Philips firmware**](README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · **IEC** · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->

`TaskIec` (0x05c9, TaskFlags bit 0) serves the IEC-bus interface PM9291 ([N32](../Hardware/N32/README.md)). It has the highest priority of the tasks: the main loop runs it before anything else. The task runs with the interrupt off and in register bank 1, like the interrupt handler.

The firmware never sees the bus lines themselves. The HEF4738 on the board does addressing, ATN, the three-wire handshake and device trigger; the CPU exchanges 16-bit serial words with the board through N30 (**DLEN3** to the board, **DLEN2** from the board). The words are described under [Board interface](#board-interface) below.

## Flow
```mermaid
flowchart TD
    EV(["IEC board event<br/>(interrupt)"]) --> FLAG["HandleIecBoardEvent<br/>read status, TaskFlags bit 0"]
    FLAG --> TASK(["IEC task"])
    TASK --> TRG{"Pending start<br/>(E1, GET)?"}
    TRG -- "yes" --> START["Start request<br/>+ reconfigure"]
    TRG -- "no" --> SVC
    START --> SVC{"Listener:<br/>character waiting?"}
    SVC -- "yes" --> PARSE["Read the character,<br/>parse it"]
    PARSE --> EXEC["Command complete:<br/>change settings + reconfigure"]
    SVC -- "no" --> TALK{"Talker and<br/>reading ready?"}
    EXEC --> TALK
    TALK -- "yes" --> SEND["Talk the reading<br/>(12 characters)"]
    TALK -- "no" --> END["REMOTE LED, SRQ"]
    SEND --> END
```

## Detection
Boot asks the board for its status once (`ReadInterfaceStatus`). When it answers with anything other than 0x00 or 0xFF, InterfaceCtrl (0x3B) bit 4 marks the board as present. Without it the IEC code never runs, and the readings go to the BCD output instead. See [Boot](Boot.md#iec-board-detection).

## Events
The board raises the interrupt (**REM_Start** → **/INT0**) when its state changes: a character arrived, the meter was addressed, a device trigger, a serial poll. The interrupt handler reads the board status into InterfaceStatus (0x3A) and requests the IEC task. A serial poll is answered in the handler itself, see [Interrupts](Interrupts.md#iec-board-events).

## Listening
The IEC task reads the character from the board, masks it to 7 bits and passes it to the parser (`IecParseCommand`, 0x0530). Then it completes the acceptor handshake. The commands are short text codes:

| Command | Meaning |
| - | - |
| `F00`-`F11` | Function, in the order of the function IDs |
| `R0`, `R1`-`R8` | Autorange, or a fixed range |
| `S0`, `S1` | High Speed Mode (HSM) off or on: integration time 100 ms or 20 ms |
| `H0`, `H1` | High resolution off or on |
| `O0`, `O1`, `O0O0`, `O1O1` | Relative reference, input offset compensation |
| `T0`, `T1`, `T2` | Internal start, start through the IEC bus, IEC bus or rear BNC |
| `E1`, GET | Start a measurement |
| `D0`, `D1` | Output after each measurement, or service request and output on request |

A command executes on its last digit: `IecDispatch` writes it into FuncRange or Mode, just as a key would, and requests a reconfigure. Characters the parser doesn't know are ignored, so any delimiter works. A digit above the limit sets an error status and raises SRQ.

## Talking
A reading is 12 characters, for example `+12.8346E+0` followed by ETX with EOI. `IecTalkReading` builds it from Result and the snapshot TalkFuncRange (0x3E), and sends it character by character with the HS handshake of the HEF4738. That takes about 40 ms per reading, with the interrupt off and without a timeout.

- **`D0`:** the [display task](Display.md#reading-output-to-the-option-boards) talks the reading straight after each measurement, if the meter is addressed as talker.
- **`D1`:** the display task raises RQS and SRQ; the controller polls and then addresses the meter, and the IEC task talks the reading.
- A talk request during a measurement waits: BSY in the IEC status holds it until the reading is ready.

## Serial poll
When the board reports TACS and SP together, the controller is polling. The interrupt handler answers at once with the status byte, using the talker handshake. The byte is built from IecStatus (0x3D, with RQS, AL, BSY and the error codes, see [Memory](Memory.md#0x3a-0x3d-iec-interface)):
- `1...:....` EX: relative reference on, taken from [Mode](Memory.md#0x21-mode);
- `....:1111` with AL = 0: the function number, as in the `F` command, taken from [FuncRange](Memory.md#0x20-funcrange).

With AL = 1 the byte holds only the error status, so EX and the function aren't reported. After the poll everything except BSY is cleared, and so is the service request. Input offset compensation shows up neither on the front panel nor in this byte.

## Output format
Each reading is 12 characters; the last is ETX (0x03), sent with EOI:

```
 Char     1      2-8            9   10  11   12
         +/-/SP  digits+point   E   +/-  n   ETX + EOI

         +       12.8346        E   +    0   ETX
         SP      128.346        E   +    3   ETX
```

Character 1 is a space for functions without a sign, such as Ω.

## Board interface
### CPU to board (DLEN3)
The CPU sends an 18-bit word to the SAA1060 D3208 (`0x0365`): a leading 0, byte 1 and byte 2 (each LSB first), and a 1 that selects latch A. A last clock with **DLEN3** low loads the word. The chip checks the leading zero and the word length and ignores a word that fails. Its outputs stay static until the next word.

Byte 1 is the data on DIO1-8; its top bit drives DIO8 on the board ([N32](../Hardware/N32/Operation.md#status-and-control-words)). Byte 2 holds the control lines of the HEF4738:

| Mask | Signal | Effect |
| - | - | - |
| `....:...1` | `rsv` | Request service. Blocked in hardware by the rear switch SRQ off (S3201) |
| `....:..1.` | `/nba` | New byte available: low = byte on DIO is valid |
| `....:.1..` | `/rdy` | Ready for data: taken high to accept a byte |
| `....:1...` | `ENDS` | Send EOI with this byte |
| `...1:....` | `clear sense` | Pulse: resets the interrupt latch on the board |
| `..1.:....` | `TE` | Never set by the firmware |
| `.1..:....` | `clear trigger` | Pulse: resets the GET latch |
| `1...:....` | `atn` | Never set by the firmware |

Bits 0-3 are kept in [InterfaceCtrl](Memory.md#0x3a-0x3d-iec-interface) (0x3B), together with bit 4 = board present. Bits 4 and 6 are only pulsed.

### Board to CPU (DLEN2)
A **DLEN2** pulse loads two HEF4021 shift registers; the bits come out on **DA1**, MSB first. 8 bits give the status, 16 bits status and data. The status goes to InterfaceStatus (0x3A); its bits are listed on the [Memory](Memory.md#0x3a-0x3d-iec-interface) page.

TACS without SP means: talker addressed, send a reading. TACS with SP: send the serial-poll byte. The data register's top input is tied to +5 V, which is why the firmware masks a received character to 7 bits.

The rear switches for the address (A5-A1) and talk-only (TON) go to the HEF4738 directly; the firmware can't read them.

## Quirks
Found in the firmware, not tested on an instrument:
- `F08`-`F11` don't check whether N26 or N27 is fitted, unlike the front-panel keys. The function can be selected without the card.
- The digit check tests only bits 5:4, so `p`-`y` count as `0`-`9`: `Rs` acts as `R3`.
- The last command letter isn't cleared after a command runs, so further digits repeat it: `R35` gives R3, then R5.
- A watchdog restart sets the output mode back, so a `D1` setting is probably lost.

## REMOTE and SRQ
At the end of each pass the task updates the REMOTE LED on N2 (meter addressed by the controller) and the service request line (`IecUpdateSrq`). The rear switch SRQ off (S3201) blocks SRQ in hardware.

---
<!-- menu: made by a script, do not edit -->
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · **IEC** · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->
