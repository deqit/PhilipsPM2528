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
PM2528 N31: the Analog Output card (N31) of the Philips PM2528 multimeter.
Stack it on the PM2528 N30 decoder. It shows the reading that the CPU sends to
the card over DLEN1, and the output voltage that the card would make of it.
'''

from .pd import Decoder
