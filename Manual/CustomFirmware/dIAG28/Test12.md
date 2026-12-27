# dIAG28 Testrom · Test 12
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · **Test 12** · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

Test 12 is the free run, after the Philips free-run test. Philips put a free-run simulator in the ROM socket, so the CPU read NOPs and its address lines counted. The CPU can't do without the ROM, so the test runs a loop of NOPs at the end of the ROM, 0x7C0-0x7FF: the address lines count the same way, and the signatures check the CPU, the address latch and the address and data lines up to the ROM.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What it does
The loop, 64 bytes:

| Address | Code |
| - | - |
| 0x7C0 | Pulse **SRUP** (START/STOP of the window) |
| 0x7C4 | Pulse **WDOG** (the watchdog) |
| 0x7C8 | Trigger counted? Then jump out of the loop, back to the menu |
| 0x7CB-0x7FD | NOPs |
| 0x7FE | JMP 0x7C0 |

Every instruction in the loop is fetched in all its cycles and no byte is skipped, so there is one **ALE** pulse per address: 64 clocks per round, one round every 160 µs. The way out (a RET) lies outside the loop: a jump over a byte inside it would leave that address out and give 63 clocks. The display shows `t12`; the button ends the test.

## Setup
All connections are on the motherboard N1, around the CPU D1809 and the EPROM D1810. The general settings are in the [Manual](Manual.md#connecting-the-analyser); test 12 differs in two ways: CLOCK is **ALE** instead of **PROG**, and there is no QUAL.

| Analyser input | Signal | Where | Edge / level |
| - | - | - | - |
| START | **SRUP** | TP1004 (CPU pin 29) | Rising |
| STOP | **SRUP** | TP1004 (or leave it open with the PM2528 SA decoder) | Rising |
| CLOCK | **ALE** | TP1008 (CPU pin 11) | Falling on a signature analyser, **rising** on a logic analyser (see below) |
| QUAL | none | | |
| DATA | The address line under test | EPROM D1810, see the pin table | |
| GROUND | -5 V (logic 0) | TP1003 | |

![N1 analyser connection points](assets/Testrom_N1_AnalyserPoints.png "N1 PCB: the connection points of the signature analyser")

**DATA.** Probe the address pins of the EPROM D1810 (the pins are the same on D1813), not the CPU data bus: on the bus the address is only there for a moment around the **ALE** pulse.

| Line | A0 | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
| - | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 2716 pin | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 23 | 22 | 19 |

**With DSView.** Load `PM2528-SA_DSView.dsc` (see [DSView decoders](../../../Deepdive/Tools/DSView.md#pm2528-sa)) and change it for this test:
1. Connect TP1008 to a free channel (for example channel 5) and name it ALE. Channels 1 (**PROG**) and 2 (/CS) are not used.
2. In the PM2528 SA decoder: CLOCK = **ALE**, CLOCK edge **rising**, no QUAL channel; START = **SRUP**, DATA = the probe on the EPROM pin.
3. Sample at **10 MHz**. At 5 MHz the **ALE** pulse (high for about 0.5 µs) is only 2-3 samples wide, and the decoder warns about short clock pulses.

**First check.** Put DATA on A6 (pin 2): it's 1 during the whole loop, so the decoder must show `A70F (64 clocks)` and "Logic 1". Another clock count or signature means the setup is wrong, not the board.

**Which edge.** **ALE** is a short high pulse (about 0.5 µs) once per 2.5 µs cycle. The address latch D1804/D1805 (HEF40175, a set of flip-flops) is clocked by **/ALE** from the inverter D1808B, so it takes the address at the falling edge of **ALE**, and A0-A7 change *at* that edge (measured: within 200 ns).
- A signature analyser: clock on the falling edge. It clocks in the old address, because the latch takes about 100 ns to switch and the analyser needs almost no hold time.
- A logic analyser (DSView): clock on the **rising** edge. A logic analyser samples the data at the first sample after the edge, so on the falling edge it catches the old address in one window and the new one in the next, and the signatures jump (`A70F`, `0000`, `F5U7` on A0). A higher sample rate doesn't help: the address really changes at that edge. Between the rising and the falling edge the latch doesn't change, so the rising edge gives the same signatures as the analyser (measured: A0 `62UC` in every window).

## What to expect
**What you see.** `t12` on the display, nothing else.

## Expected signatures
64 clocks per round, logic 1 = **A70F**. The first clock of a window reads address 0x7C2.

| Line | Signature |
| - | :-: |
| A0 | `62UC` |
| A1 | `795A` |
| A2 | `4H12` |
| A3 | `62UP` |
| A4 | `7A18` |
| A5 | `P546` |
| A6-A10 | `A70F` |

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · [Test 8](Test08.md) · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · **Test 12** · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
