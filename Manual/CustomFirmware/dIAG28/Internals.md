# dIAG28 Testrom · Internals
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · **Internals**
<!-- /menu -->

How the dIAG28 Testrom works inside. The source is in the folder `Firmware/Custom/dIAG28` of this repository. The code it shares with the [cAL28 Testrom](../cAL28/README.md) is in `Firmware/Custom/_common`: the start state of the relays and lamps, the 7-segment display, the decimal points, a number as two digits, the 10 ms delay and the watchdog pulse. How to use the testrom is in the [Manual](Manual.md); the signature-analysis scheme, the patterns and the data format are on the [Signature analysis](SignatureAnalysis.md) page.

## Program flow
```mermaid
flowchart TD
    RESET(["Reset at 0x000"]) --> PORTS["InitPortP1<br/>P1: SRUP, HSM, watchdog low"]
    PORTS --> REL["InitRelays<br/>V DC, highest range"]
    REL --> IND["InitIndicators<br/>all LEDs off, keyboard columns low"]
    IND --> TRG["InitTrigger<br/>T1 counter cleared and started"]
    TRG --> SPL["Splashscreen<br/>text, then dIAG28 for 2 s"]
    SPL --> SEL["A = 1, the first test<br/>TestStartStatemachine: IsTestnumberValid, TestEnterMenu"]
    SEL --> LOOP["Main loop, every 10 ms"]
    LOOP --> WD["MainPulseWatchdog<br/>not in T_TestState_STARVE"]
    WD --> TASK["TestTask<br/>menu with countdown, or one step of the test"]
    TASK --> DLY["Delay10msecs"]
    DLY --> LOOP
```

`TestTask` is a state machine with three states. On every pass it first asks `TestIsNextPressed` whether the trigger was given:

```mermaid
stateDiagram-v2
    [*] --> MENU: TestStartStatemachine
    MENU --> MENU: trigger, next test
    MENU --> RUN: countdown over, Init of the test
    RUN --> MENU: trigger, same test (after test 0: test 1)
    RUN --> STARVE: tests 5 and 6, WdPhase
    STARVE --> RUN: WdPhase, time-out or 12 s
    STARVE --> MENU: trigger
```

| State | Display | What happens |
| - | - | - |
| `T_TestState_MENU` (0) | `t` and the test number, two digits (`t01`), with decimal points | Entered through `TestEnterMenu`: relays and indicators back to the init state (every test starts from the same state), the number and all four decimal points shown, the countdown started. `TestMenuCountdown` switches one point off every `TS_POINT_TICKS` passes (1 s); after the last one it calls the test's Init (through `TestInit`) and switches to `T_TestState_RUN`. A trigger selects the next test (`TestSelectNext`, `TestNextNumber`: 0 → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 98 → 99 → 0) and enters the menu again, which restarts the countdown |
| `T_TestState_RUN` (1) | The test's own | The test's Step on every pass (through `TestStep`). A trigger enters the menu again, with the same test; after test 0 `TestTask` sets `T_NUMBER` to 1 first, so the menu goes on with test 1 |
| `T_TestState_STARVE` (2) | The test's own | As `T_TestState_RUN`, but `MainPulseWatchdog` skips the watchdog pulse. Only `WdPhase` (tests 5 and 6) sets and clears it, for the starved phase of the watchdog check. A trigger enters the menu, as in `T_TestState_RUN` |

The decimal points are D202 P70-P73 (0 = on), the points of the digits in R2-R5 of `Update7SegmentDisplay`; `TestShowPoints` lights points 1 … n, `WritePoints` writes any pattern (test 0 uses it for `t00.0` and its error codes, `TestShowBars` for the point of `t05.` to `t11.`). Test 3 uses its own copy, `T03ShowPoint`. Point 4 (P73) goes out first, point 1 (P70) last.

Test 2 doesn't touch the digits, so `t02` stays on the display while it runs. Before the state machine starts, Boot calls `Splashscreen` (`_common/Splashscreen.a48`): it runs the text `PHILIPS 2528 dIAG28` in from the right, one character per 0.2 s, and leaves `dIAG28` on the display for 2 s, pulsing the watchdog. The text is in `_common/SplashText.a48`, which test 99 uses too; the name comes from `SPLASH_1` to `SPLASH_6` in `Constants.a48`. It's not a test and not a state.

> [!NOTE]
> `MOV A,#1` in Boot selects the test the menu starts with (test 1). `IsTestnumberValid` accepts 0-12 and 99; any other number becomes test 1.

## The trigger
The trigger is a pushbutton on **XC20**, the T1 input of the CPU, as in the Philips SA procedure; N20, which normally drives **XC20**, is taken out. The keys stay free for a keyboard test. The [Manual](Manual.md#the-trigger-button) shows the button and where to connect it.

- `InitTrigger` clears the CPU's counter and starts it on T1 (`STRT CNT`). From then on the CPU counts every falling edge of **XC20** (0 V → -5 V) in hardware, so a press shorter than one pass of the main loop isn't missed.
- `TestIsNextPressed` reads the counter (`MOV A,T`). Not 0: a trigger (C = 1); the counter is cleared and a lock-out starts.
- During the lock-out the counter is cleared on every pass. While T1 is low (button held) the lock-out starts again, so it ends `TS_TRIG_LOCK` passes (200 ms) after the release. The bounce of press and release gives one trigger.

The interrupt input isn't used: a key press, an external start and a watchdog time-out all arrive on **/INT** (see [Interrupts](../../PhilipsFirmware/Interrupts.md)), and **ENI** is left high, which holds both interrupt latches cleared. Only tests 6 and 8 set it low to arm them; `TestEnterMenu` sets it high again, and sets **/INT0** (P1.7) high as well, so it is an input.

## Tests as tasks
Every test is a task of the main loop. It has two entry points, `TST_TestnnInit` and `TST_TestnnStep` (nn = the test number: `TST_Test05Init`, `TST_Test05Step`):

- **Init** sets the test's state: step 0, the first step at once. Called once, when the countdown is over.
- **Step** is called on every pass of the main loop while the test runs. Tests with timed steps (test 1, the SA tests) ask `TestIsStepDue` whether the next step is due; a Step does at most one step and returns.

So the main loop keeps control: it pulses the watchdog on every pass (`MainPulseWatchdog`; not in `T_TestState_STARVE`, see tests 5 and 6), and `TestTask` checks the trigger before each step. The test state lives in internal RAM, so a test keeps no registers between calls:

| Address | Name | Contents |
| - | - | - |
| 0x20 | `T_NUMBER` | Current test number |
| 0x21 | `T_STEP` | Step of the test (test 1: table entry; SA: 0-15; tests 5 and 6: watchdog phase) |
| 0x22 | `T_TICKS` | Main-loop passes until the next step; reloaded by each step (tests 5 and 6: windows left in the watchdog phase) |
| 0x23 | `T_DATA` | SA: offset of the test header in the SA data page |
| 0x24 | `T_STATE` | State of `TestTask`: `T_TestState_MENU` (0), `T_TestState_RUN` (1), `T_TestState_STARVE` (2, run without watchdog pulses: tests 5 and 6) |
| 0x25 | `T_MENU_TICKS` | Menu: passes left until the next decimal point goes out |
| 0x26 | `T_MENU_POINTS` | Menu: decimal points still on (4 … 0) |
| 0x27 | `T_TRIG_LOCK` | Trigger: passes left in the lock-out; 0 = ready |
| 0x28-0x2C | `T_STATUS00`-`T_STATUS04` | Status cells of the running test, see below |

Only one test runs at a time, so the tests share the status cells. Each test gives them its own meaning and sets them in its Init:

| Test | `T_STATUS00` | `T_STATUS01` | `T_STATUS02` | `T_STATUS03` | `T_STATUS04` |
| - | - | - | - | - | - |
| 0 | Result of the self-test (0 = pass, 1 = RAM, 2 = timer) | | | | |
| 5 | Digit A | | | | |
| 6 | Digit A | Digit B | Digit C | | |
| 7 | Results of this round (`T07_F_…`) | The signals (**DA0**, **DLEN1**-**DLEN3**) that still match in this round (`T07_M_…`) | | | |
| 8 | Digit A | Digit B | Digit C | State (`T08_S_…`): start, quiet, or event shown | |
| 9 | D3404 Q1-Q8 that still match in this round | D3404 Q9-Q16 | D3401 Q1-Q8 | D3401 Q9-Q16 | Flags (`T09_F_…`) |
| 10 | Part (0-3) | Next byte of part A | | 1 = a key was down | |
| 11 | Address that is tried or found | Expected status | Byte that was sent | 1 = a key was down | Part: 0 = self-test, 1 = SA |
| 99 | Scene (offset in `T99Scenes`) | | | | |

All addresses are defined in `Constants.a48`; 0x2D-0x3F is free.

What each test does is on its own page; the code behind it:

| Test | Init | Step | In the code |
| - | - | - | - |
| 0 | `t00.0`, then the self-test: `T00RamTest` (returns the cell in R0 and the wrong bits in R1), then `T00TimerTest` (returns the rounds left in R3; round = 17 − R3, 0 = no overflow). On a fault the error code (`E1.cc.bb` or `E2.  nn`, result in `T_STATUS00`) and no phase 2; otherwise `t00.1` and `SaInit` with `SaTest00` | `SaStep` (after an error, `T_STATUS00` not 0: nothing) | `Tests/Test_00/Test_00.a48`. CPU ports have no write strobe, so after every P1 write `SaWriteTarget` makes a dummy expander write with no expander selected: its **PROG** pulse is the analyser clock. For the same reason the display is written only in Init, before the first round marker: every display write is a **PROG** pulse too |
| 1 | Entry 0 of `Test01Table` | The next entry every 50 passes (0.5 s), wrapping after the last | `Tests/Test_01/Test_01.a48`. One entry of 4 bytes per step: the digit (0-9, or blank), D201 P7:P6, D202 P5:P4 and D202 P7:P6. Each entry is the complete state of N2, so every step also switches off the lamp of the step before. The table is read with MOVP, which reads the page it is in, so the reader `Test01GetByte` sits right in front of it; the assembler moves both to the next page if they wouldn't fit, and stops if the table has the wrong length or crosses a page |
| 2 | `SaInit` with `SaTest02` | `SaStep` | `Tests/Test_02/Test_02.a48`; the table in `Tests/Shared/SAData.a48`: 7 targets |
| 3 | Nothing (the display still shows `t03` from the menu) | Pulses **SRUP**, then scans all five columns of the key matrix on every pass (same D201 accesses every scan, for the signatures) and shows the first closed key behind the test number with the decimal point of H204 (`t03.214`; `T03Switch` gives its switch number, `T03ShowPoint` writes the point), or `t03` with no point | `Tests/Test_03/Test_03.a48`; `T03Switch` is checked to be in the page of its `MOVP` |
| 4 | `SaInit` with `SaTest04` | `SaStep` | `Tests/Test_04/Test_04.a48`; the table in `Tests/Shared/SAData.a48`: 11 targets |
| 5 | `WdInit` (watchdog phase 0), digit A empty | One window of about 100 ms: `T05Sync` (digit B: D7 pulse, then D6 and D7 again, each half a period later; up to three tries), `T05Watchdog` (digit A: one call of `WdPhase`, its events become the bars), then `TestShowBars`: 50 ms delay and `t05.ABC` with the horizontal bars of digits 4-6 | `Tests/Test_05/Test_05.a48`. The wait loops read the port every 4 cycles, because the sync pulses are 16 µs wide. The trigger isn't lost during a window: T1 counts it in hardware |
| 6 | `WdInit`, digits empty, **/INT0** an input, **ENI** low (latches armed) | `WdPhase`; at its time-out event: digit A. Otherwise **/INT0** low: digit C; **/INT** low (`JNI`) with status bit D5 = 1: digit B. Each check pulses **ENI** and checks that **/INT** and **/INT0** are high again. Then `TestShowStatus` | `Tests/Test_06/Test_06.a48`; the digits in `T_STATUS00`-`T_STATUS02` |
| 7 | Results cleared, `SaInit` with `SaTest07` | If a step is due and there has been one before: `T07Check` reads 0x08, works out from `SaPat01` and `SaPat23` what **DA0** and **DLEN1**-**DLEN3** were in the last step, and drops the signals that don't match D7 from `T_STATUS01`; after step 15 `T07Show` shows `t07.ABC` with `TestShowBars` and clears the results. Then `SaStep`, and exactly 16 cycles (40 µs) after its last write the speed check: a second read of 0x08, compared with the byte just written | `Tests/Test_07/Test_07.a48`; the table in `Tests/Shared/SAData.a48`: 2 targets, both MOVX writes, the data bit last. The reads give no **/WR** pulse and the display is written through **PROG**, so neither changes the signatures. The 16 cycles include the end of `SaStep`: count again after a change there |
| 8 | Digits empty, the latch on N34 cleared, **ENI** low (latches armed) | Reads **DA1** (0x08) and **/INT0**. One of them low, and quiet before: 50 ms delay, `T08Interrupt` (digit B, with `IntLow` and `IntClear` from `Tests/Shared/Interrupt.a48`) and `T08Latch` (digits A and C). A key press only gets an **ENI** pulse. Then `TestShowStatus` | `Tests/Test_08/Test_08.a48`. `T08ReadAsFirmware` copies the **DLEN2** pulse and the reads of the original interrupt handler (0x000D, 0x0245, 0x0253) cycle for cycle: 10 cycles high, the first read 19 cycles later, then one every 22 cycles |
| 9 | All outputs possible, step 15 due at once: the test sends one step before the first round, so that step 0 knows what the outputs were | If a step is due: **SRUP** pulse in step 0, `SendWord` (`Tests/Shared/SendWord.a48`) with **DLEN2** and with **DLEN3**, a read of **DA1** after each (`T09ReadDA1`). `T09Match` then drops the outputs that should have fallen but didn't, or the other way round. After step 15 one more **DLEN2** word, and `T09Show` shows `t09.APP` with `TestShowBars` | `Tests/Test_09/Test_09.a48`, with its own data `T09Words` and the pin table `T09Pins`. It doesn't use `SaStep`, only `SaPulseMark`. `T09Digit5` copies the 10⁵ logic of N34. The load pulse comes exactly 10 cycles after the device select goes off: count again after a change there |
| 10 | Part A, `t10.A` | `KeyPressed` (`Tests/Shared/KeyPress.a48`) looks for a new key press; if there is one, the next part starts and `T10Start` shows it. Then, if a step is due, one word goes out with `T10Word`: in part A the next three bytes (0x55, then always 0x23 more; **SRUP** pulse at the first of the 10 words), in the other parts the fixed reading from `T10Readings`, every 50 passes | `Tests/Test_10/Test_10.a48`. The device select goes off exactly 4 cycles (10 µs) after the last bit, so that bit is sent outside the loop |
| 11 | Check 0, **/INT0** an input | One check of `T11Table` per pass (3 bytes: control word, byte, expected status; bit 0 of the control word, rsv, marks a command). `T11Word` sends the word, for a command first with **ATN** and **DAV**; `T11Read` pulses **DLEN2** and reads status and byte. A wrong check shows its number with `T11Show` and starts a new round; only check 6 first tries the next address. A key (`KeyPressed`) switches to part SA: **SRUP** pulse at the start of a round, always address 22, two more words, rsv on in the commands, and instead of `T11Read` only the **DLEN2** pulse (`T11Load`): the next word shifts the status out | `Tests/Test_11/Test_11.a48`, and `Tests/Test_11/Test_11_Start.a48` for the key and the start of a round. The interrupt latch gets its **ENI** pulse after every check without **DAV**, so check 9 still sees the interrupt of check 8 |
| 12 | Nothing | `TST_Test12Step` jumps into `FreeRun`, which returns only after a trigger | `Tests/Test_12/Test_12.a48`, included after the SA data so the loop ends at 0x7FF. The trigger check jumps out to `FreeRunExit` (a RET just before the loop, in the same page), so the loop skips no byte: 64 addresses, 64 clocks |
| 99 | Scene 1, first frame at once | If a frame is due, `T99Draw` jumps to the scene (`JMPP`), which works out the pattern of each digit from the step number, straight into R2-R7. Then the next step or scene, and `Update7SegmentDisplay` | `Tests/Test_99/Test_99.a48`, one file per scene (`Tests/Test_99/Test_99_Snake.a48` and so on), `Tests/Test_99/Test_99_Tables.a48` for the tables, `Tests/Test_99/Test_99_Start.a48` for Init, `Tests/Test_99/Test_99_Lights.a48` for the button LEDs and the decimal point, `Tests/Test_99/Test_99_Bang.a48` and `Tests/Test_99/Test_99_BangLeds.a48` for the big bang, `Tests/Test_99/Test_99_Next.a48` for the choice of the next scene, and `Tests/Test_99/Test_99_Rain.a48` in bank 1. The text of scene 1 is that of the splash screen (`_common/SplashText.a48`). R2-R7 are also RAM 0x02-0x07, so the scenes work in register bank 1 and write them with `MOV @R1`. `T99Scenes` has 3 bytes per scene: passes per step, number of steps, address |
| Shared | | | `Tests/Shared/TestWatchdog.a48`: `WdInit` and `WdPhase`, the watchdog phases of tests 5 and 6, one call per window: pulsed for 10 windows, starved (`T_STATE` = `T_TestState_STARVE`, so `MainPulseWatchdog` skips the pulse) until status bit D5 = 0 (time-out) or 120 windows (12 s) have passed, then pulsed again for 5 windows. Returns an event (end of pulsed phase, fired, not fired, recovered). `Tests/Shared/TestBars.a48`: `BarSet` (one bar of a digit on or off), `TestShowBars` (three digits, tests 5 to 9), `TestShowStatus` (the same with the digits in `T_STATUS00`-`T_STATUS02`, tests 6 and 8) and `BarsSeen` (0 seen, 1 seen; tests 7 and 9). `TestShowDigits`, the last part of `TestShowBars`, shows any five digits with the point after the test number; tests 10 and 11 use it directly. `Tests/Shared/Interrupt.a48`: the interrupt latches, for tests 6 and 8. `Tests/Shared/SendWord.a48`: serial words to N32 and N34 and the `DLEN` values, for tests 8 to 11. `Tests/Shared/KeyPress.a48`: a new key press (`T_KEY_DOWN` = `T_STATUS03`), for tests 10 and 11 |

`TestInit` and `TestStep` in `Tests/Shared/TestTask.a48` pick the `TST_TestnnInit` and `TST_TestnnStep` routines by test number; an unknown number goes to test 1. For tests 5 to 11 they call `TestInitHigh` and `TestStepHigh` in bank 1 (`Tests/Shared/TestDispatch.a48`), which make the choice there with a jump table (`JMPP`). A new test also goes into `IsTestnumberValid` and `TestNextNumber`.

## Two ROM banks
The testrom fills two 2716s. The CPU sees them as two banks of 2 KB, as in the original firmware:

| Bank | Address | Socket | File | Contents |
| - | - | - | - | - |
| MB0 | 0x000-0x7FF | D1810 | `diag28_lo.bin` | Boot, main loop, menu, display and SA routines, SA data, tests 0-4, 12 and 99 |
| MB1 | 0x800-0xFFF | D1813 | `diag28_hi.bin` | Tests 5 to 11, a part of test 99, `Tests/Shared/TestDispatch.a48`, `Tests/Shared/TestWatchdog.a48`, `Tests/Shared/TestBars.a48` |

`JMP` and `CALL` hold an 11-bit address; the twelfth bit, A11, comes from the last `SEL MB0` or `SEL MB1`. A `RET` restores the full address, but not the bank selection. So every crossing is written out:

| Crossing | Code | Where |
| - | - | - |
| Bank 0 calls bank 1 | `SEL MB1`, `CALL`, `SEL MB0` | `TestInit` and `TestStep`, for tests 5 to 11; test 99 for its part in bank 1 |
| Bank 1 calls bank 0 | `SEL MB0`, `CALL`, `SEL MB1` | The tests in bank 1, for the delay, display, watchdog-pulse and SA routines |

Code in bank 0 always runs with MB0 selected and code in bank 1 with MB1. Conditional jumps stay in their page and `MOVP` reads its own page, so they need no `SEL`. The assembler doesn't check the bank: a forgotten `SEL` gives no error, but a jump into the wrong EPROM.

## The SA engine
The SA tests share one engine in `Tests/Shared/SAHelpers.a48`. A test only passes its table from the SA data page; the [data format](SignatureAnalysis.md#data-format) and the [patterns](SignatureAnalysis.md#patterns) are on the Signature analysis page.

```mermaid
flowchart TD
    INIT(["Init of an SA test"]) --> SI["SaInit, A = the test's table<br/>T_STEP = 0, first step at once"]
    CALL(["Step of an SA test<br/>every main-loop pass"]) --> SS["SaStep"]
    SS --> DUE{"TestIsStepDue:<br/>step due?"}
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
| `SaWriteTarget` | Writes the pattern value of the current step to one target (an 8243 port, CPU port P1 or an I/O address with MOVX), masked and combined with the fixed value |
| `SaPulseMark` | A short pulse on **SRUP** (P1.2), the round marker |
| `SaGetByte` | Reads a byte from the SA data page with `MOVP`, which reads the page it is in; so it sits in the SA data page itself, next to the tables |

## Memory map
### Bank 0: D1810
| Address | Contents |
| - | - |
| 0x000 | Reset: `JMP Boot` |
| 0x003 | External interrupt: `RETR` (interrupts are not used) |
| 0x007 | Timer interrupt: `RETR` |
| 0x008-0x0F6 | Boot, main loop, splash screen, test 99 (Init, the big bang and the choice of the next scene), test 1 |
| 0x0F7-0x0FF | Free |
| 0x100 | `Test01GetByte` and `Test01Table` (moved to the next page start when they wouldn't fit), init routines |
| 0x200 | 7-segment table, read with `MOVP` by `Lookup7SegmentCodeForDigit` right behind it (same page); display routines |
| 0x244 … | SA routines, test helpers, test 3, helper routines (`Delay10msecs`, `TwoDigits`, `MainPulseWatchdog`, `PulseWatchdog`, `TestShowPoints`) |
| 0x4C6-0x4FB | Test 99: the button LEDs and the decimal point |
| 0x4FC-0x4FF | Free |
| 0x500 | Test 0 |
| 0x5EC-0x5FC | Test 99: the figure eight |
| 0x5FD-0x5FF | Free |
| 0x600-0x6F2 | Test 99: the scenes and their tables; the text of the splash screen |
| 0x6F3-0x6FF | Free |
| 0x700 | SA data page: `SaGetByte`, the SA test tables, the patterns; then tests 2 and 4 |
| 0x7A3-0x7B8 | Test 99: the LEDs of the big bang |
| 0x7B9-0x7BF | Free |
| 0x7C0-0x7FF | Test 12: the free-run loop |

### Bank 1: D1813
| Address | Contents |
| - | - |
| 0x800 | The watchdog phases (tests 5 and 6), the bar and display routines |
| 0x8A1 | Test 6 |
| 0x8F7 | The interrupt latches (tests 6 and 8) |
| 0x91A | Test 5 |
| 0x9F5-0x9FF | Free |
| 0xA00-0xAC9 | Test 7 |
| 0xACA-0xAEC | A part of test 99 |
| 0xAED-0xAFF | Free |
| 0xB00-0xBB3 | Test 8 |
| 0xBB4-0xBE4 | Test 11: the key, the start of a round |
| 0xBE5-0xBFF | Free |
| 0xC00-0xCD2 | Test 9: the test itself and its data |
| 0xCD3-0xCFF | Free |
| 0xD00-0xD7A | Test 9: the display |
| 0xD7B-0xDAC | The sending of a word (tests 9 to 11) |
| 0xDAD-0xDE2 | `TestInitHigh` and `TestStepHigh` |
| 0xDE3-0xDFF | Free |
| 0xE00-0xEC5 | Test 10 |
| 0xEC6-0xEEE | Test 11: sending a word, reading the status |
| 0xEEF-0xEFF | Free |
| 0xF00-0xFF3 | Test 11: the checks and their table |
| 0xFF4-0xFFF | Free |

The listing shows the addresses of bank 1 without the 0x800, because the 8048 overlay of sbasm only knows 0x000-0x7FF.

### Order and free space

Every test has its own folder in `Tests`, with `Test_nn.a48` as the main file: the description, the constants, Init and Step (Init of test 99 and Step of test 11 are in a `_Start` file, because of the space). Larger tests have more files, one per part, such as `Test_05_Sync.a48`. `Tests/Shared` holds the code for all tests. The folders say nothing about the place in the ROM: that is the order of the includes in `Main.a48`. Most tests are one block of code, but test 9 needs two pages, test 11 is spread over three gaps and test 99 over eight places. Eleven things sit at a fixed address: in bank 0 the 7-segment table (0x200), test 0 (0x500, so its conditional jumps don't cross a page), test 99 (0x600), the SA data page (0x700) and the free-run loop (0x7C0), and in bank 1 tests 7 (0xA00), 8 (0xB00), 9 (0xC00 and 0xD00), 10 (0xE00) and 11 (0xF00), for their conditional jumps too. Everything else follows in the order of the includes in `Main.a48`. The page limits are checked by the assembler: it stops on a conditional jump that leaves its page (the 8048 can only jump within the page), if code runs into the 7-segment table or the SA data page, if a table runs past the end of its page, or if a table and its `MOVP` end up in different pages. After a change that gives such an error, a different order of the includes fixes it. Free: 41 bytes in bank 0 (0x0F7-0x0FF, 0x1FB-0x1FF, 0x4FC-0x4FF, 0x5FD-0x5FF, 0x6F3-0x6FF and 0x7B9-0x7BF) and 160 bytes in bank 1, in seven pieces of at most 45 bytes. Digit A is the watchdog in tests 5 and 6.

## Initialisation
Boot calls four routines, in this order.

### CPU port P1
After a reset all P1 lines are high. `InitPortP1` clears **SRUP** (P1.2), **HSM** (High Speed Mode, P1.3) and the watchdog line (P1.5), as the original firmware does at boot. **SRUP** must be low: high, it starts a conversion on N20, and it is also the SA round marker. **ENI** (P1.6) stays high, which holds the interrupt latches cleared: the testrom doesn't use the interrupt.

### Relays
`InitRelays` writes the relay bytes the original firmware uses for V DC on the highest range, in the same order as the original TaskReconfigure. The input is then on the 1000 V divider, the current source and the shunts are off, the ADC multiplexer selects NORM and **/DH_SAMPLE** is high.

### Indicators
`InitIndicators` switches every lamp on N2 off and sets the keyboard columns low, with the values the original firmware uses. The polarity differs per line; see the expander ports [N2 D201](../../PhilipsFirmware/Ports.md#n2-d201-keyboard-and-mode-leds) and [N2 D202](../../PhilipsFirmware/Ports.md#n2-d202-function-unit-sign-and-decimal-point) on the Ports page.

### Trigger
`InitTrigger` clears the CPU's counter, starts it on T1 and clears the lock-out; see [The trigger](#the-trigger).

## Display
Each digit is a shift register on N2. `Update7SegmentDisplay` takes the six segment codes in R2-R7: R2 = H201 (left) … R7 = H206 (right). It selects H206, H205, the pair H203/H204 and the pair H201/H202 with P2; in a pair the first byte shifted in ends up in the second digit. `Update7SegmentDigit` shifts 8 bits into a digit, bit 0 (segment a) first, through P20. A 0 lights a segment. The table holds blank and the hex digits 0-F; the patterns for 0-9 are the same as in the original firmware. The letters of the splash screen and the menu have their own codes (`SEG_…`) in `Constants.a48`.

## Timing and watchdog
`Delay10msecs` waits 4000 cycles of 2.5 µs = 10 ms. One pass of the main loop takes that plus the time of the trigger check and of a step, so the watchdog (P1.5) is pulsed about every 10 ms (`MainPulseWatchdog`, which calls `PulseWatchdog`), as in the original main loop.

## Building
The code is written for sbasm 3 (`.cr 8048`). Open the folder `Firmware/Custom` in VS Code: the task "Assemble dIAG28" runs `sbasm.py` on `Main.a48`, and the default build task ("Assemble all") builds both versions of the cAL28 Testrom as well. One run gives two files of exactly 2 KB, next to `Main.a48`, each for its own 2716:

| File | Socket |
| - | - |
| `diag28_lo.bin` | D1810 |
| `diag28_hi.bin` | D1813 |

A second `.TF` line in `Main.a48`, followed by `.or $0000`, closes the first file and starts the second. The two files belong together: always program both from the same build. After a change in `Firmware/Custom/_common`, build both versions of the cAL28 Testrom again as well.

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · **Internals**
<!-- /menu -->
