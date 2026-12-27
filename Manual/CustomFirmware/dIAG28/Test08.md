# dIAG28 Testrom · Test 8
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [**Custom firmware**](../README.md) · [Tools](../../Tools/README.md)<br>
**Custom firmware:** [Overview](../README.md) · [**dIAG28 Testrom**](README.md) · [cAL28 Testrom](../cAL28/README.md)<br>
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · **Test 8** · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->

> [!NOTE]
> The reference unit doesn't have the N30 and N34 cards, so test 8 has never run on real hardware. It's based on the schematics and was only checked in an emulator with a model of the cards.

Test 8 checks the START DVM input of the BCD output [N34](../../Hardware/N34/README.md), like the Philips test 8. With this input a device on the BCD socket starts a measurement. The test uses no signature analysis: you need only a piece of wire, and the display shows the result. The BCD outputs themselves are in [test 9](Test09.md).

> [!WARNING]
> **Take out the ADC Control card N20 (socket X20) before you run the testrom.** N20 drives **XC20**, the trigger-button line, and with N20 in place the **SRUP** round marker of the SA tests starts conversions. Switch the meter off and pull the mains plug first. See [Preparing the meter](Manual.md#preparing-the-meter).

## Setup
1. Switch the meter off and pull the mains plug.
2. Put N30 in its socket X30 and connect the flat cable of N34 to X1901. Check N30 first with [test 7](Test07.md): without it the test can't read the latch on N34.
3. Have a piece of wire ready between pin 46 (**START DVM**) and pin 50 (outguard zero) of the BCD socket X3402, but don't connect it yet.

Remove the link between pins 12 and 8 of N30, if you used it for test 7. Test 8 doesn't need it.

## What it does
A low level on START DVM does two things on N34 (see [START DVM](../../Hardware/N34/Operation.md#start-dvm)):

| Path | Signals | Cleared by |
| - | - | - |
| The latch | V3401 clocks D3405B, which pulls **DA1** low. The CPU reads it through B3005 on N30, on D7 of address 0x08 | **DLEN2** high |
| The interrupt | V3402 drives **REM_Start** into the optocoupler B1801 on the motherboard, which sets D1816B: **/INT0** and **/INT** go low | **ENI** high |

The test looks at **DA1** and **/INT0** on every pass of the main loop. As soon as one of them is low it waits 50 ms for the contact bounce, checks both paths, and clears both latches. The next event counts only after **DA1** and **/INT0** have been high again.

**What does the original firmware see?** Its interrupt handler sends a **DLEN2** pulse of only 25 µs and then reads **DA1**, to find out who asked for the start. But that same **DLEN2** pulse also clears the latch on N34, if it gets through the optocouplers. So it isn't clear from the schematic what the firmware reads. Test 8 makes the same pulse and the same reads, with the same timing, and shows the answer in digit C.

## What to expect
The display shows `t08.` with three blank digits. Touch pin 46 briefly to pin 50: the result appears as `t08.ABC` and stays until the next event. Digits A and B use only their horizontal bars, as in [test 5](Test05.md).

| Digit | Top bar | Middle bar | Bottom bar |
| - | - | - | - |
| A: latch | **DA1** is low | **DA1** was high before | A long **DLEN2** pulse (10 ms) clears it |
| B: interrupt | **/INT0** is low | **/INT** is low | **ENI** clears both |

| Digit C | The firmware reads | It then starts a measurement |
| :-: | - | - |
| `0` | All bits 0: the latch was still set | In trigger modes T1 and T2 |
| `1` | All bits 1: its own pulse had cleared the latch | Only in T2, as for the rear EXT START BNC |
| `-` | A mix, or the latch wasn't set | A mix counts as an event from the IEC board |

A good card shows `t08.≡≡` and then `0` or `1`. A `1` is expected, because the IEC board N32 needs the same short pulse to get through. Results from a working card are welcome on the [GitHub page of this project](https://github.com/deqit/PhilipsPM2528).

| Symptom | Look at |
| - | - |
| Nothing happens | Both paths fail, so look at what they share: the wire and pins 46 and 50, R3411, R3410, R3407, V3401, R3406, the flat cable, the outguard supply |
| A is blank, B is good | The latch path: D3405B, **DA1** in the flat cable, or N30 (check it with [test 7](Test07.md)). The rear EXT START BNC gives this result too |
| A is good, B is blank | The interrupt path: D3403B, R3408, V3402, **REM_Start** in the flat cable, B1801. If the rear BNC works in [test 6](Test06.md), B1801 is good |
| A without bottom bar | **DLEN2** doesn't clear the latch: D3405B pin 10, **DLEN2** in the flat cable, or N30 |
| A shows only its top bar right after the start | **DA1** is stuck at 0: D3405B, or N30 |
| B without middle or bottom bar | The interrupt controller on N1: see [test 6](Test06.md) |

---
<!-- menu: made by a script, do not edit -->
**dIAG28 Testrom:** [Overview](README.md) · [Manual](Manual.md) · [Test 0](Test00.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 3](Test03.md) · [Test 4](Test04.md) · [Test 5](Test05.md) · [Test 6](Test06.md) · [Test 7](Test07.md) · **Test 8** · [Test 9](Test09.md) · [Test 10](Test10.md) · [Test 11](Test11.md) · [Test 12](Test12.md) · [Test 99](Test99.md) · [Signature analysis](SignatureAnalysis.md) · [Internals](Internals.md)
<!-- /menu -->
