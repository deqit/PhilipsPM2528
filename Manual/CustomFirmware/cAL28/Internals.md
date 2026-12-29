# cAL28 Testrom · Internals
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [dIAG28 Testrom](../dIAG28/README.md) · [**cAL28 Testrom**](README.md)<br>
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · **Internals**
<!-- /menu -->

How the cAL28 Testrom works inside. The source is in the folder `Firmware/Custom/cAL28` of this repository. How to use the testrom is in the [Manual](Manual.md).

## Three versions
cAL28-1, cAL28-2 and cAL28-3 are built from the same folder. `Main1.a48`, `Main2.a48` and `Main3.a48` only say which cards are in the menu and which files go where; everything outside the folder `Tests`, and most of `Tests/Shared`, is shared. So after a change in a shared file, build all three.

Every test has its own folder in `Tests`, with `Test_Nxx.a48` as the main file: the description, the constants, Init and Step. A step with its own code has its own file, such as `Test_N21_Step5.a48`; steps that only differ in a table share one file. `Tests/Shared` holds the code for all tests. The place in the ROM is the order of the includes in the main file.

| | cAL28-1 | cAL28-2 | cAL28-3 |
| - | - | - | - |
| Main file | `Main1.a48` | `Main2.a48` | `Main3.a48` |
| Tests | N20, N21, N22, N23 | N24, N25, N1 | Relay test |
| Choice of the test | `Tests/Shared/Dispatch1.a48`, `Tests/Shared/Dispatch1_High.a48` | `Tests/Shared/Dispatch2.a48`, `Tests/Shared/Dispatch2_High.a48` | `Tests/Shared/Dispatch3.a48` |

| Shared file | Contents |
| - | - |
| `Start.a48` | Vectors, start and main loop |
| `Menu.a48`, `Keyboard.a48` | Menu and keys |
| `Constants.a48` | RAM map and constants |
| `HelperRoutines.a48` | Sign lamps and arrows, INT lamp; includes the delay, the watchdog pulse and the decimal points from `_common` |
| `Adc.a48`, `Arithmetic.a48` | Conversions, 16-bit arithmetic |
| `Tests/Shared/ResultStart.a48`, `Tests/Shared/Result.a48` | Three digits and a sign on the display, or `---` with an arrow |
| `Tests/Shared/ConvertOrLeave.a48` | A conversion that a key can break off, for tests N20 and N21 |
| `Bridge.a48` | Calls from bank 1 to routines in bank 0 |
| `Tests/Shared/StopKey.a48`, `Tests/Shared/StopResume.a48` | The INT key: stop and start the conversions |
| `Tests/Shared/StepKeys.a48` | UP and DOWN in a test with steps, its waiting time, and its function LED |
| `Tests/Shared/PairTask.a48`, `Tests/Shared/Pair.a48`, `Tests/Shared/PairMaths.a48` | Measuring in pairs: measuring zero, then the input |
| `Tests/Shared/Ratio.a48` | The ratio of two voltages that should be 10 : 1, for tests N22 and N25 |

The folder `Firmware/Custom/_common` holds the code that the cAL28 Testrom shares with the [dIAG28 Testrom](../dIAG28/README.md):

| File | Contents |
| - | - |
| `Init.a48` | Start state of port P1, the relays and the lamps |
| `Display.a48` | The 7-segment table and the six digits |
| `Delay.a48`, `Watchdog.a48`, `Points.a48` | 10 ms delay, watchdog pulse, decimal points |
| `Number.a48` | A number as two digits: the card number |
| `Segments.a48` | The 7-segment codes (`SEG_*`) |
| `Splashscreen.a48`, `SplashText.a48` | The splash screen and its text. The name of the testrom comes from `SPLASH_1` to `SPLASH_6`: the first five are in `Constants.a48`, the last one is in the main file |

`MainsSync.a48` and `Tests/Shared/ConvertOrLeave.a48` are only used by tests N20 and N21, so they are only in cAL28-1. `Tests/Shared/AcRelays.a48` sets the relays for V AC and V DC+AC, and is only in cAL28-2, like `Tests/Shared/OffsetKey.a48`, the key OFFSET of test N24.

## Program flow
```mermaid
flowchart TD
    RESET(["Reset at 0x000"]) --> PORTS["InitPortP1<br/>P1: SRUP, HSM, watchdog low"]
    PORTS --> REL["InitRelays<br/>V DC, highest range"]
    REL --> IND["InitIndicators<br/>all LEDs off, keyboard columns low"]
    IND --> KEYS["InitKeys<br/>no key down"]
    KEYS --> CLK["ENT0 CLK<br/>2 MHz ADC clock on T0"]
    CLK --> SPL["Splashscreen<br/>text, then cAL281, cAL282 or cAL283 for 2 s"]
    SPL --> MENU["MenuEnter<br/>first card"]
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

The routines in `_common` are described on the [Internals](../dIAG28/Internals.md) page of the dIAG28 Testrom.

## Keys
`KeyScan` reads two columns of the [keyboard](../../Hardware/N2/Operation.md#the-keyboard): P60 (OFFSET, UP, DOWN and AUTO) and P43 (INT and HR, in cAL28-3 also MAN). `KeyTask` turns that into at most one event per pass, in `K_EVENT`:

| Event | When |
| - | - |
| `KEY_OFFSET`, `KEY_UP`, `KEY_DOWN`, `KEY_AUTO`, `KEY_INT`, `KEY_HR`, `KEY_MAN` | The key was just pressed. Two equal scans in a row count, which takes care of the bounce |
| The same with `KEY_LONG` | The key has been down for `KEY_LONG_TICKS` passes (1 s). Once per press |

The press that starts a test can't become a long press: `MenuTask` clears the hold counter. So if you hold AUTO a little too long in the menu, you don't fall back into it.

`KeyDeselect`, the end of every scan, also writes the lamp in the HR key (D201 P63) from `A_MODE`, so the lamp always shows the real mode. The scan only changes P60 and P63 of port P6 (`ANLD`, `ORLD`), so the lamp in the OFFSET key (P61) stays as `OffsetKey` set it.

`IntLamp` (`HelperRoutines.a48`) follows right after that and writes the lamp in the INT key (D201 P70). It is on during every step that measures by itself: always when a test runs, except in step 1 of tests N22, N24 and N25, and while the conversions are stopped.

`StopKey` (`Tests/Shared/StopKey.a48`) handles the INT key for all tests, except the relay test: that one has its own use for the key, so `StopKey` is not in cAL28-3. `MenuTask` calls it on every pass, before the step of the test. While `K_STOP` is 1, `MenuTask` only calls the test when there is a key event. A test never converts while a key is down, so nothing is measured, and the tests need no code of their own for it. At the start, `StopResume` (`Tests/Shared/StopResume.a48`) drops the unfinished average, and puts the relays and the input back for the first conversion of a new one.

`WriteFunction` writes the function LED (D202 P5) and the unit lamp (D202 P4) in one go, from a `LAMP_*` value in `Constants.a48`. A test calls it when a step starts; `InitIndicators` switches both off when the menu appears.

## Conversions
`Adc.a48` is the basis for all tests that use the ADC.

| Routine | What it does |
| - | - |
| `AdcSelect` | Connects an input of the multiplexer D1101 to the ADC |
| `AdcSrup`, `AdcSaz` | The **SRUP** and **SAZ** pulses, 5 µs as in the original firmware |
| `AdcToggleHsm` | High Speed Mode (HSM) on or off, in `A_MODE` |
| `AdcConvert` | One complete conversion, see below |
| `AdcCounterPair` | Reads two digits of the counter D1806 |
| `AdcDeviation` | The count minus its nominal value (200 000, or 40 000 with HSM), as a signed 16-bit number |

`AdcConvert` starts the conversion, counts the **XC20** pulses on T1 and waits for **AZ**. The wait loop takes exactly 400 cycles per round, 1 ms, so the number of rounds is the duration of the conversion. After 255 ms it gives up. The count is the number of **XC20** pulses × 20 000 plus the counter, as in the [original firmware](../../PhilipsFirmware/Measure.md#convert), but without its correction for HSM.

A conversion takes up to 200 ms, too long to leave the keys alone. So the wait loop also looks at the keyboard rows once per ms, with both columns low. When a key is down, it breaks off the conversion with **SAZ**, and the main loop handles the key. No conversion starts while a key is down.

| Result | Contents |
| - | - |
| `A_FLAGS` | `ADC_STARTED` (**AZ** went low), `ADC_READY` (**AZ** came back), `ADC_POL` (**POL**), `ADC_KEY` (broken off by a key) |
| `A_MS` | The duration in ms |
| `A_READ` | The count, six BCD digits |

## Tests
`TestInit` and `TestStep` (`Tests/Shared/Dispatch1.a48` or `Tests/Shared/Dispatch2.a48`) pick the routines of the test by card number (`T_NUMBER`: 20 = N20, 1 = N1). A test shows its four digits with `ShowTest`: 7-segment codes in R4 to R7. R4 is the step, which gets a decimal point behind it unless it is blank.

Test N20 (`Tests/Test_N20/Test_N20.a48`) divides a step into phases, one per conversion. `T20Step` waits 20 passes (200 ms of auto-zero), runs one phase and shows the bars. The jump table `T20Table` picks the phase:

| Step | Phase | Routine | Checks |
| - | - | - | - |
| 1 | 0 | `T20Break` | Starts a conversion and breaks it off after 6.6 ms: **SRUP** and **SAZ** |
| 1 | 1 | `T20AfterBreak` | A conversion with the counter above 10 000: does it end, and is the time right |
| 1 | 2 | `T20Normal` | A conversion with the counter near 0: the time, and no **XC20** during ramp-up |
| 2 | 0 | `T20Count` | A conversion of the reference: count, time and polarity. `WriteSign` sets the sign lamp |
| 2 | 1 | `T20Still` | 200 ms later: does the counter still have the same value |

After its last phase, a step switches HSM with `AdcToggleHsm` and does its phases again in the other mode. `T20ModeDigit` picks the digit that goes with the mode: B without HSM, C with HSM.

After a key press the step always goes on at phase 0, because phase 1 needs the counter as phase 0 left it.

Step 4, the scope loop (`Tests/Test_N20/Test_N20_Step4.a48`, in bank 1), has no phases and no checks: `T20Step` calls `T20Scope` after the keys UP and DOWN. It waits 8 passes, starts a conversion on the mains pulse on D7 (`MainsSync`) and shows its duration. The 8 passes end a few ms before the mains pulse, so a conversion that is a few ms shorter doesn't change the period. Bit 0 of `S_PHASE` tells which input is selected. Step 3 is reserved, so UP and DOWN go through steps 1, 2 and 4: one bit each, which a rotate moves.

Test N21 (`Tests/Test_N21/Test_N21.a48`) does one conversion per pass, and works with the deviations of `AdcDeviation`: d1 without HSM, d2 with HSM. A fixed error e is the same in both, while the part that depends on the references is five times as large in d1:

| Step | Per conversion or pair | Result |
| - | - | - |
| 1 | Keeps the highest and the lowest d1 (d2 with HSM on) | The difference, after 16 conversions |
| 2 | Adds 5 × d2 - d1, which is 4 × e | The sum / 64, after 16 pairs |
| 3 | Adds d1 - d2, where e drops out | The sum × 5 / 16, after 4 pairs |
| 4 | d1 (d2 with HSM on) | d1 / 10, after every conversion |

The sums are 16 bits. A pair that would make them overflow isn't added: the display then shows `---` with ▲ or ▼, and the step starts again. The 16-bit routines are in `Arithmetic.a48`; the numbers are in R7:R6. After a key press the pair starts again, and the sum so far is kept.

`WriteSign` writes the sign lamps and the arrows (the Vpeak marks) together: they share port P6 of D202, so switching one on switches the others off. `ResultOver` shows `---` with ▲ or ▼, `ResultFail` shows it without an arrow, and `ResultDigits` goes to ▲ or ▼ by itself for a value of 1000 or more.

`MainsSync` (`MainsSync.a48`) lets every conversion of test N21 start on a mains pulse of the status port D1814, as the [original firmware](../../PhilipsFirmware/Measure.md#mains-sync) does for its normal conversions. Step 1 always uses the pulse on D7. Steps 2 and 3 use D7 and D6 in turn, pair by pair: they are half a period apart, so an error by hum averages out. Without pulses it goes on after 26 ms.

Step 5 (`Tests/Test_N21/Test_N21_Step5.a48`, in bank 1) has its own timing: `T21Step` calls `T21Recovery` before it looks at the keys and the waiting time. `S_PHASE` counts the four quarters of the pause (0 to 3), then comes the rested conversion (4) and the row of nine (5). `S_DEV` keeps the rested value. The pause goes on while a key is down. In the row a key makes auto-zero longer, so the row then starts again, with the same rested value. Every conversion starts on the pulse on D7.

Test N22 (`Tests/Test_N22/Test_N22.a48`) is in bank 1. It measures in pairs with HSM: measuring zero, then the output of N22. Bit 0 of `S_PHASE` tells which of the two is next, bit 1 whether N22 is at ×10 or ×1.

| Step | Per pair | Result |
| - | - | - |
| 1 | - | - |
| 2 | Adds the difference, with its sign | The sum × 5 / 8 in µV, after 8 pairs |
| 3 | Adds the difference without its sign: 8 pairs at ×10, then 8 at ×1 | P = sum at ×10 / 16, Q = 10 × sum at ×1 / 16. The digits of (P - Q) / Q, or of P / Q when that is 10 % or more |

`RatioDigit` works out one decimal digit at a time: it adds the remainder ten times and counts how often Q fits. `T22Gain` sets the relays and gives N22 one second to settle.

Tests N23, N24, N25 and N1 share their measuring routines. `PairTask` measures zero and then the input in `S_INPUT`, both with HSM, and `PairAdd` adds the difference without its sign. In HSM, 1 V is 20 000 clock pulses. `S_SCALE` sets what the result means, after 8 pairs:

| `S_SCALE` | Used in | Per pair | Result |
| - | - | - | - |
| `SCALE_1V` | N23 steps 1 to 4, N24 steps 2 and 3, N25 steps 2 and 3, N1 (all but steps 2 and 3) | The difference minus 20 000 | The sum / 16 in 0.01 % |
| `SCALE_HALF` | N24 step 4 | 2 × the difference minus 20 000 | The sum / 16 in 0.01 % |
| `SCALE_TENTH` | N24 step 5, N25 step 4, N1 step 2 | 10 × the difference minus 20 000 | The sum / 16 in 0.01 % |
| `SCALE_MV` | N23 step 5 | The difference | The sum / 160 in mV |
| `SCALE_SUM` | N25 step 5 | The difference | None: the test itself takes the sum |

Test N23 (`Tests/Test_N23/Test_N23.a48`) sets the relays from a table, one byte per step, and measures the 0 socket (Y1).

Test N24 (`Tests/Test_N24/Test_N24.a48`) does the same for the AC ranges, and measures the output of N25 (Y3). It switches K2201 and K2202 off 10 ms before it closes K1609, because K1609 would short the output of N22 at gain ×1. Step 6 reads **/CFI** (D1703 P43) on every pass and clears the latch with **SAZ**.

Test N25 (`Tests/Test_N25/Test_N25.a48`) works the same way. In step 5, `T25_HALF` tells whether K2501 is open (0) or closed (1). After each half `T25Half` switches the relay, and after the second half `RatioShow` works out the ratio, as in step 3 of test N22.

Step 6 (`Tests/Test_N25/Test_N25_Step6.a48`) doesn't measure in pairs. `T25Off` opens K1401 for a second; `T25Response` closes it, waits 50 ms (`T25_DELAY`) and does the first conversion. The second one follows after another second. `T25Part` (`Tests/Test_N25/Test_N25_Step6_Result.a48`) divides the two with `RatioDigit`.

Test N1 (`Tests/Test_N01/Test_N01.a48`) is mostly a table with the relay settings of its ten steps (`T01Relays`). K1609 ties the 0 socket to measuring zero, while K2201 and K2202 connect it to the output of N22: together they would short N22. So each step opens K1609 first and closes it last, with 10 ms in between.

Step 3 of test N1 (`Tests/Test_N01/Test_N01_Step3.a48`) has its own measuring routine, because 30 mV is only 600 clock pulses in HSM. It takes 8 conversions without HSM of the zero of N22 (line `T01_ZERO` of the table) and 8 of the range; `T01_HALF` tells which half it is. The difference minus 24 000 is the deviation, and × 5 / 12 makes that 0.01 %.

### Relay test
The [relay test](TestRelays.md) (`Tests/Test_Relays`) is the only test in cAL28-3, mostly in bank 0. `MENU_REL` in the main file makes the menu show just this one. The first part doesn't use the ADC. Its number in `T_NUMBER` is 2 (`TEST_REL`).

- `RelayTable.a48` has three bytes per relay: the number in two parts, and one byte with the expander, the port and the value that switches it on.
- `RelOff` writes all relay ports with every relay off, `RelAdd` switches one relay on and leaves the others as they are, `RelOn` does that for the relay on the display. `RelStep` always calls `RelOff` before it goes to another relay.
- A run has four phases of 50 passes per relay: off, on, off, on.
- `K_STOP` holds `REL_RUN`, `REL_OFF` or `REL_ON`. `IntLamp` writes it to the lamps, so INT and MAN follow by themselves.
- A press on AUTO switches the relay off at once, before the long press leads to the menu. `MenuEnter` closes K2201 and K2202, and those must not be closed together with K1609.

The second part (OFFSET) lets the meter measure. `M_MODE` = 1 means that `RelStep` hands over to `MeasStep`.

- `MeasureTable_High.a48` has six bytes per relay: its place in `RelTable`, the path, and the lowest and highest good voltage in mV (BCD). `M_INVERSE` marks a relay that must make the voltage wrong, `M_SLOW` a path through N25.
- `MeasurePaths.a48` has the paths: a list of relays, and the ADC input at the end. K1305 has its own entry after the last line of `RelTable`, because it shares the line of K1304.
- `MeasPath` closes the whole path except the relay itself, `RelOn` adds that one. So only the relay under test switches between the two measurements.
- After 1 s, or 2.5 s with N25 in the path, `MeasConvert` converts with HSM, until two conversions in a row are good, or sixteen have been done. `MeasTimes5` turns the counts into mV.
- The parts are spread over the free space, in the order of `Main3.a48`. `RelAddHigh`, `MeasTimes5` and the table of limits are in bank 1.

## Memory
### Internal RAM
| Address | Name | Contents |
| - | - | - |
| 0x1F | `K_STOP` | Conversions stopped with the INT key |
| 0x20 | `T_NUMBER` | Card in the menu, or of the running test |
| 0x21 | `T_STATE` | State of `MenuTask` |
| 0x22-0x25 | `K_RAW`, `K_DOWN`, `K_HOLD`, `K_EVENT` | Keys: last scan, debounced, passes until the long press, event |
| 0x26-0x2A | `A_FLAGS`, `A_MS`, `A_READ` | Result of the last conversion |
| 0x2B | `A_MODE` | HSM on or off |
| 0x2C-0x3E | `T_STATUS00` to `T_STATUS18` | Status cells: the data of the running test |
| 0x3F | `S_RELATIVE` | Measuring in pairs: show the deviation from a stored result |

Register bank 1 (0x18-0x1F) is only used by the splash screen, so 7 bytes are free for the tests; the last one, 0x1F, is `K_STOP`. The stack (0x08-0x17) is never more than 7 levels deep; there's room for 8.

Only one test runs at a time, so all tests share the status cells, as in the [dIAG28 Testrom](../dIAG28/Internals.md). Each test gives them its own meaning, and sets them when it starts:

| Cell | Test N20 | Test N21 | Test N22 | Tests N23, N24, N25 and N1 |
| - | - | - | - | - |
| 00-02 | Step, phase, wait | Step, phase, wait | Step, phase, wait | Step, phase, wait |
| 03 | Digit A | Number done | Number done | Number done |
| 04-05 | Digits B and C | Sum (step 1: highest) | Sum | Sum |
| 06 | - | - | Sum, third byte | Sum, third byte |
| 07-08 | - | Last deviation | Measuring zero | Measuring zero (N24 step 6: time left for the mark) |
| 09-10 | - | Step 1: lowest | Step 3: first half of the ratio | The last sum, or the stored one; N25 step 5: first half of the ratio; N25 step 6: first conversion (N24 step 6: the digit) |
| 11-15 | - | No result yet, three digits, sign | The same | The same |
| 16-17 | - | - | - | ADC input, scale |
| 18 | - | - | - | N25 step 5 and N1 step 3: which half |

The code uses readable names for the cells, such as `S_SUM` for 04 and 05. Names that more than one test uses are in `Constants.a48`; the others, such as `T20_DIGITA` and `T25_HALF`, are in the file of the test.

### Program memory
| Address | cAL28-1 | cAL28-2 | cAL28-3 |
| - | - | - | - |
| 0x000 | Reset, boot, main loop, initialisation, delays, 16-bit arithmetic, step 4 of test N21 | The same, without test N21 | The same, without test N21; setting a path |
| 0x100 | Keys, choice of the test, mains sync, splash screen | Keys, choice of the test | Keys, choice of the test, comparing a voltage |
| 0x200 | 7-segment table, display, menu, text of the splash screen | 7-segment table, display, menu | 7-segment table, display, menu |
| 0x300 | Conversions, start of a result | The same | Conversions, sum of a pair of digits |
| 0x400 | Test N20 | Result on the display, splash screen and its text | Splash screen and its text; relay test: voltage on the display, start of a measurement |
| 0x500 | Test N20 | Free | Relay test: listening |
| 0x600 | Test N21 | Free | Tables of the relays and the paths |
| 0x700 | Test N21, result on the display | Free | Relay test: measuring |
| 0x800 | Bank 1: choice of the test, calls to bank 0, test N22 | Bank 1: choice of the test, calls to bank 0, ratio | Bank 1: table of the limits |
| 0x900 | Test N22, the INT key | Reading and arithmetic | Switching one relay on, counts to mV |
| 0xA00 | Test N22, ratio | Measuring in pairs: sum and result | Free |
| 0xB00 | Reading and arithmetic | Measuring in pairs: conversions; step keys; the key OFFSET; result of step 6 of test N25 | Free |
| 0xC00 | Measuring in pairs: sum and result | Test N24, AC relays, start after a stop | Free |
| 0xD00 | Measuring in pairs: conversions; step keys | Test N25 | Free |
| 0xE00 | Test N23, step 5 of test N21 | Step 3 of test N1 | Free |
| 0xF00 | Step 4 of test N20 | Test N1, the INT key | Free |

Each block starts on a new page of 256 bytes, because the conditional jumps of the 8048 can't leave their page. How calls between the two banks work is described for the [dIAG28 Testrom](../dIAG28/Internals.md#two-rom-banks).

## Building
The code is written for sbasm 3 (`.cr 8048`). Open the folder `Firmware/Custom` in VS Code: the default build task ("Assemble all") builds the three versions and the dIAG28 Testrom, and there is a separate task for each one. Each one gives two files of exactly 2 KB, next to the source:

| Source | Socket D1810 | Socket D1813 |
| - | - | - |
| `Main1.a48` | `cal28-1_lo.bin` | `cal28-1_hi.bin` |
| `Main2.a48` | `cal28-2_lo.bin` | `cal28-2_hi.bin` |
| `Main3.a48` | `cal28-3_lo.bin` | `cal28-3_hi.bin` |

The two files of a version belong together: always program both from the same build. After a change in `Firmware/Custom/_common`, build the dIAG28 Testrom again as well.

---
<!-- menu: made by a script, do not edit -->
**cAL28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test N20](TestN20.md) · [Test N21](TestN21.md) · [Test N22](TestN22.md) · [Test N23](TestN23.md) · [Test N24](TestN24.md) · [Test N25](TestN25.md) · [Test N1](TestN01.md) · [Relay test](TestRelays.md) · **Internals**
<!-- /menu -->
