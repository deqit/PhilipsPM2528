# Firmware
The original firmware of the Philips PM2528, and the testroms made for this project.

| Folder or file | Contents | In the manual |
| - | - | - |
| `Philips` | The dumps of the two EPROMs, 2514.5 (D1810) and 2515.6 (D1813) | [Philips firmware](../Manual/PhilipsFirmware/README.md) |
| `Philips/Ghidra` | The disassembly with comments, as a Ghidra project | [Ghidra](../Manual/Tools/Equipment/Ghidra.md) |
| `Custom/dIAG28` | The dIAG28 Testrom: finds faults in the digital part | [dIAG28 Testrom](../Manual/CustomFirmware/dIAG28/README.md) |
| `Custom/cAL28` | The cAL28 Testrom: checks and adjusts the analog part | [cAL28 Testrom](../Manual/CustomFirmware/cAL28/README.md) |
| `Custom/_common` | Code that both testroms use | |
| `PM2528OneromConfig.json`, `FlashFirmware.ps1` | The configuration for a One ROM with all the firmwares, and the script that programs it | [One ROM](../Manual/Tools/Equipment/OneRom.md) |

**Just want to use a testrom?** You don't have to assemble anything: the `.bin` files are ready to program. Each firmware is a pair of 2 KB EPROMs: `_lo` goes into socket D1810 and `_hi` into D1813. [Which one to use](../Manual/CustomFirmware/README.md#which-one-to-use) helps you choose.

The Philips firmware is © Philips. The testroms have the MIT License; see the [preface](../README.md#license).
