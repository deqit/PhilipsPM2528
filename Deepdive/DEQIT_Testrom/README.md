# DEQIT Testrom
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; DEQIT Testrom › **Overview** · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)

The DEQIT Testrom is our own test firmware for the PM2528 CPU, in the folder `Firmware/DEQITTestrom` of this repository. It replaces the original EPROMs with one 2716 in the D1810 socket and is used to test the hardware: the display and indicators, the relays, and a signature-analysis (SA) test of every expander output. It builds on what we learned from the original firmware (see [Firmware](../Firmware/README.md)), but it is a new program, not a modified copy.

> [!WARNING]
> Work in progress. This firmware is a thought process under development: nothing on these pages has been tested on the instrument yet. Code, tables and signatures may still change.

## Functions
- Bringing the instrument into a safe, known state: all relays as for VDC on the highest range, all indicators off
- A splash screen, then a test chosen by number; an actuator (to be built) selects the next test
- The tests, each on its own page:

| Test | Page | What it checks | Philips |
| - | - | - | - |
| 1 | [Test 1](Test01.md) | Every lamp, digit and decimal point on N2, one at a time (visual) | Test 1 |
| 2 | [Test 2](Test02.md) | The outputs of the N2 expanders D201 and D202, by signature analysis | Test 2 |
| 4 | [Test 4](Test04.md) | The motherboard expanders D1701-D1703 and their relays, by signature analysis | Test 4 |
| 99 | [Test 99](Test99.md) | The digits: all six count down 9 … 0 (visual) | – |

How signature analysis works in this firmware, and how to set up the analyser, is on the [Signature analysis](SignatureAnalysis.md) page.

## Program flow
```mermaid
flowchart TD
    RESET(["Reset at 0x000"]) --> PORTS["InitPorts<br/>P1: SRUP, HSM, watchdog low"]
    PORTS --> REL["InitRelays<br/>VDC, highest range"]
    REL --> IND["InitIndicators<br/>all LEDs off, keyboard columns low"]
    IND --> SPL["Splashscreen<br/>-tESt- for 1.5 s"]
    SPL --> SEL["R7 = first test, 99<br/>TestStart: IsTestnumberValid, TestEnterInit"]
    SEL --> LOOP["Main loop, every 10 ms"]
    LOOP --> WD["PulseWatchdog"]
    WD --> TASK["TestTask<br/>test number or one step of the test"]
    TASK --> DLY["Delay10msecs"]
    DLY --> LOOP
```

`TestTask` is a state machine:

```mermaid
stateDiagram-v2
    [*] --> INIT: TestStart
    INIT --> ANNOUNCE: Init of the test, once
    ANNOUNCE --> RUN: 5 s
    ANNOUNCE --> INIT: actuator, next test
    RUN --> INIT: actuator, next test
```

| State | Display | What happens |
| - | - | - |
| `T_TestState_INIT` (0) | Unchanged | Entered through `TestEnterInit`: relays and indicators back to the init state (every test starts from the same state), the announcement prepared. `TestStateInit` calls the test's Init (through `TestInit`), one pass, then `T_TestState_ANNOUNCE` |
| `T_TestState_ANNOUNCE` (1) | `t` and the test number, left-aligned: `t 4` (blank tens), `t99` | The test's Step runs on every pass, and calls `TestAnnounce` first: that shows the number at the first call and answers C = 1 (do nothing else) for 5 s, then switches to `T_TestState_RUN` |
| `T_TestState_RUN` (2) | The test's own | The test's Step; `TestAnnounce` answers C = 0 at once |

In `T_TestState_ANNOUNCE` and `T_TestState_RUN` the actuator selects the next test (1 → 2 → 4 → 99 → 1) and enters `T_TestState_INIT` again (`TestSelectNext`), which restarts the 5 s.

The test announces itself: the helpers only call into a test through Init and Step, and the test calls the helper `TestAnnounce` with its own number. So a test decides what it shows and when.

Tests 2 and 4 don't touch the digits, so `t 2` / `t 4` stays on the display while they run. The actuator isn't built yet: `TestNextPressed` always answers "not pressed" (planned: pulses on **XC20**, counted on T1, as Philips). Before the state machine starts, Boot calls `Splashscreen` (`Splashscreen.a48`): it shows `-tESt-` for 1.5 s, pulsing the watchdog. It's not a test and not a state.

> [!NOTE]
> `MOV R7,#99` in Boot selects the first test: 99 = display test (the default), 1 = visual display test, 2 and 4 = signature analysis. An unknown number runs test 99.

## Tests as tasks
Every test is a task of the main loop. It has two entry points:

- **Init** sets the test's state: step 0, the first step at once.
- **Step** is called on every pass of the main loop. It asks `TestDue` whether its next step is due, does at most one step and returns. It starts with `MOV A,#<number>` / `CALL TestAnnounce` / `JC .exit`.

So the main loop keeps control: it pulses the watchdog on every pass, and `TestTask` checks the actuator before each step. The test state lives in internal RAM, so a test keeps no registers between calls:

| Address | Name | Contents |
| - | - | - |
| 0x20 | `T_NUMBER` | Current test number |
| 0x21 | `T_STEP` | Step of the test (SA: 0-15; test 99: the next digit) |
| 0x22 | `T_TICKS` | Main-loop passes until the next step; reloaded by each step |
| 0x23 | `T_DATA` | SA: offset of the test header in the SA data page |
| 0x24 | `T_STATE` | State of `TestTask`: 0 = init, 1 = announce, 2 = run |
| 0x25 | `T_ANN_TICKS` | `TestAnnounce`: passes left in this second; 0 = number not shown yet |
| 0x26 | `T_ANN_SECS` | `TestAnnounce`: seconds left |

Each test page describes its Init and Step.

`TestInit` and `TestStep` in `Tests/TestHelpers.a48` pick the routines by test number. A new test also goes into `IsTestnumberValid` and `TestNextNumber`.

## Files
| File | Contents |
| - | - |
| `Main.a48` | Vectors, Boot, main loop; includes the other files |
| `Splashscreen.a48` | `Splashscreen`: "-tESt-" for 1.5 s after reset |
| `Tests/TestHelpers.a48` | Test state in RAM (`T_NUMBER` …), the state machine (`TestStart`, `TestTask`, `TestStateInit`, `TestEnterInit`, `TestSelectNext`), `TestAnnounce`, `TestShowNumber`, `TestInit`, `TestStep`, `TestDue`, `IsTestnumberValid`, `TestNextNumber`, `TestNextPressed` |
| `Tests/Test_01.a48` | Test 1, the visual display test: `TST_Test01Init`, `TST_Test01Step` and its table `Test01Table` (with its own MOVP reader, in one page) |
| `Tests/Test_99.a48` | Test 99, the display test |
| `InitRoutines.a48` | `InitPorts`, `InitRelays`, `InitIndicators` |
| `DisplayRoutines.a48` | 7-segment table (page 3), `Lookup7SegmentCodeForDigit`, `Update7SegmentDisplay`, `Update7SegmentDigit` |
| `HelperRoutines.a48` | `Delay10msecs`, `PulseWatchdog` |
| `Tests/Test_02.a48`, `Tests/Test_04.a48` | SA tests 2 and 4: `TST_Test02Init`/`TST_Test02Step`, `TST_Test04Init`/`TST_Test04Step` |
| `SignatureAnalysis/SAHelpers.a48` | The generic SA routines: `SaInit`, `SaStep`, `SaWriteTarget`, `SaPulseMark` |
| `SignatureAnalysis/SAData.a48` | The SA data page (0x700-0x7FF): `SaGetByte`, the test tables (`SaTest02`, `SaTest04`) and the patterns; included last, and it checks that the page doesn't overflow |

## Memory map
| Address | Contents |
| - | - |
| 0x000 | Reset: `JMP Boot` |
| 0x003 | External interrupt: `RETR` (interrupts are not used) |
| 0x007 | Timer interrupt: `RETR` |
| 0x008 … | Boot, main loop, splash screen, test helpers, the tests (`Test01Table` in its own page), display, init, helper and SA routines |
| 0x300 | 7-segment table (read with `MOVP3`, so it must be in page 3) |
| 0x700-0x7FF | SA data page: `SaGetByte`, the SA test tables, the patterns |

The assembler stops with an error if code runs into page 3 or into the SA data page, or if a table runs past the end of its page.

## Initialisation
Boot calls three routines, in this order.

### CPU port P1
After a reset all P1 lines are high. `InitPorts` clears **SRUP** (P1.2), **HSM** (P1.3) and the watchdog line (P1.5), as the original firmware does at boot. **SRUP** must be low: high, it starts a conversion on N20, and it is also the SA round marker.

### Relays
`InitRelays` writes the relay bytes the original firmware uses for VDC on the highest range, in the same order as the original TaskReconfigure. The input is then on the 1000 V divider, the current source and the shunts are off, the ADC multiplexer selects NORM and **/DH_SAMPLE** is high.

### Indicators
`InitIndicators` switches every lamp on N2 off and sets the keyboard columns low. The polarities differ per line, all confirmed by the original firmware:

| Port | Value | Why |
| - | - | - |
| D201 P4 | `0000` | Keyboard columns, as the original firmware writes at boot |
| D201 P6 | `1011` | HR and OFFSET light at 0, REMOTE at 1 (through the ULN2003 D203); bit 0 = keyboard row, 1 = not selected |
| D201 P7 | `1111` | AUTO, MAN, EXT, INT light at 0 |
| D202 P4, P5 | `1111` | Unit and function codes go to 74LS145 decoders; codes 10-15 light nothing |
| D202 P6 | `0000` | Vpeak marks and sign light at 1 |
| D202 P7 | `1111` | Decimal points light at 0 |

## Display
Each digit is a shift register on N2. `Update7SegmentDisplay` takes the six segment codes in R2-R7: R2 = H201 (left) … R7 = H206 (right). It selects H206, H205, the pair H203/H204 and the pair H201/H202 with P2; in a pair the first byte shifted in ends up in the second digit. `Update7SegmentDigit` shifts 8 bits into a digit, bit 0 (segment a) first, through P20. A 0 lights a segment. The table holds blank and the hex digits 0-F; the patterns for 0-9 are the same as in the original firmware.

## Timing and watchdog
`Delay10msecs` waits 4000 cycles of 2.5 µs = 10 ms. One pass of the main loop takes that plus the time of a step: in the emulator at most 12.7 ms (test 4), so the watchdog (P1.5) is pulsed about every 10 ms, as in the original main loop.

## Building
The code is written for sbasm 3 (`.cr 8048`). In VS Code the default build task ("Assemble 8035 code") runs `sbasm.py` on the open file; assemble `Main.a48`. The result is `DEQIT_Testrom.bin` (just under 2 KB), to be programmed into a 2716 for the D1810 socket.

---
DEQIT Testrom › **Overview** · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)
