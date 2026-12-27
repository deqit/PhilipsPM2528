# Galvanic Separation (Expansionboard N30) · Schematics
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [N1](../N1/README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [**N30**](README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N30:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The schematic was redrawn in KiCad, based on the Philips documentation. The reference unit doesn't have this board, so it follows the drawing. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N30 Schematics](assets/N30_Schematics.png "N30 Schematics")

## Logic levels
N30 is the only card with both logic conventions. The CPU side runs between **-5V** and supply zero (▽2): -5 V is logic 0, 0 V is logic 1, as on [N20](../N20/Schematics.md#logic-levels). The outguard side runs between outguard zero and +5 V outguard: 0 V is logic 0, +5 V is logic 1 (see [Outguard zero](../../Instrument/Zeros.md#outguard-zero)). The optocouplers B3001-B3005 cross the isolation barrier and change the logic levels at the same time, so no separate level shifter is needed.

## Local signals
The signals on the edge connector are listed on the [overview page](README.md#edge-connector). These are the local ones. N30 has no test points.

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **DA1 return** | xDA1 | DA1 from the outguard side after optocoupler B3005, on the CPU side; read as D7 at 0x08 | |

## Sections
The CPU writes to the [Address decoding and latches](#address-decoding-and-latches); the [Opto driver](#opto-driver) passes the latched bits to the [Isolation](#isolation) block, which carries them to the outguard side and brings **DA1** back. The [Read buffer and strap](#read-buffer-and-strap) puts **DA1** and the option strap on the data bus.

### Address decoding and latches
D3001C inverts **/WR**. D3002A (WR and A3) and D3002D (**READ** and A3) mark an access to 0x08, D3002C (WR and A4) a write to 0x10. D3003A holds the data bit **DA0**, D3004A/B hold the two device select bits. D3002B and D3001F combine the accesses to 0x08 and trigger D3003B, which works as a one-shot (about 15 µs, R3001/C3006 with V3001) and makes the **CLOCK** pulse.

The small violet values, here and in the next two sections, are the signatures of test 7 of the [dIAG28 Testrom](../../CustomFirmware/dIAG28/Test07.md#expected-signatures): 32 clocks per round on the rising edge of **/WR**, no QUAL (logic 1 = `3951`). They are calculated, not measured. The one-shot and the **CLOCK** path carry no signature.

![N30 Address decoding and latches](assets/N30_Section_AddressLatches.png "N30 Address decoding and latches")

### Opto driver
D3005A (HEF40097, always enabled through /EO4 on -5 V) drives the LEDs of the four optocouplers with **DA0**, **CLOCK** and the two select bits.

![N30 Opto driver](assets/N30_Section_OptoDriver.png "N30 Opto driver")

### Isolation
B3001-B3004 (CNX35) carry **DA0**, **CLOCK** and the two select bits through R3002-R3005 (464 Ω) from the CPU side (-5 V/0 V) to the outguard side (+5 V outguard), with R3008-R3014 (2k05) as collector resistors. On the outguard side, D3006A buffers **DA0**, D3006B/C with C3010 shape the **CLOCK** pulse, and D3007A (HEF4555) decodes the two select bits into **DLEN1**, **DLEN2** and **DLEN3**; its fourth output (value 0xC0) is not connected, so that value selects nothing. B3005 carries **DA1** back: D3006E/D drive its LED, and its transistor (R3006 2k05 to zero) gives **xDA1** on the CPU side.

The violet signatures on the outguard side need the [link between pins 12 and 8](../../CustomFirmware/dIAG28/Test07.md#setup) of X3001.

![N30 Isolation](assets/N30_Section_Isolation.png "N30 Isolation")

### Read buffer and strap
During a read at 0x08 (/EO2 from D3002D), D3005B puts **xDA1** on D7 and the option strap on D6. The strap X3010 connects R3019 (56k2) either to LGND2 (X3011, D6 = 1) or to -5 V (X3012, D6 = 0, which makes the firmware force High Speed Mode, HSM). One link has to be fitted; the original position is unknown.

![N30 Read buffer and strap](assets/N30_Section_ReadBuffer.png "N30 Read buffer and strap")

---
<!-- menu: made by a script, do not edit -->
**N30:** [Overview](README.md) · [Operation](Operation.md) · **Schematics** · [PCB](PCB.md)
<!-- /menu -->
