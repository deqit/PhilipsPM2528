# DEQIT Testrom · Signature analysis
DEQIT Testrom › [Overview](README.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · **Signature analysis**

Signature analysis (SA) checks digital circuits with a known bit stream: the firmware writes fixed patterns to the outputs, and a signature analyser compresses what it sees on a line into four characters. When the signature at a test point matches the table on the test's page, the line works; when it doesn't, the fault lies between the CPU and that point.

Philips had a test ROM for this, but it can't be found, and its signatures can't be reproduced. The test firmware therefore uses its own scheme, designed so the signatures follow from the patterns alone. The design and the reasoning are in `reveng/SA_TESTROM.md`; `reveng/tools/sa_signatures.py` computes every signature.

> [!WARNING]
> Work in progress. This firmware is a thought process under development: nothing on these pages has been tested on the instrument yet. Code, tables and signatures may still change.

## How it works
- A **test** writes a **pattern** to a list of output ports (targets): 16 steps per round, every target once per step, in a fixed order. The rounds repeat endlessly.
- Each round starts with a short pulse on **SRUP** (P1.2), the round marker.
- The analyser counts **writes, not CPU cycles**: it clocks on PROG and only counts accesses to the device under test. Delays, code changes or other devices never change a signature.
- Every output line of a device gets its own balanced pattern (8 × 1, 8 × 0 per round), so a stuck line, an open line and a short between any two pins of the chip all show a wrong signature.

```mermaid
flowchart TD
    INIT(["TST_Test02Init / TST_Test04Init"]) --> SI["SaInit, A = the test's table<br/>T_STEP = 0, first step at once"]
    CALL(["TST_Test02Step / TST_Test04Step<br/>every main-loop pass"]) --> SS["SaStep"]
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
| START | Rising | SRUP (P1.2, test pin RUP) |
| STOP | Rising | SRUP |
| CLOCK | Falling | PROG (CPU pin 25) |
| QUAL | Low | /CS of the device under test (N2: from D212; motherboard: the D170x select) |
| GROUND | | -5 V (logic 0) |

A DreamSourceLab or sigrok logic analyser with the signature decoder works as well as a dedicated analyser.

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

> [!NOTE]
> The values are computed, and checked by running the firmware in an emulator; they haven't been measured on the instrument yet. They assume a port keeps its old value until PROG of its own write rises. If a first measurement shows otherwise, every stream shifts by one clock and the tables are recomputed.

## Files
| File | Contents |
| - | - |
| `SignatureAnalysis/SAHelpers.a48` | The engine: `SaInit`, `SaStep`, `SaWriteTarget`, `SaPulseMark` |
| `SignatureAnalysis/SAData.a48` | The SA data page (0x700-0x7FF): `SaGetByte`, the test tables, the patterns |
| `Tests/Test_02.a48`, `Tests/Test_04.a48` | Init and Step of each SA test |

---
DEQIT Testrom › [Overview](README.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 4](Test04.md) · [Test 99](Test99.md) · **Signature analysis**
