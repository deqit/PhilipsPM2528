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


## Decoder 'PM2528 N32' (id: pm2528_n32), stacked on 'PM2528 N30' (id: pm2528_n30).
##
## How the card works (reference numbers from the N32 schematic):
## - CPU to card: the SAA1060 D3208 takes a word of 18 clocks while DLEN3 is high: a leading 0, a data byte and a
##   control byte (LSB first) and a 1. The first CLOCK with DLEN3 low loads it;
## - card to CPU: the rising edge of DLEN2 loads the status (D3207) and the received byte (D3206). The CPU reads
##   them on DA1, MSB first, status first: 8 bits, 16 bits, or 10 bits in the interrupt handler;
## - talking: the CPU puts a character on the data byte and pulls /nba low, waits for HS and releases /nba;
## - listening: dvd = 1 means a character is waiting. The CPU reads it and accepts it with /rdy high.
##
## The firmware only does this when it finds the card at start-up. Without it, the same select lines carry the
## words for the BCD output (N34).
##

import sigrokdecode as srd

WORD = 18  # clocks in an SAA1060 word

# Status byte (D3207)
HS, ENDR, TACS, SP, ATNR, LOC, TRG, DVD = 0x80, 0x40, 0x20, 0x10, 0x08, 0x04, 0x02, 0x01
STATUS = ((HS, "HS"), (ENDR, "ENDR"), (TACS, "TACS"), (SP, "SP"), (ATNR, "ATNR"), (LOC, "LOC"), (TRG, "TRG"), (DVD, "dvd"))

# Control byte (D3208 Q9-Q16). /nba and /rdy are active low.
RSV, NBA, RDY, ENDS, CLR_SENSE, TE, CLR_TRIGGER, ATN = 0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80
CONTROL = ((ATN, "atn"), (CLR_TRIGGER, "clear trigger"), (TE, "TE"), (CLR_SENSE, "clear sense"), (ENDS, "ENDS"), (RDY, "/rdy"), (NBA, "/nba"), (RSV, "rsv"))

FUNCTIONS = (
    "V DC", "V AC", "V DC+AC", "Ohm 2-wire", "Ohm 4-wire", "A DC", "A DC+AC", "Temperature",
    "Vhf", "Vpeak high", "Vpeak low", "Vpeak amplitude",
)
ERRORS = {1: "overload", 2: "crest factor", 3: "overload and crest factor", 4: "illegal digit"}

# Command letter -> meaning per digit (F has two digits)
COMMANDS = {
    "R": ("autorange",) + tuple("range {}".format(n) for n in range(1, 9)),
    "D": ("output after each measurement", "service request, output on request"),
    "S": ("High Speed Mode off", "High Speed Mode on"),
    "H": ("high resolution off", "high resolution on"),
    "O": ("relative reference off", "relative reference on"),
    "T": ("internal start", "start through the IEC bus", "start through the IEC bus or the BNC"),
    "E": (None, "start a measurement"),
}

(
    ANN_BIT0, ANN_BIT1, ANN_LOAD,
    ANN_DATA, ANN_CONTROL, ANN_STATUS, ANN_BYTE,
    ANN_CHAR_OUT, ANN_CHAR_IN,
    ANN_READING, ANN_COMMAND, ANN_POLL, ANN_TRIGGER, ANN_START,
    ANN_SRQ,
    ANN_WARNING,
) = range(16)


def char(c):
    names = {0x03: "ETX", 0x0A: "LF", 0x0D: "CR", 0x20: "SP"}
    return names.get(c) or (chr(c) if 0x20 < c < 0x7F else "0x{:02X}".format(c))


def flags(table, value):
    return ", ".join(name for bit, name in table if value & bit) or "-"


class Decoder(srd.Decoder):
    api_version = 3
    id = "pm2528_n32"
    name = "PM2528 N32"
    longname = "Philips PM2528 IEC Bus Interface (N32)"
    desc = "Words, characters and messages of the IEC bus card"
    license = "gplv2+"
    inputs = ["pm2528_n30"]
    outputs = []
    tags = ["Debug/trace", "Embedded/industrial"]
    annotations = (
        ("bit0", "Bit 0"),
        ("bit1", "Bit 1"),
        ("load", "Load clock"),
        ("data", "Data byte to the card"),
        ("control", "Control byte to the card"),
        ("status", "Status from the card"),
        ("byte", "Received byte from the card"),
        ("char-out", "Character to the bus"),
        ("char-in", "Character from the bus"),
        ("reading", "Reading"),
        ("command", "Command"),
        ("poll", "Serial poll"),
        ("trigger", "Device trigger (GET)"),
        ("ext-start", "Start from outside"),
        ("srq", "Service request"),
        ("warning", "Warning"),
    )
    annotation_rows = (
        ("bits", "Bits", (ANN_BIT0, ANN_BIT1, ANN_LOAD)),
        ("words", "Words", (ANN_DATA, ANN_CONTROL, ANN_STATUS, ANN_BYTE)),
        ("chars", "Characters", (ANN_CHAR_OUT, ANN_CHAR_IN)),
        ("messages", "Messages", (ANN_READING, ANN_COMMAND, ANN_POLL, ANN_TRIGGER, ANN_START)),
        ("srq", "SRQ", (ANN_SRQ,)),
        ("warnings", "Warnings", (ANN_WARNING,)),
    )

    def __init__(self):
        self.reset()

    def reset(self):
        # Word to the card
        self.ss_word = None  # rising edge of DLEN3 or DLEN2, None = no word running
        self.line = None  # that line: 2 (only the BCD output has a word there) or 3
        self.bits = []  # [level, sample] of each clock in the word
        self.pending = None  # (data, control, start of the word): waiting for the load clock
        self.control = None  # the control byte on the outputs of D3208
        self.bcd = False  # the words are for the BCD output
        self.bcd_warned = False
        # Read from the card
        self.reading = False  # DLEN2 has loaded the registers
        self.held = False  # DLEN2 is still high
        self.ss_read = None  # start of the running read strobe
        self.read = []  # [level, start of the strobe, clock]
        self.status = None  # last status byte
        self.received = None  # (character, start, end) that waits for /rdy
        # Messages
        self.text = []  # [character, start, end] of the reading that is being sent
        self.command = None  # [text so far, start]
        self.srq = None  # start of the service request

    def start(self):
        self.out_ann = self.register(srd.OUTPUT_ANN)

    def putann(self, ss, es, ann, *texts):
        self.put(ss, es, self.out_ann, [ann, list(texts)])

    def put_bits(self, bits, ends):
        for (level, ss), es in zip(bits, ends):
            self.putann(ss, es, ANN_BIT0 + level, str(level))

    # --- CPU to card -------------------------------------------------------------------------------------------

    # The DLEN line drops: check the word, as the SAA1060 does
    def finish_word(self, es):
        line, ss, bits = self.line, self.ss_word, self.bits
        self.line, self.ss_word, self.bits = None, None, []
        if not bits:
            return
        ends = [b[1] for b in bits[1:]] + [es]
        if line == 2:  # the CPU never writes to the IEC card with DLEN2
            self.bcd = True
            if not self.bcd_warned:
                self.bcd_warned = True
                self.putann(ss, es, ANN_WARNING, "Words for the BCD output (N34): the firmware found no IEC card at start-up", "Not for the IEC card", "BCD!")
            return
        if self.bcd:  # the second word for the BCD output
            self.bcd = False
            return
        self.put_bits(bits, ends)
        if len(bits) != WORD:
            self.putann(ss, es, ANN_WARNING, "{} clocks instead of {}".format(len(bits), WORD), "{} clocks".format(len(bits)), "C!")
            return
        if bits[0][0] != 0 or bits[-1][0] != 1:
            self.putann(ss, es, ANN_WARNING, "Not a word for latch A: it has to start with 0 and end with 1", "Not for latch A", "W!")
            return
        data, control = [sum(b[0] << i for i, b in enumerate(bits[n : n + 8])) for n in (1, 9)]
        self.putann(bits[1][1], ends[8], ANN_DATA, "Data 0x{:02X}".format(data), "{:02X}".format(data))
        self.putann(bits[9][1], ends[16], ANN_CONTROL, "Control 0x{:02X}: {}".format(control, flags(CONTROL, control)), flags(CONTROL, control), "{:02X}".format(control))
        self.pending = (data, control, ss)

    # The load clock: the word goes to the outputs of D3208
    def load(self, ss, es):
        data, control, ss_word = self.pending
        self.pending = None
        self.putann(ss, es, ANN_LOAD, "Load D3208", "Load", "L")
        old, self.control = self.control, control
        if control & RSV:
            if self.srq is None:
                self.srq = ss
        else:
            self.end_srq(ss)
        if old is None:
            return
        if old & NBA and not control & NBA:
            self.send(data, bool(control & ENDS), ss_word, es)
        if not old & RDY and control & RDY and self.received is not None:
            c, ss_char, es_char = self.received
            self.received = None
            self.putann(ss_char, es, ANN_CHAR_IN, "From the bus: {}".format(char(c)), char(c))
            self.parse(c, ss_char, es)

    def end_srq(self, es):
        if self.srq is not None:
            self.putann(self.srq, es, ANN_SRQ, "Service request (rsv = 1)", "SRQ")
            self.srq = None

    # /nba drops: a byte goes to the bus
    def send(self, data, last, ss, es):
        if self.status is not None and self.status & TACS and self.status & SP:
            self.putann(ss, es, ANN_CHAR_OUT, "Status byte 0x{:02X}".format(data), "{:02X}".format(data))
            names = [name for bit, name in ((0x80, "EX"), (0x40, "RQS"), (0x20, "AL"), (0x10, "BSY")) if data & bit]
            code = data & 0x0F
            if data & 0x20:
                names.append("error: " + ERRORS.get(code, str(code)))
            else:
                names.append(FUNCTIONS[code] if code < len(FUNCTIONS) else "function {}".format(code))
            self.putann(ss, es, ANN_POLL, "Serial poll: 0x{:02X} ({})".format(data, ", ".join(names)), "Poll 0x{:02X}".format(data), "SPE")
            return
        self.putann(ss, es, ANN_CHAR_OUT, "To the bus: {}{}".format(char(data), " with EOI" if last else ""), char(data))
        self.text.append((data, ss, es))
        if last:
            self.end_text(True)

    def end_text(self, complete):
        if not self.text:
            return
        text, ss, es = "".join(chr(c) if 0x20 <= c < 0x7F else "" for c, _, _ in self.text), self.text[0][1], self.text[-1][2]
        self.text = []
        self.putann(ss, es, ANN_READING, "Reading {}{}".format(text, "" if complete else " (not complete)"), text)
        if not complete:
            self.putann(ss, es, ANN_WARNING, "Reading stopped before the last character", "Not complete", "R!")

    # Follow the parser of the firmware (0x0530): a command runs on its last digit, and the letter stays valid
    def parse(self, c, ss, es):
        if chr(c) in "FRDSHOTE":
            self.command = [chr(c), ss]
            return
        digit = c & 0x0F
        if c & 0x30 != 0x30 or digit > 9 or self.command is None:
            return  # a delimiter: the firmware ignores it
        text, start = self.command
        if start is None:  # a further digit repeats the last command
            start = ss
        letter = text[0]
        if letter == "F":
            if len(text) == 1:
                if digit > 1:
                    self.illegal(text, digit, start, es)
                else:
                    self.command = ["F{}".format(digit), start]
                return
            number = 10 * int(text[1]) + digit
            name = FUNCTIONS[number] if number < len(FUNCTIONS) else None
            text = text[:2]
        else:
            name = COMMANDS[letter][digit] if digit < len(COMMANDS[letter]) else None
            text = letter
            if letter == "E" and digit == 0:
                name = "no action"
        if name is None:
            self.illegal(text, digit, start, es)
            return
        self.command = [text, None]
        self.putann(start, es, ANN_COMMAND, "{}{}: {}".format(text, digit, name), "{}{}".format(text, digit))

    def illegal(self, text, digit, ss, es):
        self.putann(ss, es, ANN_WARNING, "{}{}: illegal digit".format(text, digit), "Illegal digit", "D!")

    # --- Card to CPU -------------------------------------------------------------------------------------------

    # The CPU has read what it wanted
    def finish_read(self):
        bits, self.read, self.reading = self.read, [], False
        held = self.held
        if not bits:
            return
        if not held and len(bits) < 10:
            # Not the interrupt handler: DLEN2 also pulses after a transfer to N31, and later the CPU reads the
            # option strap of N30 at the same address
            return
        self.put_bits([(b[0], b[1]) for b in bits], [b[1] for b in bits[1:]] + [bits[-1][2]])
        ss, es = bits[0][1], bits[-1][2]
        if len(bits) not in (8, 10, 16):
            self.putann(ss, es, ANN_WARNING, "{} bits read instead of 8, 10 or 16".format(len(bits)), "{} bits".format(len(bits)), "B!")
            return
        levels = [b[0] for b in bits]
        status = int("".join(str(b) for b in levels[:8]), 2)
        es_status = bits[8][1] if len(bits) > 8 else es
        if len(bits) == 10 and len(set(levels[2:])) == 1:
            # The interrupt handler looks at the last 8 bits only
            if levels[2]:
                self.putann(ss, es, ANN_START, "No event of the card: start from the rear BNC", "BNC start", "S")
            else:
                self.putann(ss, es, ANN_START, "DA1 stays 0: start from the BCD output (N34)", "BCD start", "S")
            return
        if status in (0x00, 0xFF):
            self.putann(ss, es_status, ANN_STATUS, "Status 0x{:02X}: no IEC card".format(status), "No card", "{:02X}".format(status))
            return
        self.putann(ss, es_status, ANN_STATUS, "Status 0x{:02X}: {}".format(status, flags(STATUS, status)), flags(STATUS, status), "{:02X}".format(status))
        if status & TRG and not (self.status or 0) & TRG:
            self.putann(ss, es_status, ANN_TRIGGER, "Device trigger (GET)", "GET")
        if self.text and not status & (TACS | HS):
            # The controller stopped the talker. While /nba is still low, the last character was not taken.
            if self.control is not None and not self.control & NBA:
                self.text.pop()
            self.end_text(False)
        self.status = status
        if len(bits) == 16:
            value = int("".join(str(b) for b in levels[8:]), 2)
            c = value & 0x7F  # D3206 P7 is tied to +5 V
            self.putann(es_status, es, ANN_BYTE, "Byte 0x{:02X}: {}".format(value, char(c)), char(c), "{:02X}".format(value))
            if status & DVD:
                self.received = (c, ss, es)

    # -----------------------------------------------------------------------------------------------------------

    def decode(self, ss, es, data):
        ptype = data[0]
        if ptype == "READ":
            self.ss_read = ss
        elif ptype == "CLOCK":
            line, da0, da1 = data[1:4]
            if self.pending is not None and line != 3:
                self.load(ss, es)
            if da1 is not None:
                # In the interrupt handler DLEN2 is low again during the read, and it reads 10 bits
                if self.reading:
                    self.read.append((da1, self.ss_read, es))
                    if len(self.read) == (16 if self.held else 10):
                        self.finish_read()
            else:
                if line == 2:  # a write: the CPU isn't reading the card
                    self.reading = False
                if self.line is not None and line == self.line and da0 is not None:
                    self.bits.append((da0, ss))
        elif ptype == "DLEN":
            new = data[2]
            if self.line is not None:
                self.finish_word(ss)
            if self.read:  # DLEN2 drops after the last bit
                self.finish_read()
            self.held = new == 2
            if new == 2:
                self.reading = True
            elif new is not None and new != 0:
                self.reading = False
            if new in (2, 3):
                self.line, self.ss_word = new, ss
        elif ptype == "END":
            self.finish_read()
            self.end_text(False)
            self.end_srq(ss)
