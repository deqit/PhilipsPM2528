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


## Decoder 'PM2528 N34' (id: pm2528_n34), stacked on 'PM2528 N30' (id: pm2528_n30).
##
## How the card works (reference numbers from the N34 schematic):
## - each SAA1060 takes a word of 18 clocks while its DLEN line is high: a leading 0, 16 data bits (LSB first)
##   and a 1 that selects latch A. The first CLOCK with that DLEN low loads the word;
## - DLEN2 (D3404): the digits D0-D3. DLEN3 (D3401): D4, D5 with overload, polarity, function and range;
## - blanked digits stay 1111. With overload the top digit on the socket is 1010;
## - the falling edge of DLEN3 starts D3406: about 40 us later PRINT goes low for about 900 us.
##
## The CPU sends the decimal point and the unit to the display only, not to this card. They follow from the function
## and the range, so this decoder adds them with the values of the firmware (ShowDecimalPointAndSign, 0x032C).
##
## With an IEC board (N32) the CPU uses the same select lines for another protocol. That traffic is not a reading.
##

import sigrokdecode as srd

WORD = 18  # clocks in an SAA1060 word

# D3406A and D3406B
PRINT_DELAY = 40e-6
PRINT_WIDTH = 900e-6

# Function code -> (name, table in RANGES)
FUNCTIONS = (
    ("V DC+AC", "V"),
    ("Ohm", "R"),
    ("A DC+AC", "A"),
    ("A DC", "A"),
    ("V AC or Vhf", "V"),
    ("V DC", "V"),
    ("Temperature", "T"),
    ("Vpeak", "V"),
)

# Range number -> (range, unit, digits after the decimal point). The range code is 9 - range number.
RANGES = {
    "V": {3: ("200 mV", "mV", 3), 4: ("2000 mV", "mV", 2), 5: ("20 V", "V", 4), 6: ("200 V", "V", 3), 7: ("2000 V", "V", 2)},
    "R": {
        0: ("200 Ohm", "Ohm", 3), 1: ("2000 Ohm", "Ohm", 2),
        2: ("20 kOhm", "kOhm", 4), 3: ("200 kOhm", "kOhm", 3), 4: ("2000 kOhm", "kOhm", 2),
        5: ("20 MOhm", "MOhm", 4), 6: ("200 MOhm", "MOhm", 3), 7: ("2000 MOhm", "MOhm", 2),
    },
    "A": {
        1: ("2 uA", "uA", 5), 2: ("20 uA", "uA", 4), 3: ("200 uA", "uA", 3), 4: ("2000 uA", "uA", 2),
        5: ("20 mA", "mA", 4), 6: ("200 mA", "mA", 3), 7: ("2000 mA", "mA", 2),
    },
    "T": {7: ("Temperature", "degC", 2)},
}

# Polarity bits 4 and 2 (bits 1 and 8 are always 1) -> (sign, name)
POLARITY = {(0, 1): ("+", "1011 (+)"), (1, 0): ("-", "1101 (-)"), (1, 1): ("", "1111 (none)")}

(
    ANN_BIT0, ANN_BIT1, ANN_LOAD,
    ANN_DIGIT, ANN_BLANK,
    ANN_POLARITY, ANN_FUNCTION, ANN_RANGE,
    ANN_READING, ANN_OVERLOAD,
    ANN_PRINT,
    ANN_WARNING,
) = range(12)


def number(bits):
    return sum(b << i for i, b in enumerate(bits))


class Decoder(srd.Decoder):
    api_version = 3
    id = "pm2528_n34"
    name = "PM2528 N34"
    longname = "Philips PM2528 BCD Output (N34)"
    desc = "Reading, codes and PRINT pulse of the BCD output card"
    license = "gplv2+"
    inputs = ["pm2528_n30"]
    outputs = []
    tags = ["Debug/trace", "Embedded/industrial"]
    annotations = (
        ("bit0", "Bit 0"),
        ("bit1", "Bit 1"),
        ("load", "Load clock"),
        ("digit", "Digit"),
        ("blank", "Blanked digit"),
        ("polarity", "Polarity code"),
        ("function", "Function code"),
        ("range", "Range code"),
        ("reading", "Reading"),
        ("overload", "Overload"),
        ("print", "PRINT pulse (low)"),
        ("warning", "Warning"),
    )
    annotation_rows = (
        ("bits", "Bits", (ANN_BIT0, ANN_BIT1, ANN_LOAD)),
        ("fields", "Digits and codes", (ANN_DIGIT, ANN_BLANK, ANN_POLARITY, ANN_FUNCTION, ANN_RANGE)),
        ("readings", "Reading", (ANN_READING, ANN_OVERLOAD)),
        ("print", "PRINT", (ANN_PRINT,)),
        ("warnings", "Warnings", (ANN_WARNING,)),
    )

    def __init__(self):
        self.reset()

    def reset(self):
        self.samplerate = None
        self.line = None  # the DLEN line of the running word (2 or 3), None = no word running
        self.ss_word = None  # rising edge of that line
        self.bits = []  # [level, sample] of each clock in the word
        self.pending = None  # (line, 16 bits, start of the word): complete, waiting for the load clock
        self.low = None  # the 16 bits in D3404, None = no new word since the last reading
        self.output = None  # [annotation class, texts, start sample] of the running reading

    def start(self):
        self.out_ann = self.register(srd.OUTPUT_ANN)

    def metadata(self, key, value):
        if key == srd.SRD_CONF_SAMPLERATE:
            self.samplerate = value

    def putann(self, ss, es, ann, texts):
        self.put(ss, es, self.out_ann, [ann, texts])

    def warn(self, ss, es, *texts):
        self.putann(ss, es, ANN_WARNING, list(texts))

    # Draw the reading, from the load clock to the load clock of the next one
    def draw_output(self, es):
        if self.output is not None:
            ann, texts, ss = self.output
            self.putann(ss, es, ann, texts)
            self.output = None

    # The DLEN line drops: check the word, as the SAA1060 does
    def finish(self, es):
        line, ss, bits = self.line, self.ss_word, self.bits
        self.line, self.bits = None, []
        if not bits:  # the CPU pulses DLEN2 before it reads DA1
            return
        ends = [b[1] for b in bits[1:]] + [es]
        for (level, sample), end in zip(bits, ends):
            self.putann(sample, end, ANN_BIT0 + level, [str(level)])
        if len(bits) != WORD:
            self.warn(ss, es, "{} clocks instead of {}".format(len(bits), WORD), "{} clocks".format(len(bits)), "C!")
            return
        if bits[0][0] != 0 or bits[-1][0] != 1:
            self.warn(ss, es, "Not a word for latch A: it has to start with 0 and end with 1", "Not for latch A", "W!")
            return
        data = [b[0] for b in bits[1:-1]]
        self.pending = (line, data, ss)

        # The fields: number of the first and the last data bit -> samples
        def field(first, last, ann, texts):
            self.putann(bits[first + 1][1], ends[last + 1], ann, texts)

        for d in range(4 if line == 2 else 1):
            value = number(data[4 * d : 4 * d + 4])
            name = "D{}".format(d if line == 2 else 4)
            if value == 15:
                field(4 * d, 4 * d + 3, ANN_BLANK, [name + " = 1111 (blank)", name + " blank", "F"])
            else:
                field(4 * d, 4 * d + 3, ANN_DIGIT, ["{} = {:X}".format(name, value), "{:X}".format(value)])
        if line == 3:
            if data[6]:
                field(4, 6, ANN_DIGIT, ["D5 = 1010 (overload)", "D5 = OL", "OL"])
            else:
                value = number(data[4:6])
                field(4, 6, ANN_DIGIT, ["D5 = {}".format(value), str(value)])
            sign, name = POLARITY.get((data[8], data[7]), ("?", "1001 (not valid)"))
            field(7, 8, ANN_POLARITY, ["Polarity " + name, name, sign or "none"])
            code = number(data[9:12])
            field(9, 11, ANN_FUNCTION, ["Function {} ({})".format(code, FUNCTIONS[code][0]), FUNCTIONS[code][0], str(code)])
            code = number(data[12:16])
            entry = RANGES[FUNCTIONS[number(data[9:12])][1]].get(9 - code)
            name = entry[0] if entry else "not valid"
            field(12, 15, ANN_RANGE, ["Range {} ({})".format(code, name), name, str(code)])

    # The load clock: the word goes to the outputs
    def load(self, ss, es):
        line, data, ss_word = self.pending
        self.pending = None
        self.putann(ss, es, ANN_LOAD, ["Load D3404" if line == 2 else "Load D3401", "Load", "L"])
        if line == 2:
            self.low = data
            return
        low, self.low = self.low, None
        self.draw_output(ss)
        if low is None:
            self.warn(ss_word, es, "DLEN3 word without a new DLEN2 word: not a reading (traffic for N32?)", "Not a reading", "R!")
            return
        self.show_reading(low, data, ss_word, ss)

    def show_reading(self, low, high, ss_word, ss):
        digits = [number(low[i : i + 4]) for i in (0, 4, 8, 12)] + [number(high[0:4]), number(high[4:6])]
        polarity = POLARITY.get((high[8], high[7]))
        function, table = FUNCTIONS[number(high[9:12])]
        entry = RANGES[table].get(9 - number(high[12:16]))
        if polarity is None or entry is None:
            self.warn(ss_word, ss, "Polarity or range code not valid", "Code not valid", "C!")
            return
        name, unit, decimals = entry
        about = function if table == "T" else "{}, {} range".format(function, name)
        if high[6]:
            self.output = [ANN_OVERLOAD, ["Overload ({})".format(about), "Overload", "OL"], ss]
            return
        # Blanked digits are the last ones only
        text = "".join("{:X}".format(d) for d in reversed(digits)).rstrip("F")
        blanks = 6 - len(text)
        if not text.isdigit():
            self.warn(ss_word, ss, "Digit above 9: not a BCD value", "Not BCD", "BCD!")
            return
        # A blank left of the decimal point can't happen in the firmware; show it as 0
        if blanks > decimals:
            text += "0" * (blanks - decimals)
            blanks = decimals
        whole, rest = text[: 6 - decimals], text[6 - decimals :]
        value = polarity[0] + str(int(whole)) + ("." + rest if rest else "") + " " + unit
        self.output = [ANN_READING, ["{} ({})".format(value, about), value], ss]

    def decode(self, ss, es, data):
        ptype = data[0]
        if ptype == "CLOCK":
            line = data[1]
            if self.pending is not None and line != self.pending[0]:
                self.load(ss, es)
            if self.line is not None and line == self.line:
                # A clock of a read (DA1), or DA0 not written yet: not a word from the CPU
                if data[3] is not None or data[2] is None:
                    self.line, self.bits = None, []
                else:
                    self.bits.append([data[2], ss])
        elif ptype == "DLEN":
            old, new = data[1], data[2]
            if self.line is not None:
                self.finish(ss)
            if old == 3 and self.samplerate:
                t = ss + int(round(PRINT_DELAY * self.samplerate))
                self.putann(t, t + int(round(PRINT_WIDTH * self.samplerate)), ANN_PRINT, ["PRINT", "P"])
            if new in (2, 3):
                self.line, self.ss_word = new, ss
        elif ptype == "END":
            self.draw_output(ss)
