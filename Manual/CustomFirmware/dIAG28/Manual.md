# dIAG28 Testrom · Manual
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · **Manual** · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

How to use the dIAG28 Testrom: preparing the meter, building the trigger button, and working the test menu. How the firmware works inside is on the [Internals](Internals.md) page.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What you need
- Two 2716 EPROMs (2 KB each), programmed with the files from `Firmware/Custom/dIAG28` (see [Building](Internals.md#building)):

  | File | Socket | Replaces |
  | - | - | - |
  | `diag28_lo.bin` | D1810 | 2514.5 |
  | `diag28_hi.bin` | D1813 | 2515.6 |

  Instead of two EPROMs you can use a single [One ROM](../../Tools/Equipment/OneRom.md) that serves both files: put it in D1810, leave D1813 empty, and run a flying lead from **X1** on the One ROM to pin 18 (/CE) of socket D1813. `Firmware/PM2528OneromConfig.json` holds five sets: the Philips firmware, this testrom, and the three versions of the [cAL28 Testrom](../cAL28/README.md); in all five, the second file is the one selected through X1.
- A trigger button: a pushbutton and a 10 kΩ resistor, or the [risercard](../../Tools/Risercard/README.md#switch-connector-j1) with a pushbutton in a 3-pin plug (see [The trigger button](#the-trigger-button)).
- For tests 0, 2, 4, 7, 9, 10, 11 and 12 (and optionally 3): a signature analyser, or a logic analyser with a signature decoder (see [Connecting the analyser](#connecting-the-analyser); for DSView there's a decoder, a configuration and an example capture in `Data/DSView`).

## Preparing the meter
1. Switch the meter off and pull the mains plug.
2. Take both Philips EPROMs out of their sockets on the motherboard, 2514.5 from **D1810** and 2515.6 from **D1813**, and put `diag28_lo.bin` in D1810 and `diag28_hi.bin` in D1813. With a One ROM, only D1810 is filled (see [What you need](#what-you-need)). Always change both: tests 5 to 11 run from D1813, and with the Philips EPROM (or nothing) in that socket they crash.
3. Take out the ADC Control card **N20** (socket X20). It drives **XC20**, the line the trigger button uses, and with N20 in place the **SRUP** round marker of the SA tests would also start conversions.
4. Connect the trigger button (below).
5. Switch on.

## The trigger button
The testrom is operated with one button on **XC20**, the counter input T1 of the CPU, as in the Philips SA procedure. The front-panel keys are left alone, so a keyboard test can use them.

The logic runs between -5 V (logic 0) and supply zero ▽2 (0 V, logic 1). With N20 out nothing drives **XC20**, and the line has no pull-up of its own, so the button needs one:

```text
 0 V (▽2, logic 1) ──── 10 kΩ ────┐
                                    ├──── XC20 (CPU T1)
-5 V (logic 0) ───── pushbutton ───┘
```

Released, **XC20** is at 0 V; pressed, it's at -5 V. The firmware counts the falling edge, so a press is a trigger. It debounces the button itself: no capacitor needed.

### Where to connect it
Either in the empty N20 socket, or on the motherboard test points:

| Signal | N20 socket X20 | Motherboard N1 |
| - | :-: | :-: |
| 0 V (▽2, logic 1) | pin 1 | TP1007 |
| -5 V (logic 0) | pin 2 | TP1006 |
| **XC20** | pin 15 | TP1013 |

The socket is the easiest, with the [risercard](../../Tools/Risercard/README.md#switch-connector-j1) (revision 2.2) in it:

1. Put the empty riser in X20, with the jumpers **JP1**, **JP2** and **JP15** in.
2. Put the plug with the pushbutton on **J1**, the 3-pin connector on the back of the riser.

The 10 kΩ resistor is already on the riser. The plug is a 3-pin socket (2.54 mm pitch) with a link and the pushbutton:

| J1 | On the riser | In the plug |
| :-: | - | - |
| 1 | 10 kΩ to 0 V | Linked to 3 |
| 2 | -5 V | Pushbutton (normally open), to 1 and 3 |
| 3 | **XC20** | Linked to 1 |

```text
J1-1 ──┬──── pushbutton ──── J1-2
J1-3 ──┘
```

The link connects the resistor to **XC20**; without it the line has no pull-up. The plug fits either way round, because -5 V is on the middle pin. Take it off when the riser is used for anything else.

> [!WARNING]
> Don't put a loose jumper on J1: on pins 2 and 3 it connects **XC20** directly to -5 V.

Any other small plug-in board with the resistor and the button works too. See the [N20 edge connector](../../Hardware/N20/README.md#edge-connector) for the pin numbering.

On the motherboard the three test points sit near the CPU D1809 and the EPROM sockets: TP1006 and TP1007 next to the display connector X201, TP1013 (marked XC20 on the board) in the row of test pins under D1810.

![N1 trigger connection points](assets/Testrom_N1_TriggerPoints.png "N1 PCB: the connection points of the trigger button")

## The test menu
After switching on:

1. **Splash screen:** `PHILIPS 2528 dIAG28` runs in from the right, and `dIAG28` stays for 2 s. This takes about 6 s in all.
2. **Menu:** `t01` (the test number; the menu starts with test 1, and test 0 comes after 99) with all four decimal points lit. `SA` on the last two digits (`t02  SA`) means that the test gives signatures, so you can use the analyser. Every second one point goes out.
3. When the last point is out, the test starts.

![Test menu showing t01](assets/Testrom_Menu_countdown.jpg "The test menu: test 1 selected, all four decimal points lit at the start of the countdown")

| You do | In the menu | During a test |
| - | - | - |
| Nothing | The points count down; at 0 the test starts | The test runs, endlessly |
| Press the button | The next test (0 → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 99 → 0), the countdown starts again | Back to the menu, same test, countdown starts again; after test 0 the menu goes on with test 1 |

So to choose a test: press the button until its number shows, then wait 4 s. To stop a test: press once, and you're back in the menu. Test 0 is the exception: once it's stopped it's finished, and the menu shows `t01`, so without a further press test 1 follows. Every time the menu appears, the relays and indicators return to their start state (V DC, highest range, all lamps off).

One press is one trigger, however long you hold it: after a press the button has to be released for 200 ms before the next press counts. A press during the splash screen is remembered and selects the next test as soon as the menu appears.

### The tests
| Test | What you see | Page |
| - | - | - |
| 0 | `t00.0.SA` while the CPU tests its RAM and timer (only a flash), then `t00.1.SA`: the self-test passed and P1 runs the SA patterns. `E1.cc.bb` (RAM: cell and wrong bits) or `E2.  nn` (timer: round of the overflow, `--` = none): the CPU failed | [Test 0](Test00.md) |
| 1 | Every digit, decimal point and lamp on N2 in turn, 0.5 s each (21.5 s per round). Check by eye | [Test 1](Test01.md) |
| 2 | `t02  SA` stays on the display; the N2 lamps flicker with the SA patterns. Measure with the analyser | [Test 2](Test02.md) |
| 3 | `t03  SA`; hold a key and its number takes the place of `SA` (`t03.214` for MAN). Optionally measure the keys with the analyser | [Test 3](Test03.md) |
| 4 | `t04  SA` stays on the display; the motherboard relays click with the SA patterns. Measure with the analyser | [Test 4](Test04.md) |
| 5 | `t05.ABC`: three digits of bars for the watchdog, the mains sync and the ADC TEST switch. For A and B all bars lit (≡) = good; the watchdog digit fills in over the first round (several seconds); C shows `-` with the switch in normal, `=` in TEST | [Test 5](Test05.md) |
| 6 | `t06.ABC`: three digits of bars for the watchdog, key and EXT START interrupts. Press a key and short the rear EXT START BNC; the watchdog digit fills in by itself after about 9 s. All bars lit (≡) = good | [Test 6](Test06.md) |
| 7 | `t07.ABC`: loop-back through N30 with a wire link to **DA1** (A: all bars lit (≡) = good), its speed (B: top bar = fast enough) and option strap (B: bottom bar = strap to X3012), and the signal it recognised (C: 0 = **DA0**, 1-3 = **DLEN1**-**DLEN3**). Measure N30 with the analyser (CLOCK on **/WR**, TP1009) | [Test 7](Test07.md) |
| 8 | `t08.ABC`, blank until you short START DVM on the BCD socket of N34: the latch (A) and the interrupt (B), all bars lit (≡) = good, and what the original firmware would read (C: `0` or `1`) | [Test 8](Test08.md) |
| 9 | `t09.APP`: link START DVM on the BCD socket of N34 to an output, and the display shows its pin number (PP); all bars of A lit (≡) = recognised. Measure N34 with the analyser (CLOCK on **/WR**, TP1009) | [Test 9](Test09.md) |
| 10 | `t10.1.SA`: measure the receiver of N31 with the analyser (CLOCK on **/WR**, TP1009). A key goes to `t10.2.SA`, `t10.3` and `t10.4`: fixed readings, for a voltmeter on the analog output (`t10.2.SA` also for the analyser, with the signals of N31 itself) | [Test 10](Test10.md) |
| 11 | `t11.APP`: N32 tests itself, with its jumper in TEST and two links on the bus socket. A = `≡`: good, otherwise the number of the first wrong check; PP = the IEC address on the switches. A key goes to `t11. SA`: signatures (CLOCK on **/WR**, TP1009), and back | [Test 11](Test11.md) |
| 12 | `t12  SA`; the CPU runs the free-run loop. Measure the address lines with the analyser (CLOCK on **ALE**, TP1008) | [Test 12](Test12.md) |
| 99 | A demo of the 7-segment display and the LEDs in the buttons: text, a snake, a wave, a slot machine, lights, a big bang and a finale (about 28 s per round) | [Test 99](Test99.md) |

## Connecting the analyser
For the SA tests (0, 2, 3, 4, 7, 9, 10, 11 and 12) you connect a signature analyser, or a logic analyser with the **PM2528 SA** decoder (see [DSView decoders](../../Tools/DSView/SA.md)). What the signals are for is explained on the [Signature analysis](SignatureAnalysis.md#signature-analysis-in-the-pm2528) page.

### Analyser settings
| Setting | Edge | Signal |
| - | - | - |
| START | Rising | **SRUP** (P1.2, CPU pin 29, TP1004) |
| STOP | Rising | **SRUP** (TP1004) |
| CLOCK | Falling | **PROG** (CPU pin 25, TP1005) |
| QUAL | Low | /CS of the device under test (N2: from D212; motherboard: the D170x select) |
| GROUND | | -5 V (logic 0, TP1003) |

Some tests differ: tests 0, 7, 9, 10, 11 and 12 use no QUAL, tests 7, 9, 10 and 11 clock on the rising edge of **/WR** (TP1009) instead of **PROG** (see [Test 7](Test07.md#setup); part 2 of test 10 runs on the oscillator of N31, see [Test 10](Test10.md#part-2-the-counters)), and test 12 clocks on **ALE** (TP1008) (with a logic analyser on the rising edge, see [Test 12](Test12.md#setup)). The test's page gives the settings that apply.

With a logic analyser, sample at **5 MHz or more**. A **PROG** pulse is only about 1.8 µs low: at 1 MHz it's just 1–2 samples, and a pulse can fall between samples, which gives a wrong signature.

### Where to connect
**SRUP**, **PROG** and the ground are test pins on the motherboard N1, next to the CPU D1809: TP1004 (**SRUP**) and TP1005 (**PROG**) under the CPU, TP1003 (-5 V) above it, next to the CP and RESET test pins. They're marked SRUP, PROG and -5V on the board.

![N1 analyser connection points](assets/Testrom_N1_AnalyserPoints.png "N1 PCB: the connection points of the signature analyser")

QUAL goes to /CS (pin 6) of the expander under test, DATA to the pin you're measuring (see the test's page). On the motherboard N1 the /CS of D1701, D1702 and D1703 comes from D1803 (pins 12, 11 and 10); the dashed lines show which pin feeds which expander:

![N1 /CS lines](assets/Testrom_N1_CSLines.png "N1 PCB: the /CS lines of D1701-D1703 (QUAL)")

On the display unit N2 the /CS of D201 and D202 comes from D212 (pins 4 and 5): see [Test 2](Test02.md#what-to-expect).

## Troubleshooting
| Symptom | Check |
| - | - |
| Nothing on the display | `diag28_lo.bin` in D1810 (notch, pins), the clock and **/RESET**. The watchdog isn't the cause: it only raises an interrupt, and the testrom doesn't enable interrupts |
| The menu never moves to the next test | The button: **XC20** must be at 0 V released and at -5 V pressed. Is N20 out? |
| The menu jumps through the tests by itself | **XC20** floats: the pull-up is missing or not connected to 0 V |
| Tests 0-4 work, but the meter hangs or behaves oddly when one of the tests 5 to 11 starts | `diag28_hi.bin` in D1813: missing, the wrong file, or the Philips EPROM still in place. With a One ROM: the flying lead from X1 to pin 18 of D1813 |
| A test never starts | The countdown restarts on every trigger: check that **XC20** stays at 0 V when the button is released |

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · **Manual** · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
