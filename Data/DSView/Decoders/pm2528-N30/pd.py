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
## Decoder 'PM2528 N30' (id: pm2528_n30).
##
## How the card works (reference numbers from the N30 schematic):
## - write to 0x08 (/WR low, A3 high): D3003A latches D7 as DA0 at the end of the strobe;
## - write to 0x10 (/WR low, A4 high): D3004 latches D7 and D6, D3007 decodes them:
##   D7 D6 = 00 DLEN1, 10 DLEN2, 01 DLEN3, 11 none;
## - read of 0x08 (READ high, A3 high): D3005B puts DA1 on D7 and the option strap on D6;
## - the end of every access to 0x08, read or write, starts the one-shot D3003B (about
##   15 us). When that ends, a short CLOCK pulse goes out.
##
## The one-shot can end after the next write to 0x10, so a CLOCK can fall under another
## DLEN than the one that was selected during the access. The option boards see it that way
## too, so this decoder keeps that order. The delay of the optocouplers is not modelled.
##

import sigrokdecode as srd

'''
OUTPUT_PYTHON format (for the stacked decoders), in time order:

[<ptype>, <data>...]

 - ['DLEN', <old>, <new>]: another device was selected. 1, 2 or 3 = that DLEN line is high,
   0 = none is high, None = not known yet (start of the capture).
 - ['DA0', <level>]: DA0 was written (also sent when the level stays the same).
 - ['READ', <da1>, <strap>]: the CPU read 0x08. ss/es is the read strobe.
 - ['END']: the end of the capture. DSView doesn't give stacked decoders the last sample number, so they can
   finish their open annotations here.
 - ['CLOCK', <dlen>, <da0>, <da1>, <n>]: rising edge of CLOCK, at ss.
   <dlen>  the selected device at the clock edge (0-3 or None, as above)
   <da0>   the level of DA0 at the clock edge (None = not known yet)
   <da1>   the bit that the CPU read in the access that made this clock, None for a write
   <n>     clock number since the last change of DLEN, from 1

DLEN is only sent when the selection changes.
'''

# The same order as in "channels" below, and as the probes on the DSView page
A3, A4, D6, D7, WR, READ = range(6)

# D7 D6 -> DLEN line (D3007: A0 = D7, A1 = D6)
SELECT = {(0, 0): 1, (1, 0): 2, (0, 1): 3, (1, 1): 0}

# CLOCK pulse width: C3010 x R3018 (470 pF x 2k49) x 0.7
CLOCK_WIDTH = 0.8e-6

# Strobes needed before two channels that are always equal give a warning
MIN_STROBES = 50

(
    ANN_DA0_L, ANN_DA0_H,
    ANN_CLOCK,
    ANN_DLEN1_L, ANN_DLEN1_H,
    ANN_DLEN2_L, ANN_DLEN2_H,
    ANN_DLEN3_L, ANN_DLEN3_H,
    ANN_DA1_L, ANN_DA1_H,
    ANN_STRAP,
    ANN_WARNING,
) = range(13)


class SamplerateError(Exception):
    pass


class Decoder(srd.Decoder):
    api_version = 3
    id = "pm2528_n30"
    name = "PM2528 N30"
    longname = "Philips PM2528 Galvanic Separation (N30)"
    desc = "CPU bus to the serial lines of the option boards N31, N32 and N34"
    license = "gplv2+"
    inputs = ["logic"]
    outputs = ["pm2528_n30"]
    tags = ["Debug/trace", "Embedded/industrial"]
    channels = (
        {"id": "a3", "name": "A3", "desc": "Address bit 3 (X30 pin 19)", "idn": "dec_pm2528_n30_chan_a3"},
        {"id": "a4", "name": "A4", "desc": "Address bit 4 (X30 pin 17)", "idn": "dec_pm2528_n30_chan_a4"},
        {"id": "d6", "name": "D6", "desc": "Data bus bit 6 (X30 pin 16)", "idn": "dec_pm2528_n30_chan_d6"},
        {"id": "d7", "name": "D7", "desc": "Data bus bit 7 (X30 pin 14)", "idn": "dec_pm2528_n30_chan_d7"},
        {"id": "wr", "name": "/WR", "desc": "CPU write strobe (X30 pin 15)", "idn": "dec_pm2528_n30_chan_wr"},
        {"id": "read", "name": "READ", "desc": "I/O read strobe, active high (X30 pin 18)", "idn": "dec_pm2528_n30_chan_read"},
    )
    options = (
        {"id": "delay", "desc": "One-shot delay to CLOCK (us)", "default": 15, "idn": "dec_pm2528_n30_opt_delay"},
    )
    annotations = (
        ("da0-low", "DA0 low"),
        ("da0-high", "DA0 high"),
        ("clock", "CLOCK pulse"),
        ("dlen1-low", "DLEN1 low"),
        ("dlen1-high", "DLEN1 high"),
        ("dlen2-low", "DLEN2 low"),
        ("dlen2-high", "DLEN2 high"),
        ("dlen3-low", "DLEN3 low"),
        ("dlen3-high", "DLEN3 high"),
        ("da1-low", "DA1 low"),
        ("da1-high", "DA1 high"),
        ("strap", "Option strap"),
        ("warning", "Warning"),
    )
    # One row per line, so each can be switched on and off in DSView
    annotation_rows = (
        ("da0", "DA0", (ANN_DA0_L, ANN_DA0_H)),
        ("clock", "CLOCK", (ANN_CLOCK,)),
        ("dlen1", "DLEN1", (ANN_DLEN1_L, ANN_DLEN1_H)),
        ("dlen2", "DLEN2", (ANN_DLEN2_L, ANN_DLEN2_H)),
        ("dlen3", "DLEN3", (ANN_DLEN3_L, ANN_DLEN3_H)),
        ("da1", "DA1", (ANN_DA1_L, ANN_DA1_H)),
        ("strap", "Strap", (ANN_STRAP,)),
        ("warnings", "Warnings", (ANN_WARNING,)),
    )

    def __init__(self):
        self.reset()

    def reset(self):
        self.samplerate = None
        self.lines = {}  # low annotation class of a line -> [level, start sample]
        self.dlen = None
        self.da0 = None
        self.clocks = 0
        self.clock_at = None  # sample where the running one-shot ends
        self.read_bit = None  # (DA1, start sample) of the read that started the one-shot
        self.width_warned = False
        self.strobes = 0
        # Pairs of channels that had the same level at every sample so far
        self.equal = [(a, b) for a in range(6) for b in range(a + 1, 6)]

    def start(self):
        self.out_ann = self.register(srd.OUTPUT_ANN)
        self.out_python = self.register(srd.OUTPUT_PYTHON)

    def metadata(self, key, value):
        if key == srd.SRD_CONF_SAMPLERATE:
            self.samplerate = value

    def warn(self, ss, es, texts):
        self.put(ss, es, self.out_ann, [ANN_WARNING, texts])

    # Draw a line as a level: one annotation from change to change
    def set_line(self, ann, level, sample):
        old = self.lines.get(ann)
        if old is not None:
            if old[0] == level:
                return
            self.draw_line(ann, sample)
        self.lines[ann] = [level, sample]

    def draw_line(self, ann, es):
        level, ss = self.lines[ann]
        if es > ss:
            self.put(ss, es, self.out_ann, [ann + level, [str(level)]])

    # D3004 + D3007: the device select
    def write_select(self, d7, d6):
        new = SELECT[(d7, d6)]
        for n, ann in ((1, ANN_DLEN1_L), (2, ANN_DLEN2_L), (3, ANN_DLEN3_L)):
            self.set_line(ann, int(new == n), self.samplenum)
        if new != self.dlen:
            self.put(self.samplenum, self.samplenum, self.out_python, ["DLEN", self.dlen, new])
            self.dlen = new
            self.clocks = 0

    # D3003A: the data bit
    def write_data(self, d7):
        self.da0 = d7
        self.set_line(ANN_DA0_L, d7, self.samplenum)
        self.put(self.samplenum, self.samplenum, self.out_python, ["DA0", d7])

    # D3005B: DA1 and the strap to the CPU. Without a card in X30 the levels have no meaning.
    def read_data(self, ss, d7, d6):
        self.put(ss, self.samplenum, self.out_python, ["READ", d7, d6])
        texts = ["D6 = 1", "1"] if d6 else ["D6 = 0 (forces HSM)", "D6 = 0", "0"]
        self.put(ss, self.samplenum, self.out_ann, [ANN_STRAP, texts])

    # D3003B: the end of an access to 0x08 starts the one-shot
    def trigger_clock(self, ss, read_bit):
        if self.clock_at is not None:  # still running: this access makes no clock of its own
            self.warn(ss, self.samplenum, ["Access during the one-shot: no CLOCK for it", "Lost CLOCK", "C!"])
            if read_bit is not None:
                self.put(ss, self.samplenum, self.out_ann, [ANN_DA1_L + read_bit, [str(read_bit)]])
            return
        self.clock_at = self.samplenum + self.delay
        self.read_bit = None if read_bit is None else (read_bit, ss)

    # The one-shot ends: CLOCK
    def fire_clock(self):
        t = self.clock_at
        self.clock_at = None
        self.clocks += 1
        da1 = None
        if self.read_bit is not None:
            # The boards shift on CLOCK, so the bit that was read stays on DA1 until here
            da1, ss = self.read_bit
            self.put(ss, t, self.out_ann, [ANN_DA1_L + da1, [str(da1)]])
        n = self.clocks
        self.put(t, t + self.clock_width, self.out_ann, [ANN_CLOCK, ["CLOCK {}".format(n), str(n)]])
        self.put(t, t + self.clock_width, self.out_python, ["CLOCK", self.dlen, self.da0, da1, n])

    # DSView calls this after the last sample: draw the levels that are still open
    def end(self):
        es = getattr(self, "last_samplenum", None) or self.samplenum
        for ann in sorted(self.lines):
            self.draw_line(ann, es)
        self.lines = {}
        # Two different signals of a running CPU are never equal all the time
        if self.strobes >= MIN_STROBES:
            for a, b in self.equal:
                names = (self.channels[a]["name"], self.channels[b]["name"])
                self.warn(0, es, ["{} and {} are always equal: check the channel settings".format(*names), "{} = {}: check the channels".format(*names), "CH!"])
        self.put(es, es, self.out_python, ["END"])

    def decode(self):
        if not self.samplerate:
            raise SamplerateError("Cannot decode without samplerate.")
        self.delay = max(1, int(round(float(self.options["delay"]) * 1e-6 * self.samplerate)))
        self.clock_width = max(1, int(round(CLOCK_WIDTH * self.samplerate)))

        # DSView returns the same tuple from every wait() and refills it. That fails ("returned a result with an
        # error set") while the decoder still holds the tuple, so keep only a copy of the levels.
        prev = list(self.wait({}))
        # The gates of D3002: write to 0x08, write to 0x10, read of 0x08
        w08 = w10 = r08 = False
        ss_strobe = None  # start of the running strobe; None = none seen yet
        while True:
            # The address and data lines only matter during a strobe. The bus is too busy to follow them all the time.
            conditions = [{WR: "e"}, {READ: "e"}]
            if prev[WR] == 0 or prev[READ] == 1:
                conditions += [{A3: "e"}, {A4: "e"}, {D6: "e"}, {D7: "e"}]
            if self.clock_at is not None:
                conditions.append({"skip": self.clock_at - self.samplenum})
            pins = list(self.wait(conditions))  # a copy, see above
            if self.equal:
                self.equal = [(a, b) for a, b in self.equal if pins[a] == pins[b]]

            # First the clock: it belongs to the state before this sample
            if self.clock_at is not None and self.samplenum >= self.clock_at:
                self.fire_clock()

            was08, was10, was_r08 = w08, w10, r08
            w08 = pins[WR] == 0 and pins[A3] == 1
            w10 = pins[WR] == 0 and pins[A4] == 1
            r08 = pins[READ] == 1 and pins[A3] == 1

            # The latches switch at the end of the strobe. The bus can change at the same moment, so use the
            # levels of one sample earlier (prev: during a strobe every change is followed).
            d6, d7 = prev[D6], prev[D7]
            if was10 and not w10:
                self.write_select(d7, d6)
            if was08 and not w08:
                self.write_data(d7)
                self.trigger_clock(ss_strobe, None)
            if was_r08 and not r08:
                self.read_data(ss_strobe, d7, d6)
                self.trigger_clock(ss_strobe, d7)

            if (was08 or was10 or was_r08) and not (w08 or w10 or r08):
                if self.samplenum - ss_strobe < 3 and not self.width_warned:
                    self.width_warned = True
                    self.warn(ss_strobe, self.samplenum, ["Strobe under 3 samples: raise the sample rate", "Sample rate too low", "Rate!"])
            if (w08 or w10 or r08) and not (was08 or was10 or was_r08):
                ss_strobe = self.samplenum
                self.strobes += 1
            prev = pins
