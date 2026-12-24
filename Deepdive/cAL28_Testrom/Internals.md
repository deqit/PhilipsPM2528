# cAL28 Testrom · Internals
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; cAL28 Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · **Internals**

How the cAL28 Testrom works inside. The source is in the folder `Firmware/cAL28_Testrom` of this repository. How to use the testrom is in the [Manual](Manual.md).

## Program flow
```mermaid
flowchart TD
    RESET(["Reset at 0x000"]) --> PORTS["InitPortP1<br/>P1: SRUP, HSM, watchdog low"]
    PORTS --> REL["InitRelays<br/>VDC, highest range"]
    REL --> IND["InitIndicators<br/>all LEDs off, keyboard columns low"]
    IND --> KEYS["InitKeys<br/>no key down"]
    KEYS --> CLK["ENT0 CLK<br/>2 MHz ADC clock on T0"]
    CLK --> SPL["Splashscreen<br/>cAL28 for 2 s"]
    SPL --> MENU["MenuEnter<br/>card N20"]
    MENU --> LOOP["Main loop, every 10 ms"]
    LOOP --> WD["PulseWatchdog"]
    WD --> KEY["KeyTask<br/>one key event at most"]
    KEY --> TASK["MenuTask<br/>the menu, or one step of the test"]
    TASK --> DLY["Delay10msecs"]
    DLY --> LOOP
```

`MenuTask` has two states:

```mermaid
stateDiagram-v2
    [*] --> MENU: MenuEnter
    MENU --> MENU: UP or DOWN, another card
    MENU --> RUN: AUTO, TestInit
    RUN --> MENU: AUTO held for 1 s, MenuEnter
```

| State | Display | What happens |
| - | - | - |
| `TS_MENU` (0) | `cAL.` and the card | Waits for a key event. `MenuEnter` first puts the ports, the relays and the lamps back in the start state |
| `TS_RUN` (1) | The card number and four digits of the test | Calls `TestStep` on every pass |

The shared routines for the display, the delays and the relays come from the dIAG28 Testrom; they are described on its [Internals](../dIAG28_Testrom/Internals.md) page. They are copies: a change in one testrom doesn't change the other.

## Keys
`KeyScan` reads two columns of the [keyboard](../N2/Operation.md#the-keyboard): P60 (OFFSET, UP, DOWN and AUTO) and P43 (EXT). `KeyTask` turns that into at most one event per pass, in `K_EVENT`:

| Event | When |
| - | - |
| `KEY_OFFSET`, `KEY_UP`, `KEY_DOWN`, `KEY_AUTO`, `KEY_EXT` | The key was just pressed. Two equal scans in a row count, which takes care of the bounce |
| The same with `KEY_LONG` | The key has been down for `KEY_LONG_TICKS` passes (1 s). Once per press |

The press that starts a test can't become a long press: `MenuTask` clears the hold counter. So if you hold AUTO a little too long in the menu, you don't fall back into it.

`KeyDeselect`, the end of every scan, also writes the lamp in the EXT key (D201 P71) from `A_MODE`, so the lamp always shows the real mode.

## Conversions
`Adc.a48` is the basis for all tests that use the ADC.

| Routine | What it does |
| - | - |
| `AdcSelect` | Connects an input of the multiplexer D1101 to the ADC |
| `AdcSrup`, `AdcSaz` | The **SRUP** and **SAZ** pulses, 5 µs as in the original firmware |
| `AdcToggleHsm` | HSM on or off, in `A_MODE` |
| `AdcConvert` | One complete conversion, see below |
| `AdcCounterPair` | Reads two digits of the counter D1806 |

`AdcConvert` starts the conversion, counts the **XC20** pulses on T1 and waits for **AZ**. The wait loop takes exactly 400 cycles per round, 1 ms, so the number of rounds is the duration of the conversion. After 255 ms it gives up. The count is the number of **XC20** pulses × 20.000 plus the counter, as in the [original firmware](../Firmware/Measure.md#convert), but without its correction for HSM.

A conversion takes up to 200 ms, too long to leave the keys alone. So the wait loop also looks at the keyboard rows once per ms, with both columns low. When a key is down, it breaks off the conversion with **SAZ**, and the main loop handles the key. No conversion starts while a key is down.

| Result | Contents |
| - | - |
| `A_FLAGS` | `ADC_STARTED` (**AZ** went low), `ADC_READY` (**AZ** came back), `ADC_POL` (**POL**), `ADC_KEY` (broken off by a key) |
| `A_MS` | The duration in ms |
| `A_READ` | The count, six BCD digits |

## Tests
`TestInit` and `TestStep` in `Tests/TestDispatch.a48` pick the routines of the test by card number (`T_NUMBER`: 20 = N20, 1 = N1). A test shows its four digits with `ShowTest`: 7-segment codes in R4 to R7.

Test N20 (`Tests/Test_N20.a48`) divides a step into phases, one per conversion. `T20Step` waits 20 passes (200 ms of auto-zero), runs one phase and shows the bars. The jump table `T20Table` picks the phase:

| Step | Phase | Routine | Checks |
| - | - | - | - |
| 1 | 0 | `T20Break` | Starts a conversion and breaks it off after 6.6 ms: **SRUP** and **SAZ** |
| 1 | 1 | `T20AfterBreak` | A conversion with the counter above 10.000: does it end, and is the time right |
| 1 | 2 | `T20Normal` | A conversion with the counter near 0: the time, and no **XC20** during ramp-up |
| 2 | 0 | `T20Count` | A conversion of the reference: count, time and polarity. `WriteSign` sets the sign lamp |
| 2 | 1 | `T20Still` | 200 ms later: does the counter still have the same value |

After a key press the step always goes on at phase 0, because phase 1 needs the counter as phase 0 left it.

## Memory
### Internal RAM
| Address | Name | Contents |
| - | - | - |
| 0x20 | `T_NUMBER` | Card in the menu, or of the running test |
| 0x21 | `T_STATE` | State of `MenuTask` |
| 0x22-0x25 | `K_RAW`, `K_DOWN`, `K_HOLD`, `K_EVENT` | Keys: last scan, debounced, passes until the long press, event |
| 0x26-0x2A | `A_FLAGS`, `A_MS`, `A_READ` | Result of the last conversion |
| 0x2B-0x2F | `S_STEP`, `S_PHASE`, `S_WAIT`, `S_DIGITB`, `S_DIGITC` | Data of the running test |
| 0x30 | `A_MODE` | HSM on or off |

All addresses are defined in `Constants.a48`; 0x31-0x3F is free.

### Program memory
| Address | Contents |
| - | - |
| 0x000 | Reset, boot, main loop, splash screen, initialisation, delays |
| 0x100 | Keys |
| 0x200 | 7-segment table, display, menu, choice of the test |
| 0x300 | Conversions |
| 0x400-0x5FF | Test N20 |
| 0x600-0x7FF | Free |
| 0x800-0xFFF | Free (bank 1, `cal28_hi.bin`) |

Each block starts on a new page of 256 bytes, because the conditional jumps of the 8048 can't leave their page. The second EPROM is still empty, but its image exists and must be in place in the One ROM set. How calls between the two banks work is described for [dIAG28](../dIAG28_Testrom/Internals.md#two-rom-banks).

## Building
The code is written for sbasm 3 (`.cr 8048`). In VS Code the default build task ("Assemble 8035 code") runs `sbasm.py` on the open file; assemble `Main.a48`. One run gives two files of exactly 2 KB in the folder `bin`:

| File | Socket |
| - | - |
| `cal28_lo.bin` | D1810 |
| `cal28_hi.bin` | D1813 |

---
cAL28 Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · **Internals**
