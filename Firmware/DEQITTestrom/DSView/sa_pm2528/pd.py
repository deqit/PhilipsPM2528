##
## This file is part of the libsigrokdecode project.
##
## Copyright (C) 2019 Shirow Miura <shirowmiura@gmail.com>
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
## along with this program; if not, see <http://www.gnu.org/licenses/>.
##
## Modified 2026 for the DEQIT Testrom (PM2528), as decoder 'SA PM2528' (id sa_pm2528), so it can be
## installed next to the original 'Signature' decoder:
## - optional QUAL channel (clock qualifier, as on the HP 5004A): a clock edge
##   counts only while QUAL is at its active level; other clock edges are ignored
##   completely;
## - START and STOP edges are latched when they happen and take effect at the
##   next counted clock edge, so a short START/STOP pulse between two clock edges
##   is no longer missed. START and STOP may be the same signal: its edges then
##   open and close the window in turn. STOP is optional: without it, START is
##   also STOP;
## - DSView: self.matched may be a bit mask; has_channel() isn't used (the
##   assigned channels follow from a first wait({})); the pin tuple returned by
##   wait() is unpacked at once, never kept (DSView refills one tuple in place);
##   wait conditions only use assigned
##   channels, no condition twice. Only CLOCK is a required channel; START and
##   DATA are optional channels that are checked, STOP and QUAL are truly optional.
##   Channel order: CLOCK, START, DATA, STOP, QUAL.
##

import sigrokdecode as srd

symbol_map = {
    0b0000: '0',
    0b1000: '1',
    0b0100: '2',
    0b1100: '3',
    0b0010: '4',
    0b1010: '5',
    0b0110: '6',
    0b1110: '7',
    0b0001: '8',
    0b1001: '9',
    0b0101: 'A',
    0b1101: 'C',
    0b0011: 'F',
    0b1011: 'H',
    0b0111: 'P',
    0b1111: 'U',
}

CLOCK, START, DATA, STOP, QUAL = range(5)    # CLOCK is required, the others optional (as in DSView's decoders)


class ChannelError(Exception):
    pass

EDGE = {'rising': 'r', 'falling': 'f'}

class Decoder(srd.Decoder):
    api_version = 3
    id = 'sa_pm2528'
    name = 'SA PM2528'
    longname = 'Signature analysis PM2528 (with qualifier)'
    desc = 'Signature (HP 5004A) of logic patterns, with clock qualifier; for the PM2528 DEQIT Testrom.'
    license = 'gplv2+'
    inputs = ['logic']
    outputs = []
    tags = ['Debug/trace', 'Util', 'Encoding']
    channels = (
        {'id': 'clk', 'name': 'CLOCK', 'desc': 'CLOCK channel', 'idn':'dec_signature_chan_clk'},
    )
    optional_channels = (
        {'id': 'start', 'name': 'START', 'desc': 'START channel (needed)', 'idn':'dec_signature_chan_start'},
        {'id': 'data', 'name': 'DATA', 'desc': 'DATA channel (needed)', 'idn':'dec_signature_chan_data'},
        {'id': 'stop', 'name': 'STOP', 'desc': 'STOP channel (optional: without it, START is also STOP)', 'idn':'dec_signature_chan_stop'},
        {'id': 'qual', 'name': 'QUAL', 'desc': 'Clock qualifier (optional)', 'idn':'dec_signature_opt_chan_qual'},
    )
    options = (
        {'id': 'start_edge', 'desc': 'START edge polarity',
            'default': 'rising', 'values': ('rising', 'falling'), 'idn':'dec_signature_opt_start_edge'},
        {'id': 'stop_edge', 'desc': 'STOP edge polarity',
            'default': 'rising', 'values': ('rising', 'falling'), 'idn':'dec_signature_opt_stop_edge'},
        {'id': 'clk_edge', 'desc': 'CLOCK edge polarity',
            'default': 'falling', 'values': ('rising', 'falling'), 'idn':'dec_signature_opt_clk_edge'},
        {'id': 'qual_level', 'desc': 'QUAL active level',
            'default': 'low', 'values': ('low', 'high'), 'idn':'dec_signature_opt_qual_level'},
        {'id': 'annbits', 'desc': 'Enable bit level annotations',
            'default': 'no', 'values': ('yes', 'no'), 'idn':'dec_signature_opt_annbits'},
    )
    annotations = (
        ('bit0', 'Bit0'),
        ('bit1', 'Bit1'),
        ('start', 'START'),
        ('stop', 'STOP'),
        ('signature', 'Signature'),
        ('warning', 'Warning')
    )
    annotation_rows = (
        ('bits', 'Bits', (0, 1, 2, 3)),
        ('signatures', 'Signatures', (4,)),
        ('warnings', 'Warnings', (5,))
    )

    def __init__(self):
        self.reset()

    def reset(self):
        self.prev_sig = None

    def start(self):
        self.out_ann = self.register(srd.OUTPUT_ANN)

    @staticmethod
    def sigstr(signature):
        return ''.join(symbol_map[(signature >> n) & 0x0f] for n in (0, 4, 8, 12))

    @staticmethod
    def logic1(clocks):
        # Logic-1 value: the signature of DATA high on every clock. It only depends on the clock count
        # (48: 59A4, 64: A70F), so it's computed rather than taken from a table.
        r = 0
        for _ in range(clocks):
            r = (((bin(r & 0x0291).count('1') + 1) & 1) << 15) | (r >> 1)
        return r

    def putsig(self, ss, es, signature, clocks):
        s = self.sigstr(signature)
        # The clock count shows a missed clock or a wrong QUAL at once (D201: 48, D202: 64).
        self.put(ss, es, self.out_ann, [4, ['{} ({} clocks)'.format(s, clocks), '{} ({})'.format(s, clocks), s]])
        # Stability: a real fault gives a stable wrong value; a changing one points to the probes or sampling.
        if self.prev_sig is not None and (s, clocks) != self.prev_sig:
            p = '{} ({})'.format(*self.prev_sig)
            self.put(ss, es, self.out_ann, [5, ['Unstable: was ' + p, 'Unstable', 'U!']])
        self.prev_sig = (s, clocks)
        # The signatures of a constant line: 0000 (logic 0), and the logic-1 value for this clock count.
        if signature == 0:
            self.put(ss, es, self.out_ann, [5, ['Logic 0', 'L0']])
        elif clocks and signature == self.logic1(clocks):
            self.put(ss, es, self.out_ann, [5, ['Logic 1', 'L1']])

    def putb(self, ss, ann):
        self.put(ss, self.samplenum, self.out_ann, ann)

    def decode(self):
        opt = self.options
        self.prev_sig = None
        annbits = opt['annbits'] == 'yes'
        qual_active = 0 if opt['qual_level'] == 'low' else 1
        # Which channels are assigned: read all pins once (empty condition: returns at once, as DSView's SPI
        # decoder does). An unassigned channel reads 0xff.
        # Always unpack the result of wait() at once and never keep the tuple: DSView reuses one tuple and refills
        # it with PyTuple_SetItem, which fails while the decoder still holds a reference to it; wait() then
        # returns with an error pending ('returned a result with an error set').
        clk, start, data, stop, qual = self.wait({})
        present = [v in (0, 1) for v in (clk, start, data, stop, qual)]
        for ch, name in ((START, 'START'), (DATA, 'DATA')):
            if not present[ch]:
                raise ChannelError(name + ' pin required.')
        have_stop = present[STOP]
        use_qual = present[QUAL]
        # Only assigned channels in the wait conditions, and no condition twice (DSView). Without STOP the
        # START edge is also the STOP edge (condition 1 stands for both).
        # CLOCK on both edges: the counting edge clocks, the other one ends the clock pulse (width check).
        conditions = [{CLOCK: 'e'},
                      {START: EDGE[opt['start_edge']]}]
        if have_stop:
            conditions.append({STOP: EDGE[opt['stop_edge']]})
        stop_idx = 2 if have_stop else 1
        gate_is_open = False
        start_pending = False           # START edge seen, window opens at the next counted clock
        stop_pending = False            # STOP edge seen, window closes at the next counted clock
        sample_start = None
        started = False
        last_samplenum = 0
        clk_active = 0 if opt['clk_edge'] == 'falling' else 1   # CLOCK level after the counting edge
        clk_edge_sample = None          # sample of the last counting edge
        width_warned = False            # sample-rate warning: once
        clocks = 0                      # counted clocks in the window
        shiftreg = 0

        while True:
            clk, start, data, stop, qual = self.wait(conditions)
            m = self.matched
            if isinstance(m, int):          # DSView: a bit mask (bit n = condition n); sigrok: a tuple of booleans
                m = tuple(bool(m & (1 << n)) for n in range(len(conditions)))
            # START and STOP edges: latch them. An edge that is both STOP and START (no STOP channel,
            # or STOP on the START signal) closes the open window and opens the next one at once:
            # a signature every round.
            if m[stop_idx] and gate_is_open:
                stop_pending = True
            if m[1] and (stop_pending or not gate_is_open):
                start_pending = True
            if not m[0]:
                continue
            if clk != clk_active:
                # End of a clock pulse: too few samples in it, and a pulse can fall between samples.
                if clk_edge_sample is not None and not width_warned and self.samplenum - clk_edge_sample < 3:
                    width_warned = True
                    self.put(clk_edge_sample, self.samplenum, self.out_ann,
                             [5, ['CLOCK pulse only {} sample(s): raise the sample rate'.format(self.samplenum - clk_edge_sample),
                                  'Sample rate too low', 'Rate!']])
                continue
            clk_edge_sample = self.samplenum
            # A clock edge: does it count?
            if use_qual and qual != qual_active:            # unassigned QUAL: every clock counts
                continue
            if stop_pending and gate_is_open:
                # Stop sampling: this clock isn't part of the window.
                gate_is_open = False
                stop_pending = False
                if annbits:
                    self.putb(last_samplenum, [3, ['STOP', 'STP', 'P']])
                self.putsig(sample_start, self.samplenum, shiftreg, clocks)
                shiftreg = 0
                sample_start = None
            if start_pending and not gate_is_open:
                # Start sampling: this clock is the first of the window.
                gate_is_open = True
                start_pending = False
                sample_start = self.samplenum
                started = True
                clocks = 0
            if gate_is_open:
                if annbits:
                    if started:
                        s = '<{}>'.format(data)
                        self.putb(last_samplenum, [2, ['START' + s, 'STR' + s, 'S' + s]])
                        started = False
                    else:
                        self.putb(last_samplenum, [data, [str(data)]])
                clocks += 1
                incoming = (bin(shiftreg & 0x0291).count('1') + data) & 1
                shiftreg = (incoming << 15) | (shiftreg >> 1)
            last_samplenum = self.samplenum
