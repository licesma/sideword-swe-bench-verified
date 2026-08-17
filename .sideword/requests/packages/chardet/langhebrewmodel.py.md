---
style: plain
---

## <module> {lead}
\####################### BEGIN LICENSE BLOCK ########################
The Original Code is Mozilla Universal charset detector code.

The Initial Developer of the Original Code is
         Simon Montagu
Portions created by the Initial Developer are Copyright (C) 2005
the Initial Developer. All Rights Reserved.

Contributor(s):
  Mark Pilgrim - port to Python
  Shy Shalom - original C code
  Shoshannah Forbes - original C code (?)

This library is free software; you can redistribute it and/or
modify it under the terms of the GNU Lesser General Public
License as published by the Free Software Foundation; either
version 2.1 of the License, or (at your option) any later version.

This library is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
Lesser General Public License for more details.

You should have received a copy of the GNU Lesser General Public
License along with this library; if not, write to the Free Software
Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA
02110-1301  USA
\######################## END LICENSE BLOCK #########################

## win1255_CharToOrderMap {lead~1}
255: Control characters that usually does not exist in any text
254: Carriage/Return
253: symbol (punctuation) that does not belong to word
252: 0 - 9

## win1255_CharToOrderMap {lead~2}
Windows-1255 language model
Character Mapping Table:

## win1255_CharToOrderMap#item:255~1 {trail}
00

## win1255_CharToOrderMap#item:255~15 {trail}
10

## win1255_CharToOrderMap#item:253~1 {trail}
20

## win1255_CharToOrderMap#item:252~1 {trail}
30

## win1255_CharToOrderMap#item:253~23 {trail}
40

## win1255_CharToOrderMap#item:78 {trail}
50

## win1255_CharToOrderMap#item:253~29 {trail}
60

## win1255_CharToOrderMap#item:66 {trail}
70

## HebrewLangModel {lead}
Model Table:
total sequences: 100%
first 512 sequences: 98.4004%
first 1024 sequences: 1.5981%
rest  sequences:      0.087%
negative sequences:   0.0015%
