# Motherboard (N1)
<!-- menu: made by a script, do not edit -->
**Manual:** [Preface](../../../README.md) · [Instrument](../../Instrument/README.md) · [**Hardware**](../README.md) · [Philips firmware](../../PhilipsFirmware/README.md) · [Custom firmware](../../CustomFirmware/README.md) · [Tools](../../Tools/README.md)<br>
**Hardware:** [Overview](../README.md) · **N1** · [N2](../N2/README.md) · [ADC](../ADC/README.md) · [N20](../N20/README.md) · [N21](../N21/README.md) · [N22](../N22/README.md) · [N23](../N23/README.md) · [N24](../N24/README.md) · [N25](../N25/README.md) · [N26](../N26/README.md) · [N27](../N27/README.md) · [N30](../N30/README.md) · [N31](../N31/README.md) · [N32](../N32/README.md) · [N34](../N34/README.md)<br>
**N1:** **Overview** · [Main sheet](MainSheet.md) · [Digital](Digital.md) · [Analog](Analog.md) · [Power](Power.md) · [Switching](Switching.md) · [PCB](PCB.md)
<!-- /menu -->

The motherboard holds everything that isn't on an expansion board or the display: the power supply, the CPU, the relays that route the input signals, and the sockets for all expansion boards.

## Functions
- Power supply: all supply rails, plus a separate isolated supply for the outguard boards
- Input terminals, input divider, current shunts and overload protection
- The input and feedback networks of the AC amplifier (N24)
- The CPU (P8035), the firmware EPROMs and the decoding logic
- The ADC counter, read by the CPU after each conversion
- Three I/O expanders (8243) that drive the 43 relays (27 here, the others on the cards) and read some status lines
- The ADC input multiplexer, which selects the signal for the ADC
- Interrupts (keys, IEC bus, external start), watchdog and mains synchronisation
- Sockets X20-X31 for the expansion boards, and X1901 for the flat cable of the IEC or BCD option

## Signal flow
The cards and the display unit plug into sockets and connectors on the motherboard, and all traffic between them runs over the motherboard.

```mermaid
flowchart LR
    IN(["Input terminals<br/>V/Ω, A, 0, probe"])
    subgraph N1["Motherboard N1"]
        REL["Input relays<br/>divider, shunts"]
        MUX["ADC input mux<br/>D1101"]
        CNT["Counter<br/>D1806"]
        CPU["CPU P8035<br/>EPROM D1810/D1813"]
        EXP["Expanders<br/>D1701-D1703"]
        XS["Sockets<br/>X22-X27"]
        XA["Sockets<br/>X20, X21"]
        X201["Connector<br/>X201"]
        X30["Socket<br/>X30"]
        XO["Socket X31<br/>header X1901"]
    end
    CARDS["Signal cards<br/>N22-N27"]
    ADC["ADC<br/>N20, N21"]
    N2(["Display / keys<br/>N2"])
    N30["Galvanic separation<br/>N30"]
    OPT(["Options<br/>N31, N32 or N34"])
    IN --> REL
    REL <--> XS
    XS <--> CARDS
    XS --> MUX
    EXP --> XS
    MUX --> XA
    XA <--> ADC
    XA <--> CNT
    XA <--> CPU
    CNT --> CPU
    CPU --> EXP
    EXP --> REL
    EXP --> MUX
    CPU <--> X201
    X201 <--> N2
    CPU <--> X30
    X30 <--> N30
    X30 <--> XO
    XO <--> OPT
    style N1 fill:#fff3a0,color:#000
```

The firmware side of all this (port bits, addresses, internal memory) is described on the [Philips firmware](../../PhilipsFirmware/README.md) pages.

## Testing
- [Test 0](../../CustomFirmware/dIAG28/Test00.md) (dIAG28): the CPU and port P1
- [Test 4](../../CustomFirmware/dIAG28/Test04.md) (dIAG28): the port expanders and the relay lines
- [Test 5](../../CustomFirmware/dIAG28/Test05.md) (dIAG28): the mains sync, the watchdog and the ADC TEST switch
- [Test 6](../../CustomFirmware/dIAG28/Test06.md) (dIAG28): the interrupts
- [Test 12](../../CustomFirmware/dIAG28/Test12.md) (dIAG28): the address lines of the CPU
- [Test N1](../../CustomFirmware/cAL28/TestN01.md) (cAL28): the DC input divider and the current ranges
- [Test N24](../../CustomFirmware/cAL28/TestN24.md) (cAL28): the AC trimmers
- [Relay test](../../CustomFirmware/cAL28/TestRelays.md) (cAL28): all relays one by one

---
<!-- menu: made by a script, do not edit -->
**N1:** **Overview** · [Main sheet](MainSheet.md) · [Digital](Digital.md) · [Analog](Analog.md) · [Power](Power.md) · [Switching](Switching.md) · [PCB](PCB.md)
<!-- /menu -->
