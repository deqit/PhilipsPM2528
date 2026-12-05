# ADC Control (Expansionboard N20) · Schematics
N20 › [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)

> [!NOTE]
> I copied and redrew the schematics and PCB in KiCad, using the Philips docs and the real card as a reference. There might be a few small differences since I tweaked them to match my PM2528. You’ll find the KiCad files in other parts of this repo.

## Full schematic
![N20 Schematics](assets/N20_Schematics.png "N20 Schematics")

## Logic levels
N20 runs between **-5V** and supply zero (▽2): -5 V is logic 0, 0 V is logic 1. So on the schematic a pin tied to **-5V** is tied low, and an XOR gate with one input on supply zero (LGND2) works as an inverter. The edge connector signals use the same levels; N21 shifts them up for its analog switches.

## Internal signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones, plus the test points on edge connector signals.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **/CP** | x/CP | Inverted clock. The flip-flops clocked by it switch on the falling edge of **CP** | |
| **SetRC** | – | **SRUP** or **xSTD**: sets the **RC** flip-flop: at the start of RampUp (**SRUP**) and 8 clocks into RampDown (**xSTD**) | TP2004
| **ECP** | xECP | Enable Clock Pulses: the gate that lets **CP** through to the counter as **CPC** | |
| **SCP** | xSCP | Stop Clock Pulses: **SAZ** or **xRDY**. Closes the counter gate at once | |
| **UP** | x/UP | RampUp active (inverted) | |
| **AZ** | xAZ | AutoZero active, before R2003 (1 kΩ) to the edge connector | TP2009
| **RD** | xRD, x/RD | RampDown active, and inverted | |
| **STD** | xSTD | Start Down-count: goes high 8 **CP** pulses after RampDown starts and makes the **RC** pulse that restarts the counter | |
| **XC20** | xXC20 | A pulse of about 1.4 µs on every counter overflow (rising edge of **C20000**), blocked while **SRUP** is high | TP2005
| **ENC20** | xENC20 | Enable end-of-RampUp: high from the 9th overflow (from the 1st in HSM), so the next overflow ends RampUp | |
| **EC20** | xEC20 | **xXC20** and **xENC20**: the overflow pulse that ends RampUp | |
| **ERD** | xERD | Enable RampDown overflow: **x/UP** and **xECP**, delayed about 70 µs. Opens the **XC20** gate and freezes D2002B | |
| **RDY** | xRDY | Ready: set when **COMP** flips during RampDown, cleared by the CPU's **SAZ** pulse. The ~60 µs width is set by the firmware | TP2002
| **CP** | CP | Clock pulses from the CPU (edge connector) | TP2001
| **COMP** | COMP | Comparator output from N21 (edge connector) | TP2006
| **RC** | RC | Reset Counter (edge connector) | TP2003
| **UP** | UP | RampUp to N21 (edge connector) | TP2007
| **DN+** | DN+ | RampDown, positive input (edge connector) | TP2008
| **DN-** | DN- | RampDown, negative input (edge connector) | TP2010
| **CPC** | CPC | Clock pulses for the counter (edge connector) | TP2011
| **-5V** | -5V | Supply, logic 0 | TP2012
| **0Vsupply** | GND2 | Supply zero, logic 1 | TP2013

Net names starting with **x** are internal signals of the card. A **/** stands for the overbar on the schematic (inverted signal).

## Sections
### Invert counterpulses
D2006C (XOR with its other input on supply zero) inverts **CP** into **x/CP**. The flip-flops for **RC**, **AZ** and **RD** clock on **x/CP**, so they switch half a clock period after the ones clocked on **CP**. That keeps every change of the counter gate away from the edges the counter counts.

![N20 Invert counterpulses](assets/N20_Section_InvertCounterpulses.png "N20 Invert counterpulses")

### Counter-control
Makes **RC** (Reset Counter) and **CPC** (Clock Pulses for the Counter).
- D2005A makes **RC**. Its J input (TP2004) is **SRUP** or **xSTD** (D2004B), so **RC** goes high on the next rising edge of **CP** at the start of RampUp, and again 8 clocks into RampDown. It is cleared as soon as the gate **xECP** opens, or by **xSCP** (D2004C).
- D2005B is the gate **xECP**. It opens on the falling edge of **CP** after **RC**, and closes on the falling edge after **xEC20** (end of RampUp). **xSCP** (D2004D: **SAZ** or **xRDY**) closes it at once at the end of RampDown.
- D2010C passes **CP** to the counter as **CPC** while **xECP** is high.

![N20 Counter-control](assets/N20_Section_CounterControl.png "N20 Counter-control")

### RampUp, AutoZero (to ADC)
Makes **UP** and **AZ** for N21.
- D2009A makes **UP**. It is set on a rising edge of **CP** while **SRUP** is high and **AZ** is already cleared (D2010A), and cleared on the next rising edge after **xEC20**. **xAZ** keeps it cleared.
- D2009B makes **AZ**. It is cleared on the falling edge of **CP** while **SRUP** and **RC** are both high (D2010D), so just before RampUp starts. It is set on a falling edge once RampDown is over and **xRDY** is high (D2010B: **xRDY** and **x/RD**). The CPU's **SAZ** sets it directly as well.
- R2003 (1 kΩ) decouples **AZ** on the edge connector from **xAZ** on the card (TP2009).

![N20 RampUp, AutoZero](assets/N20_Section_UpAutozero.png "N20 RampUp, AutoZero")

### Detect RampUp-end, RampDown, polarity (to ADC)
Makes **POL**, **DN+** and **DN-**.
- D2001A latches **COMP** at the end of RampUp (clock **xEC20**). That is the sign of the integrator, so of the input: **POL**.
- D2008B and D2008C combine **POL** with **xRD**: **DN+** while **POL** is high, **DN-** while it is low. N21 then ramps down with the reference of the opposite sign.

![N20 Polarity, RampDown](assets/N20_Section_PolRampdown.png "N20 Polarity, RampDown")

### Gated Counter-overflow (to uP)
Makes **XC20** for the CPU: one pulse for every counter overflow during RampDown.
- D2001B turns the rising edge of **C20000** into a short pulse **xXC20** (TP2005). Its D input is the inverted **SRUP** (D2006D), so no pulse comes while **SRUP** is high. The output resets itself through R2001 (15k4) and C2006 (100 pF) on the clear input: τ ≈ 1.4 µs. V2001 (BAW62) discharges C2006 quickly afterwards.
- D2007A makes **xERD** from **x/UP** and **xECP**, so it is high while the counter runs in RampDown. R2002 (46k4) and C2008 (2.2 nF), τ ≈ 102 µs, delay it by about 70 µs. That keeps the **XC20** gate shut during the reset at the start of RampDown, so a glitch there doesn't reach the CPU.
- D2007B passes **xXC20** to the CPU as **XC20** while **xERD** is high. D2007C passes it as **xEC20** (end of RampUp) while **xENC20** is high.

![N20 Gated Counter-overflow](assets/N20_Section_GatedCounterOverflow.png "N20 Gated Counter-overflow")

### Determine end of RampUp phase
Makes **xENC20**.
- D2002B counts the overflow pulses **xXC20** during RampUp. **xAZ** resets it, and **xERD** stops it in RampDown.
- D2004A and D2008A set **xENC20** when the count is 9 (bits 0 and 3), or at a count of 1 when **HSM** is high.
- The next overflow, the 10th (200.000 counts, 100 ms) or in HSM the 2nd (40.000 counts, 20 ms), then gives **xEC20** and ends RampUp.

![N20 End of RampUp](assets/N20_Section_EndOfRampUp.png "N20 End of RampUp")

### Generate internal signals
Makes **xRD**, **xSTD** and **xRDY**.
- D2003A makes **xRD** (RampDown). Its J input is **x/UP** and **xENC20** (D2008D), so it is set on the first falling edge of **CP** after RampUp ends. It is cleared on the falling edge after **xRDY**, or by **xAZ**.
- D2002A counts falling edges of **CP** while **xRD** is high and the counter gate is shut. At 8 it gives **xSTD**, which makes the **RC** pulse that restarts the counter for RampDown. **x/RD** keeps it reset outside RampDown.
- D2003B makes **xRDY** (TP2002). D2006B compares **COMP** with **POL**: when the integrator crosses zero, **COMP** flips and the XOR output rises, which sets **xRDY** while **xRD** is high. The CPU's **SAZ** clears it again, about 60 µs later.

![N20 Generate internal signals](assets/N20_Section_InternalSignals.png "N20 Generate internal signals")

## Timing table
| **CP** edge | What happens | Components |
| - | - | - |
| rising, **SRUP** high | **RC** set | D2005A (**RC**) |
| next falling | **AZ** cleared, counter gate **xECP** opens, **RC** cleared | D2009B (**xAZ**), D2005B (**xECP**) |
| next rising | **UP** set, count 1 | D2009A (**UP**), D2010C (**CPC**) |
| 200.000th rising | Counter overflow: **C20000** → **xXC20** → **xEC20**, **POL** latched | Counter, D2001 |
| next rising | **UP** cleared (integrator input off) | D2009A (**UP**) |
| next falling | **DN+** or **DN-** high, counter gate **xECP** closed | D2003A (**xRD**), D2005B (**xECP**) |
| next 8 falling | Counts to 8 → **xSTD** high | D2002A |
| next rising | **RC** set: counter cleared | D2005A (**RC**) |
| next falling | **RC** cleared, counter gate opens | D2005B (**xECP**) |
| next rising | First counter pulse of RampDown | D2010C (**CPC**) |
| (about 70 µs after the gate opens) | **XC20** gate opens | R2002/C2008 → **xERD** |
| (**COMP** flips) | **xRDY** set → **xSCP** → counter gate closes | D2006B → D2003B (**xRDY**) |
| next falling | **xRD** cleared, **DN+** or **DN-** off | D2003A (**xRD**) |
| next falling | **AZ** set. The CPU sees this and pulses **SAZ** about 67 µs later | D2009B (**xAZ**) |

---
N20 › [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
