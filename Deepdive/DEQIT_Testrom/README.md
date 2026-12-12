# DEQIT Testrom
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; DEQIT Testrom › **Overview** · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)

The DEQIT Testrom is our own test firmware for the PM2528 CPU, in the folder `Firmware/DEQITTestrom` of this repository. It replaces the original EPROM 2514.5 with one 2716 in the D1810 socket and is used to test the hardware: the display and indicators, the relays, and a signature-analysis (SA) test of every expander output. It builds on what we learned from the original firmware (see [Firmware](../Firmware/README.md)), but it is a new program, not a modified copy.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## Functions
- Bringing the instrument into a safe, known state: all relays as for VDC on the highest range, all indicators off
- A splash screen, then a test menu: the test number with a 4 s countdown on the decimal points. A trigger button on **XC20** selects the next test, and stops a running test
- The tests, each on its own page:

| Test | Page | What it checks | Philips |
| - | - | - | - |
| 0 | [Test 0](Test00.md) | The CPU: internal RAM and timer (self-test), then port P1 by signature analysis | Test 0 |
| 1 | [Test 1](Test01.md) | Every lamp, digit and decimal point on N2, one at a time (visual) | Test 1 |
| 2 | [Test 2](Test02.md) | The outputs of the N2 expanders D201 and D202, by signature analysis | Test 2 |
| 3 | [Test 3](Test03.md) | The keys: shows the key you hold down | Test 3 |
| 4 | [Test 4](Test04.md) | The motherboard expanders D1701-D1703 and their relays, by signature analysis | Test 4 |
| 99 | [Test 99](Test99.md) | Free run: the address lines, by signature analysis on ALE | Free run |

How to prepare the meter, build the trigger button and work the menu is in the [Manual](Manual.md). How signature analysis works in this firmware, and how to set up the analyser, is on the [Signature analysis](SignatureAnalysis.md) page.

## Program flow
```mermaid
flowchart TD
    RESET(["Reset at 0x000"]) --> PORTS["InitPorts<br/>P1: SRUP, HSM, watchdog low"]
    PORTS --> REL["InitRelays<br/>VDC, highest range"]
    REL --> IND["InitIndicators<br/>all LEDs off, keyboard columns low"]
    IND --> TRG["InitTrigger<br/>T1 counter cleared and started"]
    TRG --> SPL["Splashscreen<br/>≡tESt≡ for 2 s"]
    SPL --> SEL["A = 1, the first test<br/>TestStart: IsTestnumberValid, TestEnterMenu"]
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
    RUN --> MENU: trigger, same test
```

| State | Display | What happens |
| - | - | - |
| `T_TestState_MENU` (0) | `t` and the test number, two digits (`t 01`), with decimal points | Entered through `TestEnterMenu`: relays and indicators back to the init state (every test starts from the same state), the number and all four decimal points shown, the countdown started. `TestMenuCountdown` switches one point off every `TS_POINT_TICKS` passes (1 s); after the last one it calls the test's Init (through `TestInit`) and switches to `T_TestState_RUN`. A trigger selects the next test (`TestSelectNext`: 0 → 1 → 2 → 3 → 4 → 99 → 0) and enters the menu again, which restarts the countdown |
| `T_TestState_RUN` (1) | The test's own | The test's Step on every pass (through `TestStep`). A trigger enters the menu again, with the same test |

The decimal points are D202 P70-P73 (0 = on); `TestShowPoints` lights points 1 … n. Point 4 (P73) goes out first, point 1 (P70) last.

Test 2 doesn't touch the digits, so `t 02` stays on the display while it runs. Before the state machine starts, Boot calls `Splashscreen` (`Splashscreen.a48`): it shows `≡tESt≡` for 2 s, pulsing the watchdog. It's not a test and not a state.

> [!NOTE]
> `MOV A,#1` in Boot selects the test the menu starts with. An unknown number becomes test 1.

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

Each test page describes its Init and Step.

`TestInit` and `TestStep` in `Tests/TestHelpers.a48` pick the routines by test number. A new test also goes into `IsTestnumberValid` and `TestNextNumber`.

## Files
| File | Contents |
| - | - |
| `Main.a48` | Vectors, Boot, main loop; includes the other files |
| `Constants.a48` | RAM map (`T_NUMBER` …), segment codes, `TS_POINT_TICKS`, `TS_TRIG_LOCK` |
| `Splashscreen.a48` | `Splashscreen`: `≡tESt≡` for 2 s after reset |
| `Tests/TestHelpers.a48` | The state machine (`TestStart`, `TestTask`, `TestEnterMenu`, `TestMenuCountdown`, `TestSelectNext`), `TestShowNumber`, `TestShowPoints`, `TestInit`, `TestStep`, `TestDue`, `IsTestnumberValid`, `TestNextNumber`, `TestNextPressed` |
| `Tests/Test_01.a48` | Test 1, the visual display test: `TST_Test01Init`, `TST_Test01Step` and its table `Test01Table` (with its own MOVP reader, in one page) |
| `Tests/Test_02.a48` | SA test 2: `TST_Test02Init`, `TST_Test02Step` |
| `Tests/Test_00.a48` | Test 0: `TST_Test00Init`, `TST_Test00Step`, the self-test `T00RamTest`, `T00TimerTest` (in one page) |
| `Tests/Test_03.a48` | Test 3, the key test: `TST_Test03Init`, `TST_Test03Step`, the table `T03Switch` (in one page) |
| `Tests/Test_04.a48` | SA test 4: `TST_Test04Init`, `TST_Test04Step` |
| `Tests/Test_99.a48` | Test 99, the free run: `TST_Test99Init`, `TST_Test99Step` and the loop `FreeRun` at 0x7C0-0x7FF; included last |
| `InitRoutines.a48` | `InitPorts`, `InitTrigger`, `InitRelays`, `InitIndicators` |
| `DisplayRoutines.a48` | 7-segment table (start of page 2), `Lookup7SegmentCodeForDigit`, `Update7SegmentDisplay`, `Update7SegmentDigit` |
| `HelperRoutines.a48` | `Delay10msecs`, `PulseWatchdog` |
| `SignatureAnalysis/SAHelpers.a48` | The generic SA routines: `SaInit`, `SaStep`, `SaWriteTarget` (8243 ports and CPU port P1), `SaPulseMark` |
| `SignatureAnalysis/SAData.a48` | The SA data page (0x700-0x7FF): `SaGetByte`, the test tables `SaTest00`, `SaTest02`, `SaTest04` and the patterns; it checks that the page doesn't overflow |
| `DSView/sa_pm2528/` | The **SA PM2528** protocol decoder for DSView (signature analysis with qualifier), see [Signature analysis](SignatureAnalysis.md#logic-analyser-dsview) |
| `DSView/SA-PM2528_DSView.dsc` | DSView configuration: channel names and the decoder set up for D201 pin 2 |
| `DSView/Testrom_D201.2.dsl` | Example capture: D201 pin 2 during test 2, 5 MHz |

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
| 0x500 | Tests 0 and 3 |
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
`InitIndicators` switches every lamp on N2 off and sets the keyboard columns low. The polarities differ per line, all confirmed by the original firmware:

| Port | Value | Why |
| - | - | - |
| D201 P4 | `0000` | Keyboard columns, as the original firmware writes at boot |
| D201 P6 | `1011` | HR and OFFSET light at 0, REMOTE at 1 (through the ULN2003 D203); bit 0 = keyboard row, 1 = not selected |
| D201 P7 | `1111` | AUTO, MAN, EXT, INT light at 0 |
| D202 P4, P5 | `1111` | Unit and function codes go to 74LS145 decoders; codes 10-15 light nothing |
| D202 P6 | `0000` | Vpeak marks and sign light at 1 |
| D202 P7 | `1111` | Decimal points light at 0 |

### Trigger
`InitTrigger` clears the CPU's counter, starts it on T1 and clears the lock-out; see [The trigger](#the-trigger).

## Display
Each digit is a shift register on N2. `Update7SegmentDisplay` takes the six segment codes in R2-R7: R2 = H201 (left) … R7 = H206 (right). It selects H206, H205, the pair H203/H204 and the pair H201/H202 with P2; in a pair the first byte shifted in ends up in the second digit. `Update7SegmentDigit` shifts 8 bits into a digit, bit 0 (segment a) first, through P20. A 0 lights a segment. The table holds blank and the hex digits 0-F; the patterns for 0-9 are the same as in the original firmware.

## Timing and watchdog
`Delay10msecs` waits 4000 cycles of 2.5 µs = 10 ms. One pass of the main loop takes that plus the time of the trigger check and of a step, so the watchdog (P1.5) is pulsed about every 10 ms, as in the original main loop.

## Building
The code is written for sbasm 3 (`.cr 8048`). In VS Code the default build task ("Assemble 8035 code") runs `sbasm.py` on the open file; assemble `Main.a48`. The result is `TestRom.bin` (about 1.8 KB), to be programmed into a 2716 for the D1810 socket.

---
DEQIT Testrom › **Overview** · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)
