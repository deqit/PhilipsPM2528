# Firmware · Task: Compute
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [Instrument](../Instrument/README.md) · [Hardware](../Hardware/README.md) · [**Philips firmware**](README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · **Compute** · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->

`TaskCompute` (0x0e15, TaskFlags bit 3) turns the conversion result in Acc (0x30-0x33) into the reading in Result (0x34-0x37). Most functions need nothing more than a copy: the ADC already counts in display units, because the signal cards scale every range to the same 2 V full scale. The exceptions are the input offset compensation, the sign in Ω, the Vpeak peak hold, the Pt100 linearizer and the relative reference.

All numbers are signed BCD: a sign byte (0x00 = positive, 0xF0 = negative) followed by three BCD bytes, six digits. `SignedBcdAdd` and its helpers do the arithmetic with ten's complement.

## Flow
```mermaid
flowchart TD
    START(["Compute"]) --> F{"Function"}
    F -- "V DC 200 mV range" --> ZT["Subtract the zero trim"]
    F -- "Ω2W, Ω4W" --> POS["Force a positive sign"]
    F -- "Vpeak high, low" --> PK{"MAN or EXT:<br/>new extreme peak?"}
    PK -- "no" --> KEEP(["Keep the old reading,<br/>back to Reconfigure"])
    F -- "°C" --> PT["Pt100 linearizer"]
    F -- "other" --> COPY["Result = Acc"]
    PK -- "yes / INT" --> COPY
    POS --> COPY
    PT --> COPY
    ZT --> REL
    COPY --> REL{"Relative<br/>reference on?"}
    REL -- "yes" --> SUB["Result -= reference"]
    REL -- "no" --> DISP(["Display"])
    SUB --> DISP
```

## Zero trim
Input offset compensation for the most sensitive DC range. In V DC, autoranging, 200 mV range and HR on, pressing OFFSET twice (or IEC `O1O1`) stores the last two digits of the current reading, with their sign, in ZeroTrim (0x28): the first press sets RangeFlags bit 3, the second stores the value (`CheckZeroTrimSequence`, 0x047a). From then on every reading in the 200 mV range has this value subtracted (`applyZeroTrim`, 0x0e2b), so a small offset of the input amplifier is cancelled without touching a trimmer. The Programming Manual describes it as offset compensation.

## Ω sign
In Ω2W and Ω4W the sign byte is cleared: a resistance is always shown as positive, whatever the polarity of the ADC.

## Vpeak peak hold
For Vpeak high (ID 9) the sign of the conversion is inverted first. With the internal trigger every reading is stored as is.

With MAN or EXT, Vpeak high and low hold the extreme value since the trigger. Each new reading is compared with the stored one; only a higher peak (Vpeak high) or a lower one (Vpeak low) replaces it. When it doesn't, the old reading stays, the display isn't updated, and the task goes straight back to Reconfigure for the next conversion. Reconfigure presets the stored value to 45000 at the trigger (negative for Vpeak high), so the first reading always wins.

## Pt100 linearizer
For °C (ID 7) the measured resistance goes through the linearizer at 0x0eb9. It is piecewise linear, with breakpoints at 167.60 Ω and 273.40 Ω, and divides by repeated BCD subtraction; one computation can take up to about 2 s. It reads 0.00 °C at 100 Ω. Compared with the modern IEC 751 table the error is about -2.6 °C at -200 °C and +1.1 °C at 850 °C.

## Relative reference
With OFFSET on (Mode bit 4), the stored reference is subtracted from the result: `Result += -reference`. The reference is the reading that was on the display when OFFSET was pressed: the display task keeps a copy of every reading in 0x29-0x2B (sign in bit 7 of 0x29) as long as OFFSET is off, and stops updating it when OFFSET is switched on.

## Hand-over
At the end the task sets TaskFlags bit 4 and clears bit 3, so the main loop runs the [Display](Display.md) task next.

---
<!-- menu: made by a script, do not edit -->
**Philips firmware:** [Overview](README.md) · [Program flow](ProgramFlow.md) · [Boot](Boot.md) · [Interrupts](Interrupts.md) · [Reconfigure](Reconfigure.md) · [Measure](Measure.md) · **Compute** · [Display](Display.md) · [IEC](IEC.md) · [Memory](Memory.md) · [Ports](Ports.md)
<!-- /menu -->
