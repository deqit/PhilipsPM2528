# dIAG28 Testrom · Signature analysis
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · **Signature analysis** · [Internals](Internals.md)
<!-- /menu -->

Signature analysis (SA) checks digital circuits with a known bit stream: the firmware writes fixed patterns to the outputs, and a signature analyser compresses what it sees on a line into four characters. When the signature at a test point matches the table on the test's page, the line works; when it doesn't, the fault lies between the CPU and that point. The method was developed by Hewlett-Packard in the 1970s; its background is described on [TekWiki](https://w140.com/tekwiki/wiki/Signature_analysis).

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

Philips had a test ROM for this, but it can't be found, and a printed signature alone doesn't tell which data was sent. The testrom therefore uses its own scheme, designed so the signatures follow from the patterns alone and can all be computed in advance. Only for tests 9 and 10 could the original data be derived: they give the Philips signatures (see [test 9](Test09.md#the-philips-data) and [test 10](Test10.md#the-philips-data)).

## Signature analysis in the PM2528
A signature analyser needs four signals: START and STOP mark the measuring window, CLOCK tells it when to sample DATA, and an optional QUAL lets it count only the clocks that belong to the device under test. The PM2528 has what this needs:

| Analyser input | Signal | Why |
| - | - | - |
| START, STOP | **SRUP** (CPU P1.2) | A CPU output that the testrom pulses once per round. In normal use it starts a conversion on N20, which is why N20 has to come out |
| CLOCK | **PROG** (CPU pin 25) | The strobe of every write to an 8243 expander: the data on the expander pins changes on it |
| QUAL | /CS of the expander under test | Low only while the CPU talks to that expander, so writes to the other expanders aren't counted |
| DATA | The pin you measure | An expander output, or any point behind it: a driver, a connector pin, a relay coil |

Five tests use another CLOCK, all without QUAL: tests 7, 9, 10 and 11 clock on **/WR** (TP1009), because N30 sits on the CPU bus and not behind an expander, and test 12 on **ALE** (TP1008).

**SRUP**, **PROG** and -5 V (logic 0, the analyser's ground) are on test pins of the motherboard N1, marked SRUP, PROG and -5V. How to connect the analyser is in the [Manual](Manual.md#connecting-the-analyser).

## How the testrom does it
- A **test** writes a **pattern** to a list of output ports (targets): 16 steps per round, every target once per step, in a fixed order. The rounds repeat endlessly.
- Each round starts with a short pulse on **SRUP** (P1.2), the round marker. Its rising edge is both START and STOP, so one window covers exactly one round.
- The analyser counts **writes, not CPU cycles**: it clocks on **PROG** (tests 7, 9, 10 and 11: on **/WR**) and only counts accesses to the device under test. Delays, code changes or other devices never change a signature.
- Every output line of a device gets its own balanced pattern (8 × 1, 8 × 0 per round), so a stuck line, an open line and a short between any two pins of the chip all show a wrong signature.
- Input ports aren't written, and a test can hold lines that must stay put at a fixed value (see [Data format](#data-format)).

How the firmware runs the tests is on the [Internals](Internals.md#the-sa-engine) page.

## Logic analyser (DSView)
A DreamSourceLab logic analyser works as well as a dedicated analyser, with the decoder **PM2528 SA**. Installing it, its settings, the ready configuration and an example capture are on the [DSView decoders](../../Tools/DSView/SA.md) page.

With START and STOP on the same signal, a dedicated analyser such as the HP 5004A closes the window on one **SRUP** edge and opens a new one on the next: you get a signature every second round. The PM2528 SA decoder closes the window and opens the next one on the same edge, so it gives a signature every round.

## Patterns
Tests 9 and 10 have their own data, see [Test 9](Test09.md#the-philips-data) and [Test 10](Test10.md#the-philips-data), and so has [Test 11](Test11.md#part-sa-signatures). In the other tests, in step i (bits b0-b3) every port gets the value below. All 16 lines differ; P4 is the plain step counter.

| Port | Bit 3 | Bit 2 | Bit 1 | Bit 0 | Values, steps 0-15 |
| - | - | - | - | - | - |
| P4 | b3 | b2 | b1 | b0 | `0 1 2 3 4 5 6 7 8 9 A B C D E F` |
| P5 | b0⊕b3 | b2⊕b3 | b1⊕b2 | b0⊕b1 | `0 9 3 A 6 F 5 C C 5 F 6 A 3 9 0` |
| P6 | b1⊕b2⊕b3 | b0⊕b1⊕b2 | b1⊕b3 | b0⊕b2 | `0 5 E B D 8 3 6 A F 4 1 7 2 9 C` |
| P7 | b3⊕(b0·b1) | b0⊕b1⊕b2⊕b3 | b0⊕b2⊕b3 | b0⊕b1⊕b3 | `0 7 5 A 6 1 3 C F 8 A 5 9 E C 3` |

## Data format
Tests and patterns are pure data in `Tests/Shared/SAData.a48`, the SA data page, so a new test or device needs table entries, not code. Tests 9, 10 and 11 are the exception: they send serial words, so they have their own code and data in `Tests/Test_09/Test_09.a48`, `Tests/Test_10/Test_10.a48` and `Tests/Test_11/Test_11.a48`.

| Item | Layout |
| - | - |
| Pattern | 16 bytes, one per step; 8 lines per byte. A 4-bit port takes the low nibble, or the high nibble with flag `SA_F_HIGH` |
| Test | Header: step delay (main-loop passes of 10 ms), number of targets; then the targets in write order |
| Target | 5 bytes: kind \| flags, address, pattern, mask, fixed. For an 8243: address = device select \| port. For a MOVX write: the I/O address, and the whole pattern byte is used. Lines outside the mask get the fixed value instead of the pattern |
| Test entry | The test's Init (in `Tests/Test_nn/Test_nn.a48`) passes its table (`SaTestnn`) to `SaInit`; its Step calls `SaStep` |

The engine knows three target kinds: an 8243 port (`SA_K_8243`), CPU port P1 (`SA_K_P1`, test 0) and a MOVX write to an I/O address (`SA_K_MOVX`, test 7). A kind for the display digits is reserved; the engine skips it until it's implemented.

## Reading a signature
Signatures are given at the 8243 pins (tests 0, 7, 9, 10, 11 and 12: at the pins named on the test's page). Behind an inverting stage (the ULN2003s D1704 and D203) the signature is the pin value XOR the logic-1 value: the test pages give it in the **Inverted** column. A line stuck at 0 reads `0000`, a line stuck at 1 reads the logic-1 value.

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · **Signature analysis** · [Internals](Internals.md)
<!-- /menu -->
