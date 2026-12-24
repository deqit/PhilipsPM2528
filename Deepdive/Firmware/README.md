# Firmware
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; Firmware › **Overview** · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)

These pages describe the firmware of the PM2528: the overall program flow on this page, one page per task, and how the firmware sees the hardware (addresses, port bits and internal memory). The information comes from the disassembled firmware (Ghidra project in `Firmware/Philips/Ghidra`), checked against the schematics and a few logic-analyser captures.

The hardware itself is described on the [Motherboard (N1)](../N1/README.md) and [Display Unit (N2)](../N2/README.md) pages.

For testing the hardware there's also separate test firmware, the [dIAG28 Testrom](../dIAG28_Testrom/README.md): it replaces the two Philips EPROMs and offers a display test and signature-analysis tests, chosen with a menu. Its companion, the [cAL28 Testrom](../cAL28_Testrom/README.md), is for checking and adjusting the analog cards.

## The CPU
| Item | Value |
| - | - |
| CPU | Intel P8035 (MCS-48, an 8048 without on-chip ROM) |
| Clock | 6 MHz crystal, 2.5 µs per instruction cycle |
| Program memory | 4 KB in two 2716 EPROMs |
| RAM | 64 bytes internal (0x00-0x3F), no external RAM |
| External memory (`MOVX`) | I/O devices only, see [I/O addresses](Memory.md#io-addresses-movx) |
| I/O expanders | 3 × 8243 on the motherboard, 2 × 8243 on the display unit |
| Interrupt | External interrupt only; the timer interrupt is not used |
| Options | The IEC bus interface is detected at start-up. N26 (Vhf) and N27 (Vpeak) are checked when their key is pressed; without the card the key is ignored. The BCD output (N34) isn't detected: it gets the reading whenever no IEC board was found |

## Program memory
| Address | EPROM | Part | Ghidra name |
| - | - | - | - |
| 0x000-0x7FF | D1810 | 2514.5 | CodeLo (bank MB0) |
| 0x800-0xFFF | D1813 | 2515.6 | CodeHi (bank MB1) |

P23 acts as address line A11 and selects the EPROM. The EPROMs of the reference unit are the final .5/.6 release.

Some fixed addresses:

| Address | What |
| - | - |
| 0x000 | Reset: jumps to the boot code |
| 0x003 | External interrupt: keys, IEC bus, external start (BNC or BCD START DVM) and watchdog |
| 0x084 | Watchdog recovery: the interrupt handler rewrites its own return address and restarts the main loop at 0x0986 |
| 0x729 | Function-code table for the BCD output (N34), 12 bytes |

## Program flow
After reset the firmware sets its defaults and then runs a main loop that acts as a small scheduler. Each task sets the flag of the next task and returns to the main loop, which always runs the lowest flagged task (see [TaskFlags](Memory.md#0x23-taskflags-and-0x24-measurementsequencer)). A measurement is always started through Reconfigure: a start request (a key, an IEC command, an external start or the end of the previous reading) asks for a reconfigure, and Reconfigure starts the measurement once the relays are set.

```mermaid
flowchart TD
    RESET(["Reset (0x000)"]) --> DEF["Set defaults<br/>VDC, autorange, internal trigger"]
    DEF --> DET["Detect IEC board<br/>(0x0986)"]
    DET --> TEST{"S1801B<br/>TEST ADC?"}
    TEST -- "yes" --> TLOOP["ADC test loop<br/>measure and show, forever"]
    TEST -- "no" --> RECONF
    subgraph LOOP["Main loop: runs the lowest flagged task"]
        RECONF["Reconfigure<br/>signal path and relays"]
        MEAS["Measure<br/>settle, mains sync, convert, range check"]
        COMP["Compute<br/>zero, offset, Pt100, peak hold"]
        DISP["Display<br/>show the reading, send it to N31 / N34 / IEC"]
        IEC["IEC bus task"]
    end
    RECONF -- "start request" --> MEAS
    MEAS -- "out of range: next range" --> RECONF
    MEAS --> COMP --> DISP
    DISP -- "internal trigger: next reading" --> RECONF
    IRQ(["External interrupt"]) -. "key, external start" .-> RECONF
    IRQ -. "IEC bus event" .-> IEC
    IEC -. "IEC command" .-> RECONF
    IRQ -. "watchdog" .-> DET
```

| Task | TaskFlags bit | Page |
| - | - | - |
| Start-up | – | [Boot](Boot.md): defaults, IEC board detection, ADC test loop, watchdog restart |
| External interrupt | – | [Interrupts](Interrupts.md): keys, external start, IEC events, watchdog |
| IEC bus | 0 | [IEC](IEC.md): commands, talking the reading, service request |
| Reconfigure | 1 | [Reconfigure](Reconfigure.md): signal path, relays, data hold, Vpeak trigger, start of a measurement |
| Measure | 2 | [Measure](Measure.md): the measurement sequencer, autorange, settle check |
| Compute | 3 | [Compute](Compute.md): zero trim, relative reference, Pt100, Vpeak peak hold |
| Display | 4 | [Display](Display.md): digits, overload, CFI, output to the option boards |

> [!NOTE]
> With an external or manual trigger, the display task doesn't request a new reading: the loop idles until a start arrives through the interrupt (rear BNC, IEC bus, BCD START DVM or the MAN key). The watchdog restart re-enters Boot at 0x0986, after the defaults, so the selected function and range are kept.

## Main loop
`MainLoop` (0x09d9) is the scheduler. It has no work of its own; each pass it:
1. selects register bank 0 and enables the external interrupt;
2. keeps the 2 MHz ADC clock running on T0 (`ENT0 CLK`);
3. pulses the watchdog (P1.5);
4. reads TaskFlags (0x23) and jumps to the task of the lowest set bit, 0 to 4. With no bit set it simply starts the next pass.

```mermaid
flowchart TD
    ML(["MainLoop (0x09d9)"]) --> HK["Register bank 0, interrupt on,<br/>ADC clock on, pulse watchdog"]
    HK --> B0{"Bit 0?"}
    B0 -- "yes" --> IEC["IEC"]
    B0 -- "no" --> B1{"Bit 1?"}
    B1 -- "yes" --> RECONF["Reconfigure"]
    B1 -- "no" --> B2{"Bit 2?"}
    B2 -- "yes" --> MEAS["Measure (one step)"]
    B2 -- "no" --> B3{"Bit 3?"}
    B3 -- "yes" --> COMP["Compute"]
    B3 -- "no" --> B4{"Bit 4?"}
    B4 -- "yes" --> DISP["Display"]
    B4 -- "no" --> ML
    IEC & RECONF & MEAS & COMP & DISP -. "JMP MainLoop" .-> ML
```

A task doesn't return with `RET`: it does its work, sets the flag of the next task, clears its own and jumps back to `MainLoop`. The measurement is cut into short steps (a 10 ms tick of a wait, one conversion), so the loop comes round often enough to pulse the watchdog and to react to the interrupt in between.

The fixed order is also the priority:
- **IEC first:** a character from the bus is handled before the measurement goes on.
- **Reconfigure before Measure:** a key press or IEC command during a measurement sets bit 1, so Reconfigure runs at the next pass. It clears bits 0-4, which abandons the running measurement, sets the new signal path and starts a fresh one.

Bit 7 of TaskFlags isn't a task: it is the settle-check flag, read by [Measure](Measure.md#settle-check).

## Pages
- [Boot](Boot.md): start-up, the ADC test loop and the watchdog restart
- [Interrupts](Interrupts.md): the external interrupt and its sources
- [Main loop](#main-loop): the scheduler on this page
- [Reconfigure](Reconfigure.md), [Measure](Measure.md), [Compute](Compute.md), [Display](Display.md) and [IEC](IEC.md): the tasks of the main loop
- [Memory](Memory.md): internal RAM and the I/O addresses
- [Ports](Ports.md): CPU ports and expander ports

## Bugs and quirks
The whole ROM was traced from reset, the interrupt vector and the watchdog restart: 3918 bytes are reached, 158 are data tables and 20 are dead code (duplicate jumps and leftovers of patches). Nothing has been tested on an instrument, unless noted.

### Likely bug: Vpeak amplitude leaves D1703 selected
All full deselects of the expanders use `ANL P2,#0x0F`, except the one at 0x0dce: `ANL P2,#0xF0`, a swapped nibble. The EPROM read confirms the byte, so it's in the shipped firmware. It is on the Vpeak amplitude path, so it runs on every reading in that function, and D1703 stays selected until the next conversion ends (about 200 ms of settling plus the conversion).

When a key or IEC command arrives in that window, Reconfigure selects D1701 with `ORL P2`, which then still lands on D1703. D1701 isn't written: N23, K1605-K1610, K1307, K1301-K1306 and K2201/K2202 keep their old state until the next relay update, and D1703 gets D1701's data. A switch to Ω could read overload, VDC on a fixed range could read wrong; autoranging clears it at the next range step. The IEC task has the same issue at 0x05f1: the REMOTE LED write goes to K1403-K1406 instead of N2. It needs N27 fitted to show.

### Other bugs
| Where | What | Effect |
| - | - | - |
| IEC `F08`-`F11` | No check for N26/N27, unlike the front panel | The function can be selected without the card |
| TaskFlags writes (0x07e8, 0x09fc, 0x0a89, 0x0d21, 0x0eaf) | Read-modify-write with the interrupt on, while the handler also writes TaskFlags | A key or IEC request can be lost; the window is a few µs |
| Settle check (0x0d2b) | Accepts only a new value 0 to 3 above the old one, and subtracts BCD as binary | A falling reading never counts as stable; no retry limit. MAN/EXT in AC and Ω2W ranges 5-7 |
| IEC parser (0x0549) | The digit check tests only bits 5:4 | `p`-`y` count as `0`-`9` |
| IEC parser (0x0559) | The command letter isn't cleared after it runs | `R35` gives R3, then R5 |
| Watchdog restart (0x098b) | Resets the output mode | IEC `D1` is probably lost |
| BuildSignalPath (0x0b8f) | VDC uses ADC input NORM and in fast mode FAST; ADC does it the other way round | To be measured |

### Checked and fine
- **Stack:** the worst case uses all 8 levels (three in the main code, one for the interrupt, four in the key handler). It doesn't overflow, but there's no margin.
- **Jump tables:** every index stays in range.
- **No hidden features:** no text, credits or hidden key combinations. The only hidden mode is the [TEST ADC loop](Boot.md#adc-test-loop). There is no ROM checksum or self-test.

## More details
The plate comments in the Ghidra project (`Firmware/Philips/Ghidra`) describe every memory location and port bit, in bitwise notation.

---
Firmware › **Overview** · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · [Compute](Compute.md) · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
