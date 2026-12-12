# DEQIT Testrom · Manual
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; DEQIT Testrom › [Overview](README.md) · **Manual** · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)

How to use the DEQIT Testrom: preparing the meter, building the trigger button, and working the test menu. How the firmware works inside is on the [Overview](README.md) page.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What you need
- A 2716 EPROM (2 KB), programmed with `TestRom.bin` from `Firmware/DEQITTestrom` (see [Building](README.md#building)).
- A trigger button: a pushbutton and a 10 kΩ resistor (see [The trigger button](#the-trigger-button)).
- For tests 2 and 4: a signature analyser, or a logic analyser with a signature decoder (see [Signature analysis](SignatureAnalysis.md); for DSView there's a decoder, a configuration and an example capture in `Firmware/DEQITTestrom/DSView`).

## Preparing the meter
1. Switch the meter off and pull the mains plug.
2. Take the Philips EPROM 2514.5 out of socket **D1810** on the motherboard and put the testrom in its place. D1813 (2515.6) may stay: the testrom runs in 0x000-0x7FF and never selects D1813.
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

The socket is the easiest: a small plug-in board can carry the resistor and the button. See the [N20 edge connector](../N20/README.md#edge-connector) for the pin numbering.

On the motherboard the three test points sit near the CPU D1809 and the EPROM sockets: TP1006 and TP1007 next to the display connector X201, TP1013 (marked XC20 on the board) in the row of test pins under D1810.

![N1 trigger connection points](assets/Testrom_N1_TriggerPoints.png "N1 PCB: the connection points of the trigger button")

## The test menu
After switching on:

1. **Splash screen:** `≡tESt≡` for 2 s.
2. **Menu:** `t 00` (the test number, test 0 first) with all four decimal points lit. Every second one point goes out.
3. When the last point is out, the test starts.

| You do | In the menu | During a test |
| - | - | - |
| Nothing | The points count down; at 0 the test starts | The test runs, endlessly |
| Press the button | The next test (0 → 1 → 2 → 3 → 4 → 99 → 0), the countdown starts again | Back to the menu, same test, countdown starts again |

So to choose a test: press the button until its number shows, then wait 4 s. To stop a test: press once, and you're back in the menu. Every time the menu appears, the relays and indicators return to their start state (VDC, highest range, all lamps off).

One press is one trigger, however long you hold it: after a press the button has to be released for 200 ms before the next press counts. A press during the splash screen is remembered and selects the next test as soon as the menu appears.

### The tests
| Test | What you see | Page |
| - | - | - |
| 0 | `t 00`: the CPU passed its RAM and timer test; P1 runs the SA patterns. `Err  1` (RAM) or `Err  2` (timer): the CPU failed | [Test 0](Test00.md) |
| 1 | Every digit, decimal point and lamp on N2 in turn, 0.5 s each (21.5 s per round). Check by eye | [Test 1](Test01.md) |
| 2 | `t 02` stays on the display; the N2 lamps flicker with the SA patterns. Measure with the analyser | [Test 2](Test02.md) |
| 3 | `t 03`; hold a key and its number shows (`S 214` for MAN) | [Test 3](Test03.md) |
| 4 | `t 04` stays on the display; the motherboard relays click with the SA patterns. Measure with the analyser | [Test 4](Test04.md) |
| 99 | `t 99`; the CPU runs the free-run loop. Measure the address lines with the analyser (CLOCK on **ALE**) | [Test 99](Test99.md) |

## Troubleshooting
| Symptom | Check |
| - | - |
| Nothing on the display | The testrom in D1810 (notch, pins); the watchdog: without its pulses the CPU is reset over and over |
| The menu never moves to the next test | The button: **XC20** must be at 0 V released and at -5 V pressed. Is N20 out? |
| The menu jumps through the tests by itself | **XC20** floats: the pull-up is missing or not connected to 0 V |
| A test never starts | The countdown restarts on every trigger: check that **XC20** stays at 0 V when the button is released |

---
DEQIT Testrom › [Overview](README.md) · **Manual** · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md)
