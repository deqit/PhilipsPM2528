# Test Firmware · Test 99
DEQIT Testrom › [Overview](README.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 4](Test04.md) · **Test 99** · [Signature analysis](SignatureAnalysis.md)

Test 99 is the simple display test, and the default test after reset: all six digits show the same digit and count down 9 … 0, one step every 0.5 s, endlessly. It is the quickest check that the CPU runs, the display unit is connected and every segment of every digit works.

> [!WARNING]
> Work in progress. This firmware is a thought process under development: nothing on these pages has been tested on the instrument yet. Code, tables and signatures may still change.

## How it works
- `Test99Init` starts with digit 9.
- `Test99Step` runs every 50 passes of the main loop (0.5 s): it shows the digit on all six digits (`Test99LoadDigits`, `Update7SegmentDisplay`) and counts it down; after 0 comes 9.
- It doesn't touch the expanders, so the indicators stay off.

There is no Philips test 99: the number is chosen so it never collides with a Philips test number.

| File | Contents |
| - | - |
| `Tests/Test_99.a48` | `Test99Init`, `Test99Step`, `Test99LoadDigits` |

---
DEQIT Testrom › [Overview](README.md) · [Test 1](Test01.md) · [Test 2](Test02.md) · [Test 4](Test04.md) · **Test 99** · [Signature analysis](SignatureAnalysis.md)
