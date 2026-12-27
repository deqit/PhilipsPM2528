# Motherboard (N1) · PCB
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [**N1**](README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N1:** [Overview](README.md) · [Main sheet](MainSheet.md) · [Digital](Digital.md) · [Analog](Analog.md) · [Power](Power.md) · [Switching](Switching.md) · **PCB**
<!-- /menu -->

> [!NOTE]
> The PCB was redrawn in KiCad, based on the Philips documentation and the reference card. The tracks aren't drawn. You'll find the KiCad files in other parts of this repo.

The parts that are mounted in the chassis rather than on the board are placed beside it in KiCad and left out of these pictures: the front-panel terminals, the EXT START BNC, the probe socket, the mains inlet with its filter, and the fuse holder of the A input.

## Layout
![N1 PCB](assets/N1_PCB.png "N1 PCB")

## 3D view
![N1 PCB 3D](assets/N1_PCB-3D.png "N1 PCB 3D")

## Custom parts
Several parts have no standard footprint, so they have their own footprint and 3D model, drawn after Fig. 7.2 and the photos of the board:
- **Card sockets X20-X31:** 19 contacts at 5.08 mm, about 105 × 12.4 mm.
- **Relays:** the high-voltage reed relays (K1201, K1302, K1401), K1301, the Hamlin relay K1402 and the current relays K1601-K1603 each have their own outline. Their pins are hidden under the bodies on the drawing, so the pad positions are estimates.
- **Input divider R1201 (OM503):** a flat thick-film plate, 22.6 × 11.5 mm, with the pin order from the service manual (section 9.2.2). Pin 1, the high-voltage end, is a lead to a separate solder post.
- **Trimmers:** the flat cermet trimmers (R1202-R1204, R1410, R1413, R1416, R1419, R1422), the multi-turn trimmer R1207 and the film trimmer capacitors (C1406, C1412, C1418, C1428, C1430). The pins of R1207 are hidden on the drawing and assumed.
- **Current shunt R1604:** a tapped resistor on a ceramic tube, with four posts.
- **V1401 (BSV79):** a TO-18 metal can. Its leads (1 = S, 2 = D, 3 = G) are numbered differently from the BF244A symbol, so the footprint maps them.

> [!NOTE]
> Fig. 7.2 labels the relay next to R1201 as K1301 as well; it's taken to be K1201. R1806, R1810 and R1827 are in the parts list but not on the circuit diagram (Fig. 7.5); their place in the schematic follows from where they sit on this layout, and still has to be checked on a real board.

---
<!-- menu: made by a script, do not edit -->
**N1:** [Overview](README.md) · [Main sheet](MainSheet.md) · [Digital](Digital.md) · [Analog](Analog.md) · [Power](Power.md) · [Switching](Switching.md) · **PCB**
<!-- /menu -->
