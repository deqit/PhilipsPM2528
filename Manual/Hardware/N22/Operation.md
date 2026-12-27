# DC Amplifier (Expansionboard N22) · Operation
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [**N22**](README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N22:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->

> [!NOTE]
> The description below is based on the schematics, the Philips documentation and the firmware.

## Block diagram
```mermaid
flowchart LR
    IN(["HI (pin 10)"]) --> FAST["Fast path<br/>FET pair V2201 + A2201"]
    IN --> CHOP["Chopper channel<br/>V2205, A2202, V2212"]
    CHOP -- "offset correction<br/>(gate 2)" --> FAST
    FAST --> OUT1(["HIOUT1 (pin 14)"])
    FAST --> R2235["R2235 100 Ω"] --> OUT2(["HIOUT2 (pin 15)<br/>to ADC"])
    FAST --> DIV["Feedback divider<br/>K2201/K2202: ×1 / ×10"] --> LO(["LO (pin 8)"])
```

## How it works
N22 is a chopper-stabilised amplifier: a fast DC-coupled path does the work, and a slow chopper channel corrects its offset and drift.

### The fast path
- **HI** goes through C2201 (0.47 µF, with R2201 681k to zero) to gate 1 of the dual FET V2201 (BFQ10), followed by op-amp A2201.
- V2206 is the tail current source of the FET pair: about 0.43 mA, so about 0.21 mA per FET.
- **Ioff** (R2214) balances the pair (about ±21 mV), so the second gate sits near 0 V.

### The chopper channel
- **HI** also goes through R2202/C2202 and R2204 to the chopper V2205 (BSV81 MOSFET), which shorts the signal to zero about 325 times per second.
- D2201 (HEF4047 astable, **Fchop** R2216) makes the chopper clock.
- A2202 amplifies the chopped signal about 1000×. The synchronous demodulator V2212 turns it back into DC.
- R2231/C2212 filter the result and feed it to gate 2 of V2201. So the DC accuracy comes from the chopper channel, the speed from the fast path.

### Gain
- The output goes back through the divider R2233 (14k7) + R2232 (**Gain ×10** trim) to **LO**, then R2234 (1k96) to zero.
- On the motherboard, relay K1303 puts another 9.98 kΩ in parallel with R2234: the last resistor of the input divider R1201 (pins 13 and 14).
- The relays K2201 and K2202 short this divider: closed = ×1, open = ×10. **/GAIN_X1** drives them.

| Function | Ranges | Gain |
| - | - | :-: |
| V DC | 200 mV | ×10 |
| V DC | 2 V - 2000 V | ×1 |
| Ω (2-wire) | all | ×1 |
| A DC | all | ×10 |
| A DC+AC | 2 µA - 2000 µA | ×10 |
| A DC+AC | 20 mA - 2000 mA | ×1 |

The relay states for every function and range are on the [Switching](Switching.md) page.

> [!NOTE]
> The divider on the card alone gives only 8.5. With the 9.98 kΩ of R1201 in parallel the gain is 10, and R2232 trims it from 9.97 to 10.03. So the gain is only right with the card in the meter and K1303 closed, as on V DC 200 mV.

---
<!-- menu: made by a script, do not edit -->
**N22:** [Overview](README.md) · **Operation** · [Schematics](Schematics.md) · [PCB](PCB.md) · [Switching](Switching.md)
<!-- /menu -->
