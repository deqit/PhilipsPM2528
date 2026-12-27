# Motherboard (N1) · Power sheet
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [**N1**](README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N1:** [Overview](README.md) · [Main sheet](MainSheet.md) · [Digital](Digital.md) · [Analog](Analog.md) · **Power** · [Switching](Switching.md) · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The schematics were redrawn in KiCad, based on the Philips documentation and the reference card. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N1 Schematics Power](assets/N1_Schematics_Power.png "N1 Schematics - Power")

## Supply rails
The transformer has four windings:

| Winding | Rectifier | Regulator | Rail | Use |
| - | - | - | - | - |
| TR1A | - | - | - | Primary; the reference unit is wired for 240 V |
| TR1B | V1901 | A1901 7805 | +5VOG / GNDOG | Outguard supply, isolated from the rest (N30, N31, the IEC board N32 or the BCD board N34) (logic 0 = 0 V, logic 1 = +5 V) |
| TR1C | V1001 | A1001 7815, A1002 7915 | +15 V, -15 V | Analog supply |
| TR1C | V1001 | From +15 V via R1002 and zener V1004 | +5 V | Analog supply |
| TR1D | V1002, V1003 | A1003 7905 | -5 V | Logic supply (logic 0 = -5 V, logic 1 = 0 V) |
| TR1D | V1002, V1003 | - | -10VUNREG | Unregulated; N2 makes its own -5 V from it |

> [!NOTE]
> All **inguard** logic runs between -5 V and 0 V. So on the scope, with the probe ground on 0 V, a logic "1" is 0 V and a logic "0" is -5 V.
> The outguard boards (N30 behind its optocouplers, N31, N32 or N34) run between outguard zero and +5 V outguard instead: logic 0 = 0 V, logic 1 = +5 V. See [Outguard zero](../../../Deepdive/Overview/README.md#outguard-zero).

## Local signals
Every net of this sheet goes through the "Sheet interface" box. Besides the supply rails these are:

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Shields** | Guard | Screens of the windings TR1C and TR1D | |
| | ShieldOG | Screen of the outguard winding TR1B | |
| **Mains sync** | TR1.13, TR1.14, TR1.15 | Ends and centre tap of TR1D, to the mains sync circuit on the [Digital sheet](Digital.md#mains-sync-and-status-port). TR1.14 is the centre tap and lies on GND2. | |

## Sections
The [Mains input](#mains-input) feeds the primary TR1A. Each secondary has its own box: the [Outguard supply](#outguard-supply-5vog) on TR1B, the [Analog supply](#analog-supply-15-v-5-v) on TR1C and the [Logic supply](#logic-supply--5-v--10vunreg) on TR1D.

### Mains input
X9 is the mains inlet with the fuse F1 (125 mAT). The line filter C1 (2 × 2n5 with a common-mode choke) and the double-pole mains switch S1A follow. The thermal fuse F9 sits in series with the primary. TR1A has two 110 V windings with 10 V taps; the reference unit has them in series for 240 V. PE goes to the housing (Earth).

![N1 Mains input](assets/N1_Section_MainsInput.png "N1 Mains input")

### Outguard supply (+5VOG)
TR1B, with its own screen (ShieldOG), feeds the bridge V1901 (BY225-100). C1901 (3300u) and C1904 (10u) smooth it, and the 7805 A1901 makes +5VOG, with C1902 (100n) on its output. Its zero is GNDOG, the outguard zero; nothing here connects to the instrument's own zeros.

![N1 Outguard supply](assets/N1_Section_OutguardSupply.png "N1 Outguard supply (+5VOG)")

### Analog supply (±15 V, +5 V)
TR1C is centre-tapped; the centre tap is supply zero (GND2). The bridge V1001 (BY164) makes the two raw rails, smoothed by C1002/C1005 (680u) and filtered by C1001 (220n), C1003 and C1006 (1u5). R1001 (100 Ω) sits between the raw positive rail and zero.
- A1001 (7815) makes +15 V and A1002 (7915) -15 V, with C1004/C1007 (2u2) on the outputs.
- R1002 (1k) and the zener V1004 (BZX79-C5V1) make +5 V from +15 V; C1011 (33u) smooths it.
- V1005 (BYW54) keeps -15 V from going positive.

![N1 Analog supply](assets/N1_Section_AnalogSupply.png "N1 Analog supply (±15 V, +5 V)")

### Logic supply (-5 V, -10VUNREG)
TR1D is a centre-tapped winding with two rectifier diodes, V1002 and V1003 (BYW29-150). The centre tap (TR1.14) is GND2, so the diodes make a negative raw rail. C1008 (6800u) smooths it; that rail is also the unregulated -10VUNREG for N2.
- A1003 (7905) makes the -5 V logic supply, with C1009/C1010 (2u2) on its input and output.
- V1006 (BYW54) keeps -5 V from going positive.
- C1012-C1018 (22n) are the decoupling capacitors of the logic, drawn here together.

![N1 Logic supply](assets/N1_Section_LogicSupply.png "N1 Logic supply (-5 V, -10VUNREG)")

---
<!-- menu: made by a script, do not edit -->
**N1:** [Overview](README.md) · [Main sheet](MainSheet.md) · [Digital](Digital.md) · [Analog](Analog.md) · **Power** · [Switching](Switching.md) · [PCB](PCB.md)
<!-- /menu -->
