# DEQIT Testrom · Signature analysis
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; DEQIT Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · **Signature analysis**

Signature analysis (SA) checks digital circuits with a known bit stream: the firmware writes fixed patterns to the outputs, and a signature analyser compresses what it sees on a line into four characters. When the signature at a test point matches the table on the test's page, the line works; when it doesn't, the fault lies between the CPU and that point.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

Philips had a test ROM for this, but it can't be found, and its signatures can't be reproduced. The test firmware therefore uses its own scheme, designed so the signatures follow from the patterns alone and can all be computed in advance.

## How it works
- A **test** writes a **pattern** to a list of output ports (targets): 16 steps per round, every target once per step, in a fixed order. The rounds repeat endlessly.
- Each round starts with a short pulse on **SRUP** (P1.2), the round marker.
- The analyser counts **writes, not CPU cycles**: it clocks on **PROG** and only counts accesses to the device under test. Delays, code changes or other devices never change a signature.
- Every output line of a device gets its own balanced pattern (8 × 1, 8 × 0 per round), so a stuck line, an open line and a short between any two pins of the chip all show a wrong signature.

```mermaid
flowchart TD
    INIT(["TST_Test02Init"]) --> SI["SaInit, A = the test's table<br/>T_STEP = 0, first step at once"]
    CALL(["TST_Test02Step<br/>every main-loop pass"]) --> SS["SaStep"]
    SS --> DUE{"TestDue:<br/>step due?"}
    DUE -- "no" --> RET(["Return"])
    DUE -- "yes" --> M{"Step 0?"}
    M -- "yes" --> MARK["SaPulseMark<br/>SRUP pulse: start of the round"]
    M -- "no" --> TGT
    MARK --> TGT["SaWriteTarget<br/>for every target, in table order"]
    TGT --> NEXT["T_STEP + 1, 15 → 0<br/>reload T_TICKS with the step delay"]
    NEXT --> RET
```

## Tests
| Test | Philips test | Devices | Step delay | One round |
| - | - | - | - | - |
| [2](Test02.md) | 2: display/keyboard LEDs | N2 D201 (P4, P6, P7), N2 D202 (P4-P7) | 5 passes (about 50 ms) | 0.84 s |
| [4](Test04.md) | 4: analog control | D1701 (P4-P7), D1702 (P4-P7), D1703 (P5-P7) | 2 passes (about 20 ms) | 0.37 s |

The test numbers follow the Philips SA manual, so a test checks the same part of the instrument as the Philips test with that number. The patterns and signatures are our own. The expected signatures are on each test's page. Input ports aren't written: D201 P5 (keyboard rows) and D1703 P4 (status inputs).

## Analyser settings
| Setting | Edge | Signal |
| - | - | - |
| START | Rising | **SRUP** (P1.2, CPU pin 29, TP1004) |
| STOP | Rising | **SRUP** (TP1004) |
| CLOCK | Falling | **PROG** (CPU pin 25, TP1005) |
| QUAL | Low | /CS of the device under test (N2: from D212; motherboard: the D170x select) |
| GROUND | | -5 V (logic 0, TP1003) |

With a logic analyser, sample at **5 MHz or more**. A **PROG** pulse is only about 1.8 µs low: at 1 MHz it's just 1–2 samples, and a pulse can fall between samples, which gives a wrong signature.

### Where to connect
**SRUP**, **PROG** and the ground are test pins on the motherboard N1, next to the CPU D1809: TP1004 (**SRUP**) and TP1005 (**PROG**) under the CPU, TP1003 (-5 V) above it, next to the CP and RESET test pins. They're marked SRUP, PROG and -5V on the board.

![N1 analyser connection points](assets/Testrom_N1_AnalyserPoints.png "N1 PCB: the connection points of the signature analyser")

QUAL goes to /CS (pin 6) of the expander under test, DATA to the pin you're measuring (see the test's page). On the motherboard N1 the /CS of D1701, D1702 and D1703 comes from D1803 (pins 12, 11 and 10); the dashed lines show which pin feeds which expander:

![N1 /CS lines](assets/Testrom_N1_CSLines.png "N1 PCB: the /CS lines of D1701-D1703 (QUAL)")

On the display unit N2 the /CS of D201 and D202 comes from D212 (pins 4 and 5): see [Test 2](Test02.md#what-to-expect).

### Logic analyser (DSView)
A DreamSourceLab logic analyser works as well as a dedicated analyser, with our modified signature decoder **SA PM2528** in `Firmware/DEQITTestrom/DSView/sa_pm2528`. The standard decoder has no QUAL input, and it only looks at START and STOP on clock edges, so it misses the short **SRUP** pulse. The modified one adds an optional QUAL channel (active level selectable, low by default) and latches the START/STOP edges. STOP is optional too: connect **SRUP** to START only, and it's used for both. It's called **SA PM2528** in DSView, so it sits next to the original Signature decoder. To install it, copy the folder `sa_pm2528` into DSView's `decoders` folder and restart DSView.

With START and STOP on the same signal, a dedicated analyser such as the HP 5004A closes the window on one **SRUP** edge and opens a new one on the next: you get a signature every second round. The **SA PM2528** decoder closes the window and opens the next one on the same edge, so it gives a signature every round.

To help with debugging, the decoder shows the number of counted clocks next to each signature, e.g. `54H9 (48 clocks)`: D201 should give 48, D202 64. A Warnings row marks a signature that differs from the one in the previous window ("Unstable"), which points to a bad probe contact or sampling rather than a fault, warns once when a CLOCK pulse is shorter than 3 samples (sample rate too low), and shows "Logic 0" or "Logic 1" when the signature is `0000` or the logic-1 value for the counted clocks (48: `59A4`, 64: `A70F`): a stuck line, or the probe on ground or the logic-1 reference.

`Firmware/DEQITTestrom/DSView` also holds a ready configuration and an example capture:
- `SA-PM2528_DSView.dsc`: open it with *File › Load Configuration*. It names the channels (0 **SRUP**, 1 **PROG**, 2 /CS, 4 DATA), sets 5 MHz and adds the SA PM2528 decoder with START = **SRUP**, CLOCK = **PROG**, QUAL = /CS and DATA.
- `Testrom_D201.2.dsl`: a capture of D201 pin 2 (P40) during test 2, with /CS on D201 pin 6. Open it with *File › Open*; it decodes to `54H9 (48 clocks)` every round.

![DSView: SA PM2528 on D201 pin 2](assets/Testrom_D201.2_screenshot.png)

## Patterns
In step i (bits b0-b3) every port gets the value below. All 16 lines differ; P4 is the plain step counter.

| Port | Bit 3 | Bit 2 | Bit 1 | Bit 0 | Values, steps 0-15 |
| - | - | - | - | - | - |
| P4 | b3 | b2 | b1 | b0 | `0 1 2 3 4 5 6 7 8 9 A B C D E F` |
| P5 | b0⊕b3 | b2⊕b3 | b1⊕b2 | b0⊕b1 | `0 9 3 A 6 F 5 C C 5 F 6 A 3 9 0` |
| P6 | b1⊕b2⊕b3 | b0⊕b1⊕b2 | b1⊕b3 | b0⊕b2 | `0 5 E B D 8 3 6 A F 4 1 7 2 9 C` |
| P7 | b3⊕(b0·b1) | b0⊕b1⊕b2⊕b3 | b0⊕b2⊕b3 | b0⊕b1⊕b3 | `0 7 5 A 6 1 3 C F 8 A 5 9 E C 3` |

## Data format
Tests and patterns are pure data in `SignatureAnalysis/SAData.a48`, the SA data page, so a new test or device needs table entries, not code.

| Item | Layout |
| - | - |
| Pattern | 16 bytes, one per step; 8 lines per byte. A 4-bit port takes the low nibble, or the high nibble with flag `SA_F_HIGH` |
| Test | Header: step delay (main-loop passes of 10 ms), number of targets; then the targets in write order |
| Target | 5 bytes: kind \| flags, address, pattern, mask, fixed. For an 8243: address = device select \| port. Lines outside the mask get the fixed value instead of the pattern |
| Test entry | `TST_Test02Init` (in `Tests/Test_02.a48`) passes `SaTest02` to `SaInit`; `TST_Test02Step` calls `SaStep` |

Target kinds for MOVX writes (option bus), P1 bits and the display digits are reserved; the engine skips them until they are implemented.

## Reading a signature
Signatures are given at the 8243 pins. Behind an inverting stage (the ULN2003s D1704 and D203) the signature is the pin value XOR the logic-1 value: the test pages give it in the **Inverted** column. A line stuck at 0 reads `0000`, a line stuck at 1 reads the logic-1 value.

## Files
| File | Contents |
| - | - |
| `SignatureAnalysis/SAHelpers.a48` | The engine: `SaInit`, `SaStep`, `SaWriteTarget`, `SaPulseMark` |
| `SignatureAnalysis/SAData.a48` | The SA data page (0x700-0x7FF): `SaGetByte`, the test tables, the patterns |
| `Tests/Test_02.a48` | Init and Step of SA test 2 |
| `Tests/Test_04.a48` | Init and Step of SA test 4 |
| `DSView/sa_pm2528/` | The SA PM2528 decoder for DSView |
| `DSView/SA-PM2528_DSView.dsc` | DSView configuration for test 2 |
| `DSView/Testrom_D201.2.dsl` | Example capture, D201 pin 2 |

---
DEQIT Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · **Signature analysis**
