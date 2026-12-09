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
- My own test firmware (DEQIT test ROM), for testing the boards with a signature analyser (work in progress)
- Logic analyzer captures (DSView) and scope screenshots
- Data sheets of the components and photos of the boards
- Deepdive: an explanation of how everything works, board by board

Everything you find here is work-in-progress. It might be incomplete, and some parts may not be 100% accurate yet. If you spot something interesting or catch an error, feel free to drop me a message (see [Contact](#contact)).

# The components
### Overview
- See [PM2528 Overview](Deepdive/Overview/README.md "A very broad overview")
### Motherboard, display and firmware
- See [Motherboard (N1)](Deepdive/N1/README.md "Motherboard (N1)")
- See [Display Unit (N2)](Deepdive/N2/README.md "Display Unit (N2)")
- See [Firmware: memory, I/O and ports](Deepdive/Firmware/README.md "Firmware: memory, I/O and ports")
### Risercard
- See [PM2528 Risercard](Deepdive/Risercard/README.md "A Risercard for testing the Expansionboards")
### ADC
- See [ADC Overview](Deepdive/ADC/README.md "The ADC in more detail")
- See [ADC Control (Expansionboard N20)](Deepdive/N20/README.md "ADC Control (Expansionboard N20)")
- See [ADC Analog (Expansionboard N21)](Deepdive/N21/README.md "ADC Analog (Expansionboard N21)")
### DC and resistance
- See [DC Amplifier (Expansionboard N22)](Deepdive/N22/README.md "DC Amplifier (Expansionboard N22)")
- See [Current Source (Expansionboard N23)](Deepdive/N23/README.md "Current Source (Expansionboard N23)")
### AC
- See [AC Amplifier (Expansionboard N24)](Deepdive/N24/README.md "AC Amplifier (Expansionboard N24)")
- See [RMS Converter (Expansionboard N25)](Deepdive/N25/README.md "RMS Converter (Expansionboard N25)")
- See [HF Unit (Expansionboard N26)](Deepdive/N26/README.md "HF Unit (Expansionboard N26)")
- See [Peak Detector (Expansionboard N27)](Deepdive/N27/README.md "Peak Detector (Expansionboard N27)")
### Outguard
- See [Galvanic Separation (Expansionboard N30)](Deepdive/N30/README.md "Galvanic Separation (Expansionboard N30)")
- See [Analog Output (Expansionboard N31)](Deepdive/N31/README.md "Analog Output (Expansionboard N31)")
- See [IEC-Bus Interface (Expansionboard N32)](Deepdive/N32/README.md "IEC-Bus Interface (Expansionboard N32)")
- See [BCD Output (Expansionboard N34)](Deepdive/N34/README.md "BCD Output (Expansionboard N34)")

# License
Everything I made myself is free to use: copy it, change it, build on it and enjoy it as much as you like. I'd appreciate a reference to the [GitHub page of this project](https://github.com/deqit/PhilipsPM2528); if you copy my work, please put a link to it next to the copy.

- **Documentation, Deepdive pages, images, captures, schematics and PCB layouts:** [Creative Commons Attribution 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), full text in [LICENSE](LICENSE). You may share and adapt them for any purpose, also commercially, as long as you give credit (© Dethmer, DEQIT), link to this project and say if you made changes.
- **Code (the DEQIT test ROM in `Firmware/DEQITTestrom`):** [MIT License](https://opensource.org/licenses/MIT), see [Firmware/DEQITTestrom/LICENSE](Firmware/DEQITTestrom/LICENSE).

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
