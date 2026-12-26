# Reviving a Philips PM2528 Digital Multimeter
Picked up this vintage multimeter a while back. Half-functional, no manuals, and full of mystery. Perfect!

It’s built around an Intel 8035 microcontroller and packed with analog boards. There wasn’t a complete service manual anywhere, so I decided to dive in myself. This project's become a learning experience in hardware reverse engineering, firmware disassembly, and documentation.

Also see https://hackaday.io/project/203720-reviving-a-philips-pm2528-digital-multimeter

# The project
The goal of this project is fixing the multimeter. Well... maybe not really. In real life, the road towards that goal is much more interesting. And I'm documenting everything I found along the way.

In this repository you'll find:
- Original Philips documentation: the service manual, owner's manual, programming manual and the signature-analysis guide (at least, what I could find, unfortunately in lo-res)
- The firmware: dumps of both EPROMs (2514.5 and 2515.6), disassembled and fully annotated in Ghidra
- Schematics (KiCad) of every board, plus a system sheet that joins them
- PCB layouts (KiCad), with 3D views
- KiCad libraries: symbols, footprints and 3D models for the Philips-specific parts
- Schematic/PCB of a risercard, for testing the expansionboards
- My own test firmware ([dIAG28 Testrom](Deepdive/dIAG28/README.md)), for testing the boards with a signature analyser
- My own calibration firmware ([cAL28 Testrom](Deepdive/cAL28/README.md)), for checking and adjusting the analog boards; it has tests for N20 to N25 and the motherboard N1
- Logic analyzer captures (DSView) and scope screenshots
- Data sheets of the components and photos of the boards
- [Deepdive](Deepdive/README.md): an explanation of how everything works, board by board

Everything you find here is work-in-progress. It might be incomplete, and some parts may not be 100% accurate yet. If you spot something interesting or catch an error, feel free to drop me a message (see [Contact](#contact)).

# The components
- Start with the [PM2528 Overview](Deepdive/Overview/README.md "A very broad overview")
- Then dive into the [Deepdive](Deepdive/README.md "How everything works, board by board"): motherboard, display, firmware and every expansionboard
- See [PM2528 Risercard](Deepdive/Risercard/README.md "A Risercard for testing the Expansionboards") for testing the expansionboards outside the meter

# License
Everything I made myself is free to use: copy it, change it, build on it and enjoy it as much as you like. I'd appreciate a reference to the [GitHub page of this project](https://github.com/deqit/PhilipsPM2528); if you copy my work, please put a link to it next to the copy.

- **Documentation, Deepdive pages, images, captures, schematics and PCB layouts:** [Creative Commons Attribution 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), full text in [LICENSE](LICENSE). You may share and adapt them for any purpose, also commercially, as long as you give credit (© Dethmer, DEQIT), link to this project and say if you made changes.
- **Code (the dIAG28 Testrom in `Firmware/Custom/dIAG28`, the cAL28 Testrom in `Firmware/Custom/cAL28`, and their shared code in `Firmware/Custom/_common`):** [MIT License](https://opensource.org/licenses/MIT), see [Firmware/Custom/dIAG28/LICENSE](Firmware/Custom/dIAG28/LICENSE) and [Firmware/Custom/cAL28/LICENSE](Firmware/Custom/cAL28/LICENSE).
- **DSView decoder PM2528 SA (`Data/DSView/Decoders/pm2528-sa`):** [GNU General Public License, version 2 or later (GPL-2.0-or-later)](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html), as stated in the header of `pd.py`. It's based on the libsigrokdecode 'Signature' decoder (© 2019 Shirow Miura), so it keeps that decoder's license.
- **DSView decoders PM2528 N30, N31, N32 and N34 (`Data/DSView/Decoders/pm2528-N30`, `pm2528-N31`, `pm2528-N32` and `pm2528-N34`):** also GPL-2.0-or-later, as stated in the headers of their `pd.py`.

This covers my own work only. The third-party material listed under [Legal notice](#legal-notice) keeps its own copyright. The Ghidra project holds the Philips firmware: my annotations are covered by CC BY 4.0, the firmware itself isn't.

# Legal notice
This is a private, non-commercial hobby project. I'm not affiliated with Philips, Fluke or any other company mentioned here. Philips and all other product and company names are trademarks of their respective owners; I use them only to identify the equipment.

I respect copyright. Some material in this repository is not mine: the original Philips documentation and the firmware dumps of the EPROMs (© Philips), the component data sheets (© their manufacturers) and photos made by others (credited where they're stored). I include them only to preserve this instrument and to explain how it works, because they're hard to find and the instrument is no longer made or supported.

If you own the rights to any of this material and want it removed, please let me know (see [Contact](#contact)). I'll remove it as soon as possible, no questions asked.

Everything here is provided as is, without any warranty. This instrument works with mains voltage and can measure dangerous voltages: if you work on one, you do so at your own risk.

# Contact
Found an error, have a question, or own a PM2528 yourself? I'd like to hear from you:
- Open an issue on [GitHub](https://github.com/deqit/PhilipsPM2528/issues) (preferred)
- Leave a comment on the [Hackaday project page](https://hackaday.io/project/203720-reviving-a-philips-pm2528-digital-multimeter)
