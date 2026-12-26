## Copyright (C) 2026 Dethmer Kupers dkupers@gmail.com
##
## This program is free software; you can redistribute it and/or modify
## it under the terms of the GNU General Public License as published by
## the Free Software Foundation; either version 2 of the License, or
## (at your option) any later version.
##
## This program is distributed in the hope that it will be useful,
## but WITHOUT ANY WARRANTY; without even the implied warranty of
## MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
## GNU General Public License for more details.
##
## You should have received a copy of the GNU General Public License
## along with this program; if not, see http://www.gnu.org/licenses/.
##
## Decoder 'PM2528 N31' (id: pm2528_n31), stacked on 'PM2528 N30' (id: pm2528_n30).
##
## How the card works (reference numbers from the N31 schematic):
## - while DLEN1 is high, DA0 is shifted in on CLOCK (D3101, D3102: together 16 bits). The CPU sends the six
##   digits of the display in 24 clocks: D0 first, D5 last, each digit LSB first;
## - DIGIT SELECT (S3101) stops the clock after 24, 20 or 16 pulses (D3103, D3110A), so the last 16 bits
##   before that stay in the registers;
## - when DLEN1 drops, the digits go to the outputs. In C, E and G the top digit gets +5, modulo 10 (D3105);
## - the PWM DAC makes 1.024 V x N / period, with a period of 2560 (A) or 1024 (B-G) oscillator clocks.
##
## The sign, the decimal point and overload are not sent to this card. The settling time of the output filter
## (some tens of ms) is not modelled.
##

import sigrokdecode as srd

VREF = 1.024
CLOCKS = 24  # in a complete transfer

# S3101: (clocks passed, digits on the front panel, +5 on the top digit, PWM period)
SWITCH = {
    "A": (24, "D5-D2", False, 2560),
    "B": (24, "D4-D2", False, 1024),
    "C": (24, "D4-D2 +500", True, 1024),
    "D": (20, "D3-D1", False, 1024),
    "E": (20, "D3-D1 +500", True, 1024),
    "F": (16, "D2-D0", False, 1024),
    "G": (16, "D2-D0 +500", True, 1024),
}

ANN_BIT0, ANN_BIT1, ANN_DIGIT, ANN_DIGIT_USED, ANN_READING, ANN_OUTPUT, ANN_WARNING = range(7)


class Decoder(srd.Decoder):
    api_version = 3
    id = "pm2528_n31"
    name = "PM2528 N31"
    longname = "Philips PM2528 Analog Output (N31)"
    desc = "Reading and output voltage of the analog output card"
    license = "gplv2+"
    inputs = ["pm2528_n30"]
    outputs = []
    tags = ["Debug/trace", "Embedded/industrial"]
    options = (
        {
            "id": "select",
            "desc": "DIGIT SELECT (S3101)",
            "default": "A",
            "values": ("A", "B", "C", "D", "E", "F", "G"),
            "idn": "dec_pm2528_n31_opt_select",
        },
    )
    annotations = (
        ("bit0", "Bit 0"),
        ("bit1", "Bit 1"),
        ("digit", "Digit, not used by DIGIT SELECT"),
        ("digit-used", "Digit, used by DIGIT SELECT"),
        ("reading", "Reading"),
        ("output", "Output voltage"),
        ("warning", "Warning"),
    )
    annotation_rows = (
        ("bits", "Bits", (ANN_BIT0, ANN_BIT1)),
        ("digits", "Digits", (ANN_DIGIT, ANN_DIGIT_USED)),
        ("readings", "Reading", (ANN_READING,)),
        ("outputs", "Output HI", (ANN_OUTPUT,)),
        ("warnings", "Warnings", (ANN_WARNING,)),
    )

    def __init__(self):
        self.reset()

    def reset(self):
        self.ss_transfer = None  # rising edge of DLEN1, None = no transfer running
        self.bits = []  # [level, sample] of each clock in the transfer
        self.output = None  # [texts, start sample] of the running output voltage

    def start(self):
        self.out_ann = self.register(srd.OUTPUT_ANN)

    def putann(self, ss, es, ann, texts):
        self.put(ss, es, self.out_ann, [ann, texts])

    # Draw the output voltage, from the end of one transfer to the end of the next
    def draw_output(self, es):
        if self.output is not None:
            texts, ss = self.output
            self.putann(ss, es, ANN_OUTPUT, texts)
            self.output = None

    # The number that goes to the PWM counters, from the digits D0-D5
    def loaded_number(self, digits):
        clocks, _, add5, _ = SWITCH[self.options["select"]]
        reg = digits[clocks // 4 - 4 : clocks // 4]  # the last 16 bits, low digit first
        n = reg[0] + 10 * reg[1] + 100 * ((reg[2] + 5) % 10 if add5 else reg[2])
        if self.options["select"] == "A":
            n += 1000 * (reg[3] & 3)  # D3114 passes bits 0 and 1 of D5
        return n

    def used(self, digit):
        clocks = SWITCH[self.options["select"]][0]
        high = clocks // 4 - (1 if self.options["select"] == "A" else 2)
        return clocks // 4 - 4 <= digit <= high

    # DLEN1 drops: the card takes over the digits
    def finish(self, es):
        ss, bits = self.ss_transfer, self.bits
        self.ss_transfer, self.bits = None, []
        ends = [b[1] for b in bits[1:]] + [es]
        for (level, sample), end in zip(bits, ends):
            self.putann(sample, end, ANN_BIT0 + level, [str(level)])
        if len(bits) != CLOCKS:
            # What the card shows now depends on what was in its registers, so there is no value to give
            self.draw_output(es)
            self.putann(ss, es, ANN_WARNING, ["{} clocks instead of {}".format(len(bits), CLOCKS), "{} clocks".format(len(bits)), "C!"])
            return

        digits = [sum(bits[4 * d + i][0] << i for i in range(4)) for d in range(6)]
        for d, value in enumerate(digits):
            ann = ANN_DIGIT_USED if self.used(d) else ANN_DIGIT
            self.putann(bits[4 * d][1], ends[4 * d + 3], ann, ["D{} = {:X}".format(d, value), "{:X}".format(value)])
        text = "".join("{:X}".format(value) for value in reversed(digits))
        self.putann(ss, es, ANN_READING, ["Reading {}".format(text), text])
        self.draw_output(es)
        if max(digits) > 9:
            self.putann(ss, es, ANN_WARNING, ["Digit above 9: not a BCD value", "Not BCD", "BCD!"])
            return
        n = self.loaded_number(digits)
        _, legend, _, period = SWITCH[self.options["select"]]
        # A count is 0.4 mV in position A and 1 mV in the others
        volt = "{:.{}f} V".format(VREF * min(n, period) / period, 4 if period == 2560 else 3)
        self.output = [["HI = {} (N = {}, {}: {})".format(volt, n, self.options["select"], legend), "HI = " + volt, volt], es]

    def decode(self, ss, es, data):
        ptype = data[0]
        if ptype == "CLOCK":
            if self.ss_transfer is None or data[1] != 1:
                return
            if data[2] is None:  # DA0 not written yet: can't be a transfer of the firmware
                self.ss_transfer, self.bits = None, []
                return
            self.bits.append([data[2], ss])
        elif ptype == "DLEN":
            if self.ss_transfer is not None:
                self.finish(ss)
            if data[2] == 1:
                self.ss_transfer = ss
        elif ptype == "END":
            self.draw_output(ss)
