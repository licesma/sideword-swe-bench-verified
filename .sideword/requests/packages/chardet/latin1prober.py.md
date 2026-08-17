---
style: plain
---

## <module> {lead}
\####################### BEGIN LICENSE BLOCK ########################
The Original Code is Mozilla Universal charset detector code.

The Initial Developer of the Original Code is
Netscape Communications Corporation.
Portions created by the Initial Developer are Copyright (C) 2001
the Initial Developer. All Rights Reserved.

Contributor(s):
  Mark Pilgrim - port to Python
  Shy Shalom - original C code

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

## UDF {trail}
undefined

## OTH {trail}
other

## ASC {trail}
ascii capital letter

## ASS {trail}
ascii small letter

## ACV {trail}
accent capital vowel

## ACO {trail}
accent capital other

## ASV {trail}
accent small vowel

## ASO {trail}
accent small other

## CLASS_NUM {trail}
total classes

## Latin1_CharToClass#item:OTH~1 {trail}
00 - 07

## Latin1_CharToClass#item:OTH~9 {trail}
08 - 0F

## Latin1_CharToClass#item:OTH~17 {trail}
10 - 17

## Latin1_CharToClass#item:OTH~25 {trail}
18 - 1F

## Latin1_CharToClass#item:OTH~33 {trail}
20 - 27

## Latin1_CharToClass#item:OTH~41 {trail}
28 - 2F

## Latin1_CharToClass#item:OTH~49 {trail}
30 - 37

## Latin1_CharToClass#item:OTH~57 {trail}
38 - 3F

## Latin1_CharToClass#item:OTH~65 {trail}
40 - 47

## Latin1_CharToClass#item:ASC~8 {trail}
48 - 4F

## Latin1_CharToClass#item:ASC~16 {trail}
50 - 57

## Latin1_CharToClass#item:ASC~24 {trail}
58 - 5F

## Latin1_CharToClass#item:OTH~71 {trail}
60 - 67

## Latin1_CharToClass#item:ASS~8 {trail}
68 - 6F

## Latin1_CharToClass#item:ASS~16 {trail}
70 - 77

## Latin1_CharToClass#item:ASS~24 {trail}
78 - 7F

## Latin1_CharToClass#item:OTH~77 {trail}
80 - 87

## Latin1_CharToClass#item:OTH~83 {trail}
88 - 8F

## Latin1_CharToClass#item:UDF~4 {trail}
90 - 97

## Latin1_CharToClass#item:OTH~93 {trail}
98 - 9F

## Latin1_CharToClass#item:OTH~96 {trail}
A0 - A7

## Latin1_CharToClass#item:OTH~104 {trail}
A8 - AF

## Latin1_CharToClass#item:OTH~112 {trail}
B0 - B7

## Latin1_CharToClass#item:OTH~120 {trail}
B8 - BF

## Latin1_CharToClass#item:ACV~1 {trail}
C0 - C7

## Latin1_CharToClass#item:ACV~7 {trail}
C8 - CF

## Latin1_CharToClass#item:ACO~7 {trail}
D0 - D7

## Latin1_CharToClass#item:ACV~20 {trail}
D8 - DF

## Latin1_CharToClass#item:ASV~1 {trail}
E0 - E7

## Latin1_CharToClass#item:ASV~7 {trail}
E8 - EF

## Latin1_CharToClass#item:ASO~7 {trail}
F0 - F7

## Latin1_CharToClass#item:ASV~20 {trail}
F8 - FF

## Latin1ClassModel {lead}
0 : illegal
1 : very unlikely
2 : normal
3 : very likely

## Latin1ClassModel#item:0~1 {lead}
UDF OTH ASC ASS ACV ACO ASV ASO

## Latin1ClassModel#item:0~1 {trail}
UDF

## Latin1ClassModel#item:0~9 {trail}
OTH

## Latin1ClassModel#item:0~10 {trail}
ASC

## Latin1ClassModel#item:0~11 {trail}
ASS

## Latin1ClassModel#item:0~12 {trail}
ACV

## Latin1ClassModel#item:0~13 {trail}
ACO

## Latin1ClassModel#item:0~14 {trail}
ASV

## Latin1ClassModel#item:0~15 {trail}
ASO

## Latin1Prober.get_confidence#assign:confidence {lead}
lower the confidence of latin1 so that other more accurate
detector can take priority.
