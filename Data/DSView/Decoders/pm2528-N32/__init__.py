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

'''
PM2528 N32: the IEC Bus Interface card (N32) of the Philips PM2528 multimeter.
Stack it on the PM2528 N30 decoder. It shows the words between the CPU and the
card (DLEN2, DLEN3 and DA1), the characters on the IEC bus and the messages
that they make: commands, readings and serial polls.
'''

from .pd import Decoder
