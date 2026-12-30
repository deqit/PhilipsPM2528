# Schematics
The schematics and PCB layouts of the Philips PM2528, redrawn in [KiCad](https://www.kicad.org/) 10.

**Just want to look or print?** [PM2528_Schematics.pdf](PM2528_Schematics.pdf) has all the boards in one file, with a bookmark for each board.

| Folder or file | Contents |
| - | - |
| `N1_Motherboard` to `N34_BCD-Output` | One KiCad project per board, with its schematic and PCB |
| `PM2528_System.kicad_pro` | The system sheet, which joins the boards |
| `_Fixtures/RiserCard` | The [risercard](../Manual/Tools/Risercard/README.md), which lifts a board out of the meter to measure on it |
| `_Fixtures/ReedRelay` | A [replacement](../Manual/Tools/ReedRelay/README.md) for the reed relay 5322 280 80459: a small PCB with a modern reed relay and two LEDs. Not built yet |
| `_KiCad` | The symbols, footprints and 3D models of the Philips parts. The projects need this folder, so download the whole `Schematics` folder |

The PCBs of the meter show where the parts are. They have no tracks, so you can't order a replacement board from them. Only the risercard and the replacement relay are complete with their tracks.

The [Hardware](../Manual/Hardware/README.md) part of the manual explains every board, and shows what is still open. The [preface](../README.md) has the license.
