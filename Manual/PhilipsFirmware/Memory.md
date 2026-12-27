# Firmware · Memory
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [**Philips firmware**](README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · **Memory** · [Ports](Ports.md)
<!-- /menu -->

## Internal memory (RAM)
The 8035 has 64 bytes. The firmware uses both register banks: the interrupt handler (and the IEC task) switch to bank 1.

| Address | Name | Contents |
| - | - | - |
| 0x00-0x07 | Bank 0, R0-R7 | Working registers of the main program |
| 0x08-0x17 | Stack | 8 levels of return address + PSW |
| 0x18-0x1F | Bank 1, R0-R7 | Working registers of the interrupt handler |
| 0x20 | FuncRange | Function, autorange flag and range (see below) |
| 0x21 | Mode | Trigger mode, OFFSET, HR, High Speed Mode (HSM), start request |
| 0x22 | SettleDelay10ms | Settling time before a conversion, in steps of 10 ms |
| 0x23 | TaskFlags | Which tasks the main loop still has to run |
| 0x24 | MeasurementSequencer | Step of the current measurement |
| 0x25 | RangeFlags | Range limits, mains-sync phase, Vpeak wait |
| 0x26 | IrqSaveA | Interrupt handler: saved A |
| 0x27 | IrqSaveP2 | Interrupt handler: saved P2 |
| 0x28 | ZeroTrim | Input offset compensation (OFFSET, IEC `O1O1`) |
| 0x29 | OffsetRef | Relative reference (OFFSET, IEC `O1`) |
| 0x2C | ReadingSign | Sign of the last conversion |
| 0x2D-0x2F | Reading | The last conversion, BCD. During the display task 0x2E/0x2F hold a snapshot of FuncRange and Mode (see below) |
| 0x30 | AccSign | Work register for calculations: sign |
| 0x31-0x33 | Acc | Work register for calculations, BCD |
| 0x34 | ResultSign | Sign of the displayed result |
| 0x35-0x37 | Result | The displayed result, BCD (`0x37` = D1 D0, `0x36` = D3 D2, `0x35` = D5 D4). Also sent to the option boards N31 and N34 |
| 0x38 | IecParseState | IEC command parser state |
| 0x39 | TalkIndex | IEC talker: position in the output string |
| 0x3A | InterfaceStatus | Status of the IEC board |
| 0x3B | InterfaceCtrl | Control bits for the IEC board |
| 0x3C | InterfaceFlags | IEC flags, local/remote |
| 0x3D | IecStatus | Serial-poll status byte |
| 0x3E | TalkFuncRange | IEC talker: function and range of the reading being sent |

### 0x20 FuncRange
| Mask | Meaning |
| - | - |
| `1111:....` | Function ID (the same numbers as IEC command F00-F11): |
| `0000:....` | &emsp;V DC |
| `0001:....` | &emsp;V AC |
| `0010:....` | &emsp;V DC+AC |
| `0011:....` | &emsp;Ω 2-wire |
| `0100:....` | &emsp;Ω 4-wire |
| `0101:....` | &emsp;A DC |
| `0110:....` | &emsp;A DC+AC |
| `0111:....` | &emsp;°C |
| `1000:....` | &emsp;Vhf |
| `1001:....` | &emsp;Vpeak high |
| `1010:....` | &emsp;Vpeak low |
| `1011:....` | &emsp;Vpeak amplitude |
| `....:1...` | Autoranging |
| `....:.111` | Range r0-r7 |

Example: `0000:1011` = V DC, autoranging, range 3. At power-on Boot writes `0000:1101`: V DC, autoranging, range 5.

### 0x21 Mode
| Mask | Meaning |
| - | - |
| `1...:....` | Start a measurement (trigger pending) |
| `.11.:....` | Trigger: |
| `.00.:....` | &emsp;INT |
| `.01.:....` | &emsp;MAN |
| `.10.:....` | &emsp;EXT (IEC `T1`: a start from the IEC board, or START DVM of the BCD board) |
| `.11.:....` | &emsp;EXT (EXT key, IEC `T2`: IEC bus or rear BNC) |
| `...1:....` | Relative reference (OFFSET) |
| `....:1...` | HR (high resolution) |
| `....:.1..` | HSM: 20 ms ramp-up instead of 100 ms |
| `....:...1` | Two-sample flag, set with HR in V DC, Ω and A DC |

At power-on Boot writes `1000:0000`: start a measurement, internal trigger, no OFFSET, HR or HSM.

### 0x23 TaskFlags and 0x24 MeasurementSequencer
The main loop is a simple scheduler. Each bit of TaskFlags is a task; the lowest set bit of 0-4 runs first.

| Mask | Meaning |
| - | - |
| `1...:....` | Settle check: after an autorange step, HSM conversions run until two readings agree; with the internal trigger there is only one |
| `...1:....` | Run the display task |
| `....:1...` | Run the compute task |
| `....:.1..` | Run the measure task |
| `....:..1.` | Run the reconfigure task (set relays after a key press or command) |
| `....:...1` | Run the IEC task |

At power-on Boot writes `0000:0010`: reconfigure first.

The measurement itself steps through MeasurementSequencer, one bit set at a time:

| Mask | Step |
| - | - |
| `..1.:....` | Evaluate, then compute |
| `...1:....` | Range check |
| `....:1...` | Convert |
| `....:.1..` | Mains sync |
| `....:..1.` | Settle |
| `....:...1` | Init |

### 0x25 RangeFlags
| Mask | Meaning |
| - | - |
| `1...:....` | At the highest range of the function: blocks UP |
| `.1..:....` | At the lowest range of the function: blocks DOWN |
| `...1:....` | Meaning unknown; cleared when the function changes |
| `....:1...` | Input offset compensation: first `O1` of `O1O1` (or OFFSET press) seen |
| `....:.1..` | Mains-sync phase for the next conversion: 0 = D7, 1 = D6; toggles after every sync |
| `....:..1.` | Wait the settling time (0x22) before the next conversion (to be checked) |
| `....:...1` | Vpeak high/low waits for a trigger in MAN/EXT (see [Reconfigure](Reconfigure.md#vpeak-with-man-or-ext)) |

Boot clears it.

### 0x2E-0x2F during the display task
By the time the display task runs (0x0f71), the conversion result has moved to Result (0x35-0x37), so the display task reuses two Reading bytes for a snapshot of the settings that belong to this reading:

| Address | Mask | Contents | Used for |
| - | - | - | - |
| 0x2E | `1111:....` | Function ID (as in FuncRange) | Decimal point and sign on the display, function code of the BCD output (N34) |
|  | `....:0...` | Autoranging, always cleared here | |
|  | `....:.111` | Range r0-r7 | Range code of the BCD output (9 - range) |
| 0x2F | `...1:....` | Relative reference (OFFSET); the only bit read from this copy of Mode | With a relative reading every function shows a sign, also on the BCD output |

The same code also writes TalkFuncRange (0x3E) for the IEC talker.

### 0x3A-0x3D IEC interface
These four bytes are only used with the IEC board N32; see the [IEC](IEC.md) page.

**0x3A InterfaceStatus**: the board status, read via **DLEN2**.

| Mask | Meaning |
| - | - |
| `1...:....` | HS: byte taken from the board |
| `.1..:....` | ENDR: EOI received (not used) |
| `..1.:....` | TACS: talker active |
| `...1:....` | SP: serial poll active |
| `....:1...` | ATNR: ATN received (not used) |
| `....:.1..` | LOC: 1 = local, 0 = remote |
| `....:..1.` | TRG: GET received (latched) |
| `....:...1` | dvd: received byte waiting |

**0x3B InterfaceCtrl**: the low nibble goes to the board (byte 2 of the **DLEN3** word).

| Mask | Meaning |
| - | - |
| `1...:....` | IEC event for the IEC task: GET or local/remote change |
| `..1.:....` | Received byte to handle |
| `...1:....` | IEC board fitted. Boot writes `0001:0010` with a board, `0000:0000` without |
| `....:1...` | ENDS: send the next byte with EOI |
| `....:.1..` | /rdy: ready for data (listener handshake) |
| `....:..1.` | /nba: new byte available (talker handshake) |
| `....:...1` | rsv: request service |

**0x3C InterfaceFlags**

| Mask | Meaning |
| - | - |
| `1...:....` | Output mode: 0 = `D0` automatic output, 1 = `D1` SRQ at the end of a measurement |
| `..1.:....` | SRQ request at the end of a measurement (`D1`) |
| `...1:....` | GET received: the IEC task starts a measurement |
| `....:1...` | Received byte waiting |
| `....:.1..` | Talker addressed: send a reading (to be checked) |
| `....:...1` | 1 = local, 0 = remote (0 lights the REMOTE LED) |

Boot writes `0000:0001`, also after a watchdog restart.

**0x3D IecStatus**: the serial-poll status byte.

| Mask | Meaning |
| - | - |
| `.1..:....` | RQS: request service |
| `..1.:....` | AL: the low nibble holds an error code |
| `...1:....` | BSY: measurement busy |
| `....:1111` | Error code when AL = 1: |
| `....:0001` | &emsp;Overload |
| `....:0010` | &emsp;Crest factor exceeded |
| `....:0011` | &emsp;Overload and crest factor exceeded |
| `....:0100` | &emsp;Illegal digit |

After a serial poll only BSY is kept. Bit 7 of the byte sent (EX, relative reference) comes from Mode, not from this byte.

### Reading output to the option boards
What the display task sends to N31, N34 and the IEC board is described on the [Display](Display.md#reading-output-to-the-option-boards) page.

## I/O addresses (MOVX)
There's no external RAM; the external memory space only holds I/O devices. The decoding is partial, so the map repeats every 0x40.

| Address | Read | Write |
| - | - | - |
| 0x00-0x04 | ADC counter D1806, digits 1-5 (D0-D3; digit 5 only 2 bits) | - |
| 0x08 | N30 serial port (see below) | N30 serial port (see below) |
| 0x10 | - | N30 device select (see below) |
| 0x20 | Status port D1814 (see below) | - |

**0x00-0x04 ADC counter.** Only `....:1111` is a counter digit: the firmware masks the reads, because D4-D7 aren't driven by the counter.

**0x08 N30 serial port.** Every access, read or write, also makes a clock pulse on the option bus.

| Mask | Read | Write |
| - | - | - |
| `1...:....` | **DA1**: serial data in (IEC board status, or the START DVM latch of the BCD board) | **DA0**: serial data out |
| `.1..:....` | Option strap: 0 forces HSM | - |

**0x10 N30 device select** (write only):

| Mask | Meaning |
| - | - |
| `11..:....` | Device select (D7 → A0, D6 → A1): |
| `00..:....` | &emsp;**DLEN1**: analog output N31 |
| `01..:....` | &emsp;**DLEN3**: IEC board N32 from the CPU; BCD board N34 high digits and codes |
| `10..:....` | &emsp;**DLEN2**: IEC board N32 to the CPU; BCD board N34 low digits |
| `11..:....` | &emsp;None |

**0x20 status port D1814** (read only):

| Mask | Meaning |
| - | - |
| `11..:....` | Mains-sync phases |
| `..1.:....` | Watchdog: 0 = fired |
| `...1:....` | S1801B TEST ADC: 0 = test loop |

### Address decoding
Each device looks at only a few address lines; A6 and A7 aren't used at all. **IORD** is the I/O read strobe: **/RD** low and **/DH_SAMPLE** high (D1815D, D1808A).

| Device | Selected by |
| - | - |
| D1806 output enable | **IORD**, any address |
| D1806 digit select | A0, A1, A2 (A2 = 1 always selects digit 5) |
| D1814 status port | **IORD** and A5 |
| N30 read, plus **CLOCK** | **IORD** and A3 |
| N30 0x08 write, plus **CLOCK** | **/WR** and A3 |
| N30 0x10 write | WR and A4 |

So:
- the map repeats every 0x40;
- 0x08-0x0F all reach the N30 serial port, and 0x05-0x07 read the same as 0x04;
- a write to 0x18 would hit both N30 registers, and a read of 0x28 would make D1814 and N30 both drive D6 and D7. The firmware does neither;
- writes to 0x00-0x07 and 0x20 do nothing.

### Bus sharing
| Data lines | Driven during a read by |
| - | - |
| D0-D3 | D1806, on every read |
| D4-D5 | D1814 when A5 = 1, otherwise nothing |
| D6-D7 | D1814 when A5 = 1, N30 when A3 = 1, otherwise only the pull-ups R1817/R1818 |

A read at 0x08 or 0x20 therefore also has counter digit 1 on D0-D3. The firmware only tests the upper bits there, so this is harmless.

### ROM overlay
With **/DH_SAMPLE** (D1702 P70) low, a `MOVX` read goes to the program ROM instead of the I/O devices, one 256-byte page at a time (page from P2.0-P2.3). The Philips name CHSUM suggests a ROM checksum, but the firmware never uses it: it drives the line low only for the data-hold sample in [Reconfigure](Reconfigure.md#data-hold), with the interrupt off and no `MOVX` in that window. There is no checksum routine. Writes aren't affected.

---
<!-- menu: made by a script, do not edit -->
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · **Memory** · [Ports](Ports.md)
<!-- /menu -->
