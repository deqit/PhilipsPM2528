# dIAG28 Testrom · Internals
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; dIAG28 Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · **Internals**

How the dIAG28 Testrom works inside. The source is in the folder `Firmware/dIAG28_Testrom` of this repository. How to use the testrom is in the [Manual](Manual.md); the signature-analysis scheme, the patterns and the data format are on the [Signature analysis](SignatureAnalysis.md) page.

## Program flow
```mermaid
flowchart TD
    RESET(["Reset at 0x000"]) --> PORTS["InitPorts<br/>P1: SRUP, HSM, watchdog low"]
    PORTS --> REL["InitRelays<br/>VDC, highest range"]
    REL --> IND["InitIndicators<br/>all LEDs off, keyboard columns low"]
    IND --> TRG["InitTrigger<br/>T1 counter cleared and started"]
    TRG --> SPL["Splashscreen<br/>dIAG28 for 2 s"]
    SPL --> SEL["A = 0, the first test<br/>TestStart: IsTestnumberValid, TestEnterMenu"]
    SEL --> LOOP["Main loop, every 10 ms"]
    LOOP --> WD["PulseWatchdog"]
    WD --> TASK["TestTask<br/>menu with countdown, or one step of the test"]
    TASK --> DLY["Delay10msecs"]
    DLY --> LOOP
```

`TestTask` is a state machine with two states. On every pass it first asks `TestNextPressed` whether the trigger was given:

```mermaid
stateDiagram-v2
    [*] --> MENU: TestStart
    MENU --> MENU: trigger, next test
    MENU --> RUN: countdown over, Init of the test
    RUN --> MENU: trigger, same test (after test 0: test 1)
```

| State | Display | What happens |
| - | - | - |
| `T_TestState_MENU` (0) | `t` and the test number, two digits (`t01`), with decimal points | Entered through `TestEnterMenu`: relays and indicators back to the init state (every test starts from the same state), the number and all four decimal points shown, the countdown started. `TestMenuCountdown` switches one point off every `TS_POINT_TICKS` passes (1 s); after the last one it calls the test's Init (through `TestInit`) and switches to `T_TestState_RUN`. A trigger selects the next test (`TestSelectNext`: 0 → 1 → 2 → 3 → 4 → 99 → 0) and enters the menu again, which restarts the countdown |
| `T_TestState_RUN` (1) | The test's own | The test's Step on every pass (through `TestStep`). A trigger enters the menu again, with the same test; after test 0 `TestTask` sets `T_NUMBER` to 1 first, so the menu goes on with test 1 |

The decimal points are D202 P70-P73 (0 = on), the points of the digits in R2-R5 of `Update7SegmentDisplay`; `TestShowPoints` lights points 1 … n, `TestWritePoints` writes any pattern (test 0 uses it for `t00.0` and its error codes). Point 4 (P73) goes out first, point 1 (P70) last.

Test 2 doesn't touch the digits, so `t02` stays on the display while it runs. Before the state machine starts, Boot calls `Splashscreen` (`Splashscreen.a48`): it shows `dIAG28` for 2 s, pulsing the watchdog. It's not a test and not a state.

> [!NOTE]
> `MOV A,#0` in Boot selects the test the menu starts with (test 0, as Philips). An unknown number becomes test 1.

## The trigger
The trigger is a pushbutton on **XC20**, the T1 input of the CPU, as in the Philips SA procedure; N20, which normally drives **XC20**, is taken out. The keys stay free for a keyboard test. The [Manual](Manual.md#the-trigger-button) shows the button and where to connect it.

- `InitTrigger` clears the CPU's counter and starts it on T1 (`STRT CNT`). From then on the CPU counts every falling edge of **XC20** (0 V → -5 V) in hardware, so a press shorter than one pass of the main loop isn't missed.
- `TestNextPressed` reads the counter (`MOV A,T`). Not 0: a trigger (C = 1); the counter is cleared and a lock-out starts.
- During the lock-out the counter is cleared on every pass. While T1 is low (button held) the lock-out starts again, so it ends `TS_TRIG_LOCK` passes (200 ms) after the release. The bounce of press and release gives one trigger.

The interrupt input isn't used: a key press, an external start and a watchdog time-out all arrive on **/INT** (see [Interrupts](../Firmware/Interrupts.md)), and **ENI** is left high, which holds both interrupt latches cleared.

## Tests as tasks
Every test is a task of the main loop. It has two entry points:

- **Init** sets the test's state: step 0, the first step at once. Called once, when the countdown is over.
- **Step** is called on every pass of the main loop while the test runs. It asks `TestDue` whether its next step is due, does at most one step and returns.

So the main loop keeps control: it pulses the watchdog on every pass, and `TestTask` checks the trigger before each step. The test state lives in internal RAM, so a test keeps no registers between calls:

| Address | Name | Contents |
| - | - | - |
| 0x20 | `T_NUMBER` | Current test number |
| 0x21 | `T_STEP` | Step of the test (test 1: table entry; SA: 0-15) |
| 0x22 | `T_TICKS` | Main-loop passes until the next step; reloaded by each step |
| 0x23 | `T_DATA` | SA: offset of the test header in the SA data page |
| 0x24 | `T_STATE` | State of `TestTask`: 0 = menu, 1 = run |
| 0x25 | `T_MENU_TICKS` | Menu: passes left until the next decimal point goes out |
| 0x26 | `T_MENU_POINTS` | Menu: decimal points still on (4 … 0) |
| 0x27 | `T_TRIG_LOCK` | Trigger: passes left in the lock-out; 0 = ready |

What each test does is on its own page; the code behind it:

| Test | Init | Step | In the code |
| - | - | - | - |
| 0 | `t00.0`, then the self-test: `T00RamTest` (returns the cell in R0 and the wrong bits in R1), then `T00TimerTest` (returns the rounds left in R3; round = 17 − R3, 0 = no overflow). On a fault the error code (`E1.cc.bb` or `E2.  nn`, result in `T00_ERR`) and no phase 2; otherwise `t00.1` and `SaInit` with `SaTest00` | `SaStep` (after an error: nothing) | `Tests/Test_00.a48`. CPU ports have no write strobe, so after every P1 write `SaWriteTarget` makes a dummy expander write with no expander selected: its **PROG** pulse is the analyser clock. For the same reason the display is written only in Init, before the first round marker: every display write is a **PROG** pulse too. All of test 0 stays in one page |
| 1 | Entry 0 of `Test01Table` | The next entry every 50 passes (0.5 s), wrapping after the last | `Tests/Test_01.a48`. One entry of 4 bytes per step: the digit (0-9, or blank), D201 P7:P6, D202 P5:P4 and D202 P7:P6. Each entry is the complete state of N2, so every step also switches off the lamp of the step before. The table is read with MOVP, which reads the page it is in, so the reader `Test01GetByte` sits right in front of it; the assembler moves both to the next page if they wouldn't fit, and stops if the table has the wrong length or crosses a page |
| 2 | `SaInit` with `SaTest02` | `SaStep` | `Tests/Test_02.a48`; the table in `SignatureAnalysis/SAData.a48`: 7 targets |
| 3 | Nothing (the display still shows `t03` from the menu) | Scans the key matrix on every pass and shows the first closed key behind the test number with the decimal point of H204 (`t03.214`; `T03Switch` gives its switch number), or `t03` with no point | `Tests/Test_03.a48`; all of test 3 stays in one page, so it starts on a new page |
| 4 | `SaInit` with `SaTest04` | `SaStep` | `Tests/Test_04.a48`; the table in `SignatureAnalysis/SAData.a48`: 11 targets |
| 99 | Nothing | Jumps into `FreeRun` and returns only after a trigger | `Tests/Test_99.a48`, included after the SA data so the loop ends at 0x7FF. The trigger check jumps out to `FreeRunExit` (a RET just before the loop, in the same page), so the loop skips no byte: 64 addresses, 64 clocks |

`TestInit` and `TestStep` in `Tests/TestHelpers.a48` pick the routines by test number. A new test also goes into `IsTestnumberValid` and `TestNextNumber`.

## The SA engine
The SA tests share one engine in `SignatureAnalysis/SAHelpers.a48`. A test only passes its table from the SA data page; the [data format](SignatureAnalysis.md#data-format) and the [patterns](SignatureAnalysis.md#patterns) are on the Signature analysis page.

```mermaid
flowchart TD
    INIT(["Init of an SA test"]) --> SI["SaInit, A = the test's table<br/>T_STEP = 0, first step at once"]
    CALL(["Step of an SA test<br/>every main-loop pass"]) --> SS["SaStep"]
    SS --> DUE{"TestDue:<br/>step due?"}
    DUE -- "no" --> RET(["Return"])
    DUE -- "yes" --> M{"Step 0?"}
    M -- "yes" --> MARK["SaPulseMark<br/>SRUP pulse: start of the round"]
    M -- "no" --> TGT
    MARK --> TGT["SaWriteTarget<br/>for every target, in table order"]
    TGT --> NEXT["T_STEP + 1, 15 → 0<br/>reload T_TICKS with the step delay"]
    NEXT --> RET
```

| Routine | Does |
| - | - |
| `SaInit` | Stores the offset of the test's table in `T_DATA`, sets `T_STEP` to 0 and makes the first step due at once |
| `SaStep` | One step when due: the round marker in step 0, then every target once, then the next step and the step delay |
| `SaWriteTarget` | Writes the pattern value of the current step to one target (an 8243 port or CPU port P1), masked and combined with the fixed value |
| `SaPulseMark` | A short pulse on **SRUP** (P1.2), the round marker |
| `SaGetByte` | Reads a byte from the SA data page with `MOVP`, which reads the page it is in; so it sits in the SA data page itself, next to the tables |

## Memory map
| Address | Contents |
| - | - |
| 0x000 | Reset: `JMP Boot` |
| 0x003 | External interrupt: `RETR` (interrupts are not used) |
| 0x007 | Timer interrupt: `RETR` |
| 0x009 … | Boot, main loop, splash screen, test 1 |
| 0x100 | `Test01GetByte` and `Test01Table`, then tests 2 and 4 |
| 0x200 | 7-segment table, read with `MOVP` by `Lookup7SegmentCodeForDigit` right behind it (same page); display routines and test helpers |
| 0x300 … | Helper and init routines |
| 0x400 | SA routines (in one page) |
| 0x500 | Test 0 |
| 0x600 | Test 3 |
| 0x700 | SA data page: `SaGetByte`, the SA test tables, the patterns |
| 0x7C0-0x7FF | Test 99: the free-run loop |

The assembler stops with an error if code runs into page 2 or into the SA data page, if a table runs past the end of its page, or if a table and its reader end up in different pages.

## Initialisation
Boot calls four routines, in this order.

### CPU port P1
After a reset all P1 lines are high. `InitPorts` clears **SRUP** (P1.2), **HSM** (P1.3) and the watchdog line (P1.5), as the original firmware does at boot. **SRUP** must be low: high, it starts a conversion on N20, and it is also the SA round marker. **ENI** (P1.6) stays high, which holds the interrupt latches cleared: the testrom doesn't use the interrupt.

### Relays
`InitRelays` writes the relay bytes the original firmware uses for VDC on the highest range, in the same order as the original TaskReconfigure. The input is then on the 1000 V divider, the current source and the shunts are off, the ADC multiplexer selects NORM and **/DH_SAMPLE** is high.

### Indicators
`InitIndicators` switches every lamp on N2 off and sets the keyboard columns low, with the values the original firmware uses. The polarity differs per line; see the expander ports [N2 D201](../Firmware/Ports.md#n2-d201-keyboard-and-mode-leds) and [N2 D202](../Firmware/Ports.md#n2-d202-function-unit-sign-and-decimal-point) on the Ports page.

### Trigger
`InitTrigger` clears the CPU's counter, starts it on T1 and clears the lock-out; see [The trigger](#the-trigger).

## Display
Each digit is a shift register on N2. `Update7SegmentDisplay` takes the six segment codes in R2-R7: R2 = H201 (left) … R7 = H206 (right). It selects H206, H205, the pair H203/H204 and the pair H201/H202 with P2; in a pair the first byte shifted in ends up in the second digit. `Update7SegmentDigit` shifts 8 bits into a digit, bit 0 (segment a) first, through P20. A 0 lights a segment. The table holds blank and the hex digits 0-F; the patterns for 0-9 are the same as in the original firmware. The letters of the splash screen and the menu have their own codes (`SEG_…`) in `Constants.a48`.

## Timing and watchdog
`Delay10msecs` waits 4000 cycles of 2.5 µs = 10 ms. One pass of the main loop takes that plus the time of the trigger check and of a step, so the watchdog (P1.5) is pulsed about every 10 ms, as in the original main loop.

## Building
The code is written for sbasm 3 (`.cr 8048`). In VS Code the default build task ("Assemble 8035 code") runs `sbasm.py` on the open file; assemble `Main.a48`. The result is `dIAG28.bin` (about 1.8 KB), to be programmed into a 2716 for the D1810 socket.

---
dIAG28 Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · **Internals**
