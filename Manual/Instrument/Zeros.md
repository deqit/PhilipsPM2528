# The instrument · Zeros
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../README.md) · [**Instrument**](README.md) · [Hardware](../Hardware/README.md) · [Philips firmware](../PhilipsFirmware/README.md) · [Custom firmware](../CustomFirmware/README.md) · [Tools](../Tools/README.md)<br>
**Instrument:** [Overview](README.md) · [How it works](HowItWorks.md) · [ADC](ADC.md) · **Zeros** · [Glossary](Glossary.md)
<!-- /menu -->

The PM2528 has more than one zero. This page describes which ones there are and what each one is for.

## Measuring zero and supply zero
Philips keeps two zeros apart in the PM2528 and numbers them on every drawing:

- **▽1 Measuring zero:** the reference the measured signal is taken against. The input dividers and shunts end on it (through K1303-K1305 on the motherboard), the ADC reads it during autozero (N21), and the amplifier cards (N22, N25, N26, N27) use it as their signal reference. It carries only small signal currents.
- **▽2 Supply zero:** the common of the ±15 V and ±5 V supplies. The logic (logic 1 = 0 V), the relay coils and all decoupling capacitors return their currents here.

The reason is the 200 mV range: a few mA of supply or relay current through shared copper would add millivolts to the reading. So the two are kept apart and only joined at a single point.

## Card-local zeros
Each card also has its own zero islands, numbered ▽3 and up. Each one leaves the card on its own edge pin(s), and the "ZERO CONNECTIONS" inset on the Philips drawing of the card shows whether the motherboard joins it to ▽1 or to ▽2. The edge-connector tables on the card pages write this as "▽1 via ▽3". The numbers are per card: ▽3 is measuring zero on N21 but supply zero on N23.

## Outguard zero
The outguard side (N30 behind its optocouplers, N31, the IEC board N32 or the BCD board N34) has its own isolated supply, +5 V outguard with **outguard zero** (GNDOG). It doesn't connect to ▽1 or ▽2.

The outguard logic runs between outguard zero and +5 V outguard: logic 0 = 0 V, logic 1 = +5 V, the usual sense. That's the opposite of the inguard logic, where 0 V is logic 1 (see [N1 › Power](../Hardware/N1/Power.md)). For scope work, put the probe ground on GNDOG (TP3101 on N31), not on ▽2.

> [!NOTE]
> The KiCad schematics keep ▽1 (GND1) and ▽2 (GND2) as separate nets. The point where they meet on the motherboard isn't drawn yet.

---
<!-- menu: made by a script, do not edit -->
**Instrument:** [Overview](README.md) · [How it works](HowItWorks.md) · [ADC](ADC.md) · **Zeros** · [Glossary](Glossary.md)
<!-- /menu -->
