# Risercard
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [Hardware](../../Hardware/README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [**Tools**](../README.md)<br>
**Tools:** [Overview](../README.md) · [Equipment and software](../Equipment/README.md) · **Risercard** · [DSView decoders](../DSView/README.md)<br>
**Risercard:** **Overview** · [Schematics](Schematics.md) · [PCB](PCB.md) · [Photo](Photo.md)
<!-- /menu -->

Testing the expansion boards isn't exactly convenient. They're packed in tight, so probing components is a hassle. Pulling a board out gives you access, but wiring up all the signals is basically impossible. A simple riser card was developed to solve this.

## Functions
- Designed for the expansion boards N20 ... N27 (see [Which slots](#which-slots)).
- Power LED to show there's juice (0V/‑5V) coming from the PM2528 into the riser.
- Another power LED to confirm that same juice is actually reaching the “rised” board.
- Jumpers to break all 19 signals going to and from the board.
- Pin headers so you can tap or inject those 19 signals.
- Test pins for the same job, if you prefer a quick probe.

## Signal flow
The riser plugs into a socket on the motherboard and the expansion board plugs into the riser. Every edge connector pin runs through its own jumper, with a test point on both sides of it.

```mermaid
flowchart LR
    subgraph N1["Motherboard"]
        X2x["Socket X20 ... X27"]
    end
    subgraph RIS["Risercard"]
        TPA["Pins TPA01-TPA19<br/>LED D1"]
        JP["Jumpers JP1-JP19"]
        TPB["Test loops TPB01-TPB19<br/>LED D2"]
        XR["Socket X2"]
    end
    CARD["Expansion board<br/>(N20 ... N27)"]
    X2x <-. "pins 1-19" .-> TPA
    TPA <-. "pins 1-19" .-> JP
    JP <-. "pins 1-19" .-> TPB
    TPB <-. "pins 1-19" .-> XR
    XR <-. "pins 1-19" .-> CARD
    style RIS fill:#fff3a0,color:#000
```

## Edge connector
🟦 signal · 🟧 supply / zero

The riser passes all 19 pins straight through, so their meaning depends on the slot: see the edge connector table of the card under test. The two LEDs sit on pins 1 and 2, which are supply zero and -5V in every slot from X20 to X27.

| Pin | Name | Instrument side | Jumper | Card side | Socket pins |
| -: | - | - | :-: | - | - |
| 1 | 🟧 **Supply zero** | TPA01, R1 (D1) | JP1 | TPB01, R2 (D2) | 1, 2, 3, 4 |
| 2 | 🟧 **-5V** | TPA02, D1 | JP2 | TPB02, D2 | 7, 8 |
| 3 | 🟦 Pin 3 | TPA03 | JP3 | TPB03 | 11, 12 |
| 4 | 🟦 Pin 4 | TPA04 | JP4 | TPB04 | 15, 16 |
| 5 | 🟦 Pin 5 | TPA05 | JP5 | TPB05 | 19, 20 |
| 6 | 🟦 Pin 6 | TPA06 | JP6 | TPB06 | 23, 24 |
| 7 | 🟦 Pin 7 | TPA07 | JP7 | TPB07 | 27, 28 |
| 8 | 🟦 Pin 8 | TPA08 | JP8 | TPB08 | 31, 32 |
| 9 | 🟦 Pin 9 | TPA09 | JP9 | TPB09 | 35, 36 |
| 10 | 🟦 Pin 10 | TPA10 | JP10 | TPB10 | 39, 40 |
| 11 | 🟦 Pin 11 | TPA11 | JP11 | TPB11 | 43, 44 |
| 12 | 🟦 Pin 12 | TPA12 | JP12 | TPB12 | 47, 48 |
| 13 | 🟦 Pin 13 | TPA13 | JP13 | TPB13 | 51, 52 |
| 14 | 🟦 Pin 14 | TPA14 | JP14 | TPB14 | 55, 56 |
| 15 | 🟦 Pin 15 | TPA15 | JP15 | TPB15 | 59, 60 |
| 16 | 🟦 Pin 16 | TPA16 | JP16 | TPB16 | 63, 64 |
| 17 | 🟦 Pin 17 | TPA17 | JP17 | TPB17 | 67, 68 |
| 18 | 🟦 Pin 18 | TPA18 | JP18 | TPB18 | 71, 72 |
| 19 | 🟦 Pin 19 | TPA19 | JP19 | TPB19 | 75, 76 |

The socket has a 2.54 mm pitch, half the pitch of the Philips edge connector, so each contact strip of the card touches two socket pins. Both are wired; the pins in between are not connected.

## Which slots
The riser is designed for the expansion boards N20 ... N27: their slots (X20 ... X27) carry supply zero and -5V on pins 1 and 2, so both power LEDs work. Some cards don't use pin 2 themselves, but the slot still supplies it.

| Board | Use the riser? | Why |
| - | :-: | - |
| N20 ... N27 | ✅ | Designed for these. Both power LEDs work. |
| N30 Galvanic separation | ⚠️ | Pins 1 and 2 carry **DA0** and **DA1**, not the supply. The empty riser can be used as a tap; with N30 in it, disconnect the LEDs first. See [N30 in socket X30](#n30-in-socket-x30). |
| N31 Analog output | ⚠️ | Works, but pin 2 is not connected in this slot, so the power LEDs stay dark. |
| N32, N34 | – | No edge connector socket, so the riser doesn't fit. |

### N30 in socket X30
In X30 the supply is on other pins: supply zero on pin 11 and -5V on pin 12. The power LEDs, with their 470 Ω resistors, sit between **DA0** (pin 1) and **DA1** (pin 2).

- **Empty riser, as a tap for a logic analyser:** works without changes. Without N30 nothing drives **DA0**, so the LEDs do no harm. They stay dark, which says nothing about the supply. Use TPA12 as the ground for the CPU side, not TPA02. The connections are on the [DSView decoders](../DSView/Connecting.md) page.
- **Resistor with the empty riser:** fit 4.7 to 10 kΩ between TPA16 (**D6**) and TPA11 (supply zero). Without N30 the CPU can read the option strap as 0, and then the meter measures in High Speed Mode (HSM). Remove the resistor when N30 goes in. See [The resistor on D6](../DSView/Connecting.md#the-resistor-on-d6).
- **Riser with N30 in it:** lift one leg of **R1** and one of **R2** first. Otherwise an LED conducts when **DA0** is 1 and **DA1** is 0, and the two lines pull each other to a wrong level. That disturbs reading from N32 and the loop-back of [test 7](../../CustomFirmware/dIAG28/Test07.md). Removing JP1 and JP2 is no solution: it interrupts **DA0** and **DA1**, and D2 stays connected between them on the card side.

> [!WARNING]
> Pins 1-8 of X30 belong to the outguard side, pins 11-19 to the measuring circuit. Don't connect probe grounds to both sides at the same time: that bridges the isolation.

> [!NOTE]
> The part about the riser with N30 in it follows from the schematics. It has not been tested on a meter.

---
<!-- menu: made by a script, do not edit -->
**Risercard:** **Overview** · [Schematics](Schematics.md) · [PCB](PCB.md) · [Photo](Photo.md)
<!-- /menu -->
