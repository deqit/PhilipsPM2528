# Motherboard (N1) · Digital sheet
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · [**N1**](README.md) · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N1:** [Overview](README.md) · [Main sheet](MainSheet.md) · **Digital** · [Analog](Analog.md) · [Power](Power.md) · [Switching](Switching.md) · [PCB](PCB.md)
<!-- /menu -->

> [!NOTE]
> The schematics were redrawn in KiCad, based on the Philips documentation and the reference card. You'll find the KiCad files in other parts of this repo.

## Full schematic
![N1 Schematics Digital](assets/N1_Schematics_Digital.png "N1 Schematics - Digital")

## Local signals
The signals to the other sheets are the hierarchical labels in the "Sheet interface" box. These are the local ones, followed by the sheet-interface signals that have a test point on this sheet. The test points sit around the CPU D1809 (see the [PCB](PCB.md)).

| Function | Netname | Description | Testpoint |
| - | - | - | - |
| **Data bus** | DB0-DB7 | CPU data bus: address latch, EPROMs, counter, status port | |
| **Address** | A0-A7, P20-P22 | Low address byte from the latch; P20-P22 are A8-A10 | |
| **Bus control** | ALE, /PSEN, /RD, /WR | Strobes of the CPU | TP1008 (ALE), TP1010 (/PSEN), TP1011 (/RD), TP1009 (/WR) |
| | /ALE | ALE inverted by D1808B: the clock of the address latch D1804/D1805 | |
| **EPROM enables** | x/D1810OE, x/D1813OE | From D1815A/B; each drives /CE and /OE of its EPROM | |
| **Interrupt** | /INT, /INT0, ENI, /WDTO | Interrupt to the CPU, interrupt source flag, its reset, watchdog time-out | TP1012 (/INT) |
| **Reset** | /RESET | Power-on reset of the CPU (C1805, V1803) | TP1001 (/RESET) |
| **CFI** | SCFI, /CFI | Crest-factor overload from N24, latched; read by the CPU through D1703 | |
| **ADC control** (interface) | SRUP | Start Ramp-Up, from the CPU to N20; also the round marker of the [dIAG28 Testrom](../../CustomFirmware/dIAG28/SignatureAnalysis.md) | TP1004 (SRUP) |
| | XC20 | Counter-overflow pulse from N20 to T1 of the CPU; the trigger-button line of the testrom | TP1013 (XC20) |
| | N20_CP | ADC clock to N20, selected by S1801A (see [CP selection](#cp-selection)) | TP1002 (CP) |
| **Expanders** (interface) | PROG | Strobe of the 8243 expanders | TP1005 (PROG) |
| **Supply** (interface) | -5V | Logic supply, logic 0 | TP1003, TP1006 (-5V) |
| | GND2 | Logic ground, 0 V = logic 1 | TP1007 (GND2) |

## Sections
The [CPU](#cpu-p8035) runs from the [Address latch and program memory](#address-latch-and-program-memory-2-x-2716). The [Peripheral select](#peripheral-select) picks the I/O expander, the [Counter](#counter) holds the ADC result and the [Memory read decoding](#memory-read-decoding) makes the read strobes. The [Interrupt controller](#interrupt-controller) combines the key, [External start](#external-start) and watchdog interrupts. [CP selection](#cp-selection) sets the ADC clock for 50 or 60 Hz, the [Mains sync and status port](#mains-sync-and-status-port) lets the CPU start each conversion in step with the mains, and the [CFI latch](#cfi-latch) remembers a crest-factor overload. Two resistors give the data lines to N30 a defined level ([PullUps for N30](#pullups-for-n30)).

### CPU (P8035)
- **D1809 (P8035):** an 8048 without on-chip ROM, running at 6 MHz (crystal B1802, 2.5 µs per instruction cycle). It has 64 bytes of internal RAM and no external RAM. C1805/V1803 make the power-on reset; the open jumper JP2 sits across C1805.
- **Port 1** carries the ADC control lines (**AZ**, **SAZ**, **SRUP**, **HSM** (High Speed Mode), **POL**), the watchdog trigger (**WDOG**) and the interrupt lines (**ENI**, **/INT0**).
- **Port 2:** P20-P23 are the expander bus and the high address bits, P24-P27 the device select.
- **T0** outputs the 2 MHz clock (6 MHz / 3) for the ADC, **T1** counts the overflow pulses (**XC20**) of the ADC counter.
- D1808B inverts ALE for the address latch (**/ALE**; ALE itself is on test pin TP1008). R1810 (12k1 to ▽2) pulls its LS-TTL output up to a proper CMOS high level, as R1811, R1812 and R1814 do on the other D1808 outputs. (R1810 is not on Fig 7.5; its place follows from the component layout and is still to be checked on the board.)
- The small violet values on the Port 1 lines are the signatures of test 0 of the [dIAG28 Testrom](../../CustomFirmware/dIAG28/Test00.md#expected-signatures), measured at the CPU pins: 16 clocks per round on **PROG**, no QUAL (logic 1 = `UP73`).

![N1 CPU](assets/N1_Section_CPU.png "N1 CPU (P8035)")

### Address latch and program memory (2 x 2716)
- **D1804 / D1805 (HEF40175):** the address latch. These are edge-triggered flip-flops, clocked through D1808B by the inverted ALE: on the falling edge of ALE they take the low address byte (A0-A7) from the data bus and hold it for the rest of the cycle. So A0-A7 change just after ALE falls, about 100 ns later, not while ALE is high as with a transparent latch.
- **D1810 / D1813 (2716):** the firmware, 2 × 2 KB. D1810 holds 2514.5 (0x000-0x7FF), D1813 holds 2515.6 (0x800-0xFFF). P20-P22 are address lines A8-A10; P23 acts as A11 and selects one of the two, through **x/D1810OE** / **x/D1813OE** from the [Memory read decoding](#memory-read-decoding).
- The small violet values on the address pins of D1810 are the signatures of test 12, the free run, of the [dIAG28 Testrom](../../CustomFirmware/dIAG28/Test12.md#expected-signatures): 64 clocks per round on **ALE**, no QUAL (logic 1 = `A70F`). The addresses are the same on D1813.

![N1 Address latch and program memory](assets/N1_Section_AddressMemory.png "N1 Address latch and program memory")

### Peripheral select
The upper four bits of port 2 select which I/O expander the CPU talks to. D1803A (HEF4556) decodes P26/P27 into **/PS1** and **/PS2** for the display unit N2, and enables the **PROG** strobe (**EXP_PROG**) for the motherboard. D1803B decodes P24/P25 into the chip selects of D1701, D1702 and D1703.

![N1 Peripheral Select](assets/N1_Section_PeripheralSelect.png "N1 Peripheral select")

### Counter
D1806 (HEF4737) is a 4½-decade counter. It counts the clock pulses (**CPC**) that N20 lets through during the ramp-down phase, so its contents are the result of a conversion. Its overflow (**C20000**) goes to N20, the overflow pulses (**XC20**) go to T1 of the CPU. The CPU reads the digits as external memory 0x00-0x04. Its test input T (pin 9) is held low through R1827 (5k11) rather than directly; R1827 is not on Fig 7.5, its place follows from the component layout (still to be checked on the board).

![N1 Counter](assets/N1_Section_Counter.png "N1 ADC counter")

### Interrupt controller
The CPU has a single interrupt input. Three sources share it:
- **Keys:** pressing a key on N2 pulls **/INTX** low. D1814B buffers it and clocks D1811A.
- **External start and IEC bus:** see [External start](#external-start). B1801 sets D1816B (through D1808C), which pulls **/INT0** (P1.7) low. The CPU checks P1.7 to see which kind of interrupt it got, and clears D1816B with a pulse on **ENI** (P1.6).
- **Watchdog:** D1807A (HEF4528) is a retriggerable one-shot. The firmware pulses **WDOG** (P1.5) every 10 ms. If the pulses stop, **/WDTO** (the ~Q output, pin 7) goes to logic 1 after about 7.4 s, which also causes an interrupt. D1814 inverts it, so the firmware sees bit D5 = 0 at address 0x20 and restarts itself. A **WDOG** pulse restarts the one-shot on its rising edge, and **/WDTO** drops back to logic 0 at once.

D1817A (AND) combines the sources into **/INT** for the CPU, through R1813.

![N1 Interrupt](assets/N1_Section_Interrupt.png "N1 Interrupt controller")

### External start
The rear EXT START BNC (X6 on the [main sheet](MainSheet.md#io-backpanel), here the sheet input **EXT_Start**; through R1901, C1903 and V1903, on the outguard supply +5VOG) and the **REM_Start** line (STDO in the Philips drawings) of the IEC board N32 or the BCD board N34 (from X1901, straight to the LED) share optocoupler B1801, so they're isolated from the measuring circuit. Its output goes to the [Interrupt controller](#interrupt-controller).

![N1 External start](assets/N1_Section_ExternalStart.png "N1 External start")

### CP selection
S1801A (50/60 Hz) selects the clock for the ADC (**CP**). At 50 Hz it's T0 (2 MHz); at 60 Hz it's the crystal divided by two by D1816A, with a 4.8 MHz crystal. Either way the ramp-up phase takes exactly 5 mains periods, so mains hum averages out.

![N1 CP selection](assets/N1_Section_CPSelection.png "N1 CP selection")

### Memory read decoding
- **EPROM select:** D1815A/B combine **/PSEN** with P23 (and its inverse from D1808E) into **x/D1810OE** and **x/D1813OE**.
- **IORD** is the I/O read strobe: **/RD** low and **/DH_SAMPLE** high. The counter, the status port and N30 use it.
- With **/DH_SAMPLE** low, a `MOVX` read goes to the EPROMs instead, so the CPU could read its own program as data (probably meant for a checksum). The firmware never uses this.

![N1 Memory Decoding](assets/N1_Section_MemoryDecoding.png "N1 Memory read decoding")

### Mains sync and status port
- V1801/V1802 (cathodes on the winding TR1.13/TR1.15) give A1801's + input a negative full-wave voltage (filtered by R1803/C1801) that comes back to about 0 V at every zero crossing of the mains.
- R1805 (51k1 to -5 V) and R1806 (511 to ▽2) hold the - input at about -50 mV. So A1801 (LM311) gives a short pulse at every zero crossing, twice per mains period. Fig 7.5 draws the - input straight to ▽2, which would leave R1805 without a purpose and the comparator without a threshold; R1806's place follows from the component layout (still to be checked on the board).
- D1807B (one-shot) and D1811B (flip-flop, dividing by two) make two phase signals, which D1817C/D turn into **D7** and **D6**.
- The firmware waits for one of them before each conversion, so every conversion starts at the same point of the mains period. It alternates between the two phases on successive conversions.
- **D1814A (HEF40098)** puts these on the data bus when the CPU reads address 0x20, together with **/WDTO** (D5, inverted: 0 = time-out) and the ADC TEST switch S1801B (D4).

![N1 Mains Sync](assets/N1_Section_MainsSync.png "N1 Mains sync and status port")

### CFI latch
D1801C/D (74LS02) form a set-reset flip-flop. **SCFI** (the crest-factor indicator of N24, through R1825/V1808 on the main sheet) sets it, **SAZ** (P1.1, start of auto-zero) clears it. The output **/CFI** goes to D1703 P43, where the CPU reads it.

![N1 CFI latch](assets/N1_Section_CFILatch.png "N1 CFI latch")

### PullUps for N30
R1817 and R1818 (51k1) tie DB7 and DB6 to ▽2. These two data lines also go to the galvanic separation N30 (its read buffer), so they have a defined level when nothing drives them. ▽2 is the high rail of the -5 V logic, so in logic terms these resistors pull the lines to 1.

![N1 PullUps for N30](assets/N1_Section_PullupsN30.png "N1 PullUps for N30")

---
<!-- menu: made by a script, do not edit -->
**N1:** [Overview](README.md) · [Main sheet](MainSheet.md) · **Digital** · [Analog](Analog.md) · [Power](Power.md) · [Switching](Switching.md) · [PCB](PCB.md)
<!-- /menu -->
