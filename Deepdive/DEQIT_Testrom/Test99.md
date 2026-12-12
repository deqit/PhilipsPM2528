# DEQIT Testrom · Test 99
[⬆ Deepdive](../README.md) &nbsp;|&nbsp; DEQIT Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · **Test 99** · [Signature analysis](SignatureAnalysis.md)

Test 99 is the free run, after the Philips free-run test. Philips put a free-run simulator in the ROM socket, so the CPU read NOPs and its address lines counted. We can't do without the ROM, so the test runs a loop of NOPs at the end of the ROM, 0x7C0-0x7FF: the address lines count the same way, and the signatures check the CPU, the address latch and the address and data lines up to the ROM. The number 99 is provisional.

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## What it does
The loop, 64 bytes:

| Address | Code |
| - | - |
| 0x7C0 | Pulse **SRUP** (START/STOP of the window) |
| 0x7C4 | Pulse **WDOG** (the watchdog) |
| 0x7C8 | Trigger counted? Then return to the menu |
| 0x7CC-0x7FD | NOPs |
| 0x7FE | JMP 0x7C0 |

Every instruction in the loop is fetched in all its cycles, so there is one **ALE** pulse per address: 64 clocks per round, one round every 160 µs. The display shows `t 99`; the button ends the test.

| | |
| - | - |
| Code | `TST_Test99Init`, `TST_Test99Step`, `FreeRun` in `Tests/Test_99.a48`, included after the SA data so the loop ends at 0x7FF |

## What to expect
**What you see.** `t 99` on the display, nothing else.

**What you measure.** START and STOP on **SRUP** (rising), CLOCK on **ALE** (falling), no QUAL. Probe the address pins of the EPROM D1810/D1813. First check logic 1 on A6: if that's wrong, the analyser setup is wrong, not the board.

## Expected signatures
64 clocks per round, logic 1 = **A70F**. Computed with the first clock at address 0x7C2 (the first **ALE** after **SRUP** rises); if every counting line differs, try the 0x7C3 column.

| Line | Signature | First clock 0x7C3 | Verified on device |
| - | :-: | :-: | :-: |
| A0 | `62UC` | `F5U7` |  |
| A1 | `795A` | `1CA1` |  |
| A2 | `4H12` | `9A24` |  |
| A3 | `62UP` | `F5UH` |  |
| A4 | `7A18` | `U431` |  |
| A5 | `P546` | `FA8H` |  |
| A6-A10 | `A70F` | `A70F` |  |

---
DEQIT Testrom › [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · **Test 99** · [Signature analysis](SignatureAnalysis.md)
