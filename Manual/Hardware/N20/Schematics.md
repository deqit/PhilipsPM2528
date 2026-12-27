# ADC Control (Expansionboard N20) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [**N20**](README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N20:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation and the reference card. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N20 Schematics](assets/N20_Schematics.png "N20 Schematics")

## Logic levels
N20 runs between **-5V** and supply zero (▽2): -5 V is logic 0, 0 V is logic 1. So on the schematic a pin tied to **-5V** is tied low, and an XOR gate with one input on supply zero (LGND2) works as an inverter. The edge connector signals use the same levels; N21 shifts them up for its analog switches.

## Local signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **/CP** | x/CP | Inverted clock. The flip-flops clocked by it switch on the falling edge of **CP** | |
| **SetRC** | – | **SRUP** or **xSTD**: sets the **RC** flip-flop: at the start of RampUp (**SRUP**) and 8 clocks into RampDown (**xSTD**) | TP2004
| **ECP** | xECP | Enable Clock Pulses: the gate that lets **CP** through to the counter as **CPC** | |
| **SCP** | xSCP | Stop Clock Pulses: **SAZ** or **xRDY**. Closes the counter gate at once | |
| **UP** | x/UP | RampUp active (inverted) | |
| **AZ** | xAZ | AutoZero active; the same net as **AZ** on the edge connector | TP2009
| **RD** | xRD, x/RD | RampDown active, and inverted | |
| **STD** | xSTD | Start Down-count: goes high 8 **CP** pulses after RampDown starts and makes the **RC** pulse that restarts the counter | |
| **XC20** | xXC20 | A pulse of about 1 µs on every counter overflow (rising edge of **C20000**), blocked while **SRUP** is high | TP2005
| **ENC20** | xENC20 | Enable end-of-RampUp: high from the 9th overflow (from the 1st in High Speed Mode, HSM), so the next overflow ends RampUp | |
| **EC20** | xEC20 | **xXC20** and **xENC20**: the overflow pulse that ends RampUp | |
| **ERD** | xERD | Enable RampDown overflow: **x/UP** and **xECP**, filtered by R2002/C2008: high from about 70 µs after the counter gate opens in RampDown. Opens the **XC20** gate and freezes D2002B | |
| **RDY** | xRDY | Ready: set when **COMP** flips during RampDown, cleared by the CPU's **SAZ** pulse. The ~60 µs width is set by the firmware | TP2002

## Sections
The [Counter control](#counter-control) resets the counter and gates its clock, on the inverted clock from the [Counter clock inverter](#counter-clock-inverter). [RampUp and AutoZero](#rampup-and-autozero) runs N21 through RampUp, and [End of RampUp](#end-of-rampup) counts the counter overflows to end it. The [RampDown control](#rampdown-control) runs RampDown and detects the zero crossing, [Polarity and RampDown](#polarity-and-rampdown) picks the reference of the right sign, and the [Counter overflow gate](#counter-overflow-gate) passes the overflows of RampDown to the CPU.

### Counter clock inverter
D2006C (XOR with its other input on supply zero) inverts **CP** into **x/CP**. The flip-flops for **RC**, **AZ** and **RD** clock on **x/CP**, so they switch half a clock period after the ones clocked on **CP**. That keeps every change of the counter gate away from the edges the counter counts.

![N20 Counter clock inverter](assets/N20_Section_InvertCounterpulses.png "N20 Counter clock inverter")

### Counter control
Makes **RC** (Reset Counter) and **CPC** (Clock Pulses for the Counter).
- D2005A makes **RC**. Its J input (TP2004) is **SRUP** or **xSTD** (D2004B), so **RC** goes high on the next rising edge of **CP** at the start of RampUp, and again 8 clocks into RampDown. It is cleared as soon as the gate **xECP** opens, or by **xSCP** (D2004C).
- D2005B is the gate **xECP**. It opens on the falling edge of **CP** after **RC**, and closes on the falling edge after **xEC20** (end of RampUp). **xSCP** (D2004D: **SAZ** or **xRDY**) closes it at once at the end of RampDown.
- D2010C passes **CP** to the counter as **CPC** while **xECP** is high.

![N20 Counter control](assets/N20_Section_CounterControl.png "N20 Counter control")

### RampUp and AutoZero
Makes **UP** and **AZ** for N21.
- D2009A makes **UP**. It is set on a rising edge of **CP** while **SRUP** is high and **AZ** is already cleared (D2010A), and cleared on the next rising edge after **xEC20**. **xAZ** keeps it cleared.
- D2009B makes **AZ**. It is cleared on the falling edge of **CP** while **SRUP** and **RC** are both high (D2010D), so just before RampUp starts. It is set on a falling edge once RampDown is over and **xRDY** is high (D2010B: **xRDY** and **x/RD**). The CPU's **SAZ** sets it directly as well.
- **xAZ** on the card (TP2009) goes straight to **AZ** on the edge connector. R2003 (1 kΩ) used to decouple the two, but a Philips modification bypasses it, and R1828 on the motherboard does its job. The schematic shows R2003 as "do not fit"; the reference unit has a 1 Ω resistor in its place.

![N20 RampUp and AutoZero](assets/N20_Section_UpAutozero.png "N20 RampUp and AutoZero")

### Polarity and RampDown
Makes **POL**, **DN+** and **DN-**.
- D2001A latches **COMP** at the end of RampUp (clock **xEC20**). That is the sign of the integrator, so of the input: **POL**.
- D2008B and D2008C combine **POL** with **xRD**: **DN+** while **POL** is high, **DN-** while it is low. N21 then ramps down with the reference of the opposite sign.

![N20 Polarity and RampDown](assets/N20_Section_PolRampdown.png "N20 Polarity and RampDown")

### Counter overflow gate
Makes **XC20** for the CPU: one pulse for every counter overflow during RampDown. The same pulses, as **xXC20** and **xEC20**, let D2002B count the overflows of RampUp and end it.

**C20000** is the carry output /CO5 of the counter D1806 (HEF4737) on N1. It goes low at a count of 10 000 and high again at 0. So it rises on every overflow (19 999 → 0, every 20 000 **CPC** pulses), but also when **RC** clears a counter that stands at 10 000 or more.

- **Overflow pulse.** D2001B makes the pulse **xXC20** (TP2005) on each rising edge of **C20000**. Its Q output charges C2006 (100 pF) through R2001 (15k4), τ = 1.54 µs. When C2006 reaches the threshold of the clear input, the flip-flop resets itself and Q drops again. V2001 (BAW62) then empties C2006 through Q, so the next overflow finds it discharged. At a threshold of half the supply the pulse lasts τ·ln2, about 1.1 µs (not measured). D2002B counts the falling edge at the end of this pulse.
- **No pulse at the start of a conversion.** The D input of D2001B is **SRUP**, inverted by D2006D. The firmware holds **SRUP** high for one instruction (5 µs), and in that time **RC** clears the counter. When the previous result left 10 000 or more in the counter, that reset makes **C20000** rise. With D low, D2001B does not react to it. Without this, the pulse would end just after **AZ** is cleared, and D2002B would count it as the first overflow of RampUp, so RampUp would end one overflow early: after 90 ms instead of 100 ms (in **HSM** 10 ms instead of 20 ms).
- **RampDown window.** D2007A gives **x/UP** AND **xECP**: high while the counter gate is open and RampUp is over, so only while the counter runs in RampDown.
  - **UP** and the gate switch on opposite edges of **CP**. At the start of RampUp the gate opens half a clock period (0.25 µs) before **UP** is set, and at the end **UP** is cleared half a clock period before the gate closes. Both times D2007A gives a spike of 0.25 µs. The one at the end comes just after the overflow that ends RampUp, while its **xXC20** pulse is still high.
  - R2002 (46k4) and C2008 (2.2 nF), τ = 102 µs, filter this into **xERD**. In 0.25 µs C2008 charges only a fraction of a percent, so the spikes are lost.
  - The price is a delay: **xERD** reaches half the supply τ·ln2, about 70 µs, after the gate opens for RampDown, and drops again about 70 µs after **xRDY** closes it. The first overflow of RampDown comes only after 20 000 clocks (10 ms), and after the gate has closed the counter doesn't move, so neither delay loses a pulse.
- **Gate to the CPU.** D2007B passes **xXC20** to the CPU as **XC20** while **xERD** is high. The firmware counts these on T1 from just after **SRUP**, so the overflows of RampUp, including the one that ends it, must not get through.
- **Freeze of D2002B.** **xERD** is also on the clock input CP0 of D2002B (HEF4518B). This counter steps on the falling edge of **xXC20** at /CP1 only while CP0 is low, so **xERD** freezes it for all of RampDown. That is needed: D2002B is a BCD counter, at 0 after the 10th overflow of RampUp. Counting on, it would reach 9 after 9 more overflows (in **HSM** 3, after one) and set **xENC20** again. The next overflow would then give **xEC20** in the middle of RampDown: D2001A would latch **POL** anew and D2005B would close the counter gate.
- **End of RampUp.** D2007C passes **xXC20** as **xEC20** while **xENC20** is high ([End of RampUp](#end-of-rampup)).

![N20 Counter overflow gate](assets/N20_Section_GatedCounterOverflow.png "N20 Counter overflow gate")

### End of RampUp
Makes **xENC20**.
- D2002B counts the overflow pulses **xXC20** during RampUp. **xAZ** resets it, and **xERD** stops it in RampDown.
- D2004A and D2008A set **xENC20** when the count is 9 (bits 0 and 3), or at a count of 1 when **HSM** is high.
- The next overflow, the 10th (200 000 counts, 100 ms) or in **HSM** the 2nd (40 000 counts, 20 ms), then gives **xEC20** and ends RampUp.

![N20 End of RampUp](assets/N20_Section_EndOfRampUp.png "N20 End of RampUp")

### RampDown control
Makes **xRD**, **xSTD** and **xRDY**.
- D2003A makes **xRD** (RampDown). Its J input is **x/UP** and **xENC20** (D2008D), so it is set on the first falling edge of **CP** after RampUp ends. It is cleared on the falling edge after **xRDY**, or by **xAZ**.
- D2002A counts falling edges of **CP** while **xRD** is high and the counter gate is shut. At 8 it gives **xSTD**, which makes the **RC** pulse that restarts the counter for RampDown. **x/RD** keeps it reset outside RampDown.
- D2003B makes **xRDY** (TP2002). D2006B compares **COMP** with **POL**: when the integrator crosses zero, **COMP** flips and the XOR output rises, which sets **xRDY** while **xRD** is high. The CPU's **SAZ** clears it again, about 60 µs later.

![N20 RampDown control](assets/N20_Section_LocalSignals.png "N20 RampDown control")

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
<!-- menu: made by a script, do not edit -->
**N20:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->
