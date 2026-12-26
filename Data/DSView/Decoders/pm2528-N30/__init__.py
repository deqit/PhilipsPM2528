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
PM2528 N30: takes the place of the Galvanic Separation card (N30) of the
Philips PM2528 multimeter. It turns the CPU bus signals at socket X30 into the
serial lines for the option boards: DA0, CLOCK, DLEN1, DLEN2, DLEN3 and DA1.
Decoders for the option boards (N31, N32, N34) can be stacked on top.
'''

from .pd import Decoder
