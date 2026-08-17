---
style: plain
---

## <module> {lead}

Copyright 2010-2012, Google Inc.
Author: Mikhail Kashkin (mkashkin@gmail.com)
Author: Raph Levien (<firstname.lastname>@gmail.com)
Author: Dave Crossland (dave@understandinglimited.com)

  Licensed under the Apache License, Version 2.0 (the "License");
  you may not use this file except in compliance with the License.
  You may obtain a copy of the License at

      http://www.apache.org/licenses/LICENSE-2.0

  Unless required by applicable law or agreed to in writing, software
  distributed under the License is distributed on an "AS IS" BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  See the License for the specific language governing permissions and
  limitations under the License.

Version 1.01 Released 2012-03-27

A script for subsetting a font, using FontForge. See README for details.

## <module>#import:getopt {lead}
TODO 2013-04-08 ensure the menu files are as compact as possible by default, similar to subset.pl
TODO 2013-05-22 in Arimo, the latin subset doesn't include ; but the greek does. why on earth is this happening?

## subset_font_raw#if:'--namelist' in opts/assign:nam_fn {lead}
2010-12-06 DC To allow setting namelist filenames,
change getopt.gnu_getopt from namelist to namelist=
and invert comments on following 2 lines
nam_fn = opts['--namelist']

## subset_font_raw#if:'--new' in opts/call:font.selection.select {lead}
This is a hack - it should have been taken care of above.

## subset_font_raw#if:'--roundtrip' in opts/assign:font2 {lead}
FontForge apparently contains a bug where it incorrectly calculates
the advanceWidthMax in the hhea table, and a workaround is to open
and re-generate

## subset_font {post}
2011-02-14 DC this needs to only happen with --namelist is used
       os.rename(font_out_raw + '.nam', font_out + '.nam')

## getsubset#assign:quotes~1/item:0x2013 {trail}
endash

## getsubset#assign:quotes~2/item:0x2014 {trail}
emdash

## getsubset#assign:quotes~3/item:0x2018 {trail}
quoteleft

## getsubset#assign:quotes~4/item:0x2019 {trail}
quoteright

## getsubset#assign:quotes~5/item:0x201A {trail}
quotesinglbase

## getsubset#assign:quotes~6/item:0x201C {trail}
quotedblleft

## getsubset#assign:quotes~7/item:0x201D {trail}
quotedblright

## getsubset#assign:quotes~8/item:0x201E {trail}
quotedblbase

## getsubset#assign:quotes~9/item:0x2022 {trail}
bullet

## getsubset#assign:quotes~10/item:0x2039 {trail}
guilsinglleft

## getsubset#assign:quotes~11/item:0x203A {trail}
guilsinglright

## getsubset#assign:latin~1/arg:0x20 {trail}
Basic Latin (A-Z, a-z, numbers)

## getsubset#assign:latin~2/arg:0xa0 {trail}
Western European symbols and diacritics

## getsubset#assign:latin~3/item:0x20ac {trail}
Euro

## getsubset#assign:latin~4/item:0x0152 {trail}
OE

## getsubset#assign:latin~5/item:0x0153 {trail}
oe

## getsubset#assign:latin~6/item:0x003b {trail}
semicolon

## getsubset#assign:latin~7/item:0x00b7 {trail}
periodcentered

## getsubset#assign:latin~8/item:0x0131 {trail}
dotlessi

## getsubset#assign:latin~9/item:0x02c6 {trail}
circumflex

## getsubset#assign:latin~10/item:0x02da {trail}
ring

## getsubset#assign:latin~11/item:0x02dc {trail}
tilde

## getsubset#assign:latin~12/item:0x2074 {trail}
foursuperior

## getsubset#assign:latin~13/item:0x2215 {trail}
division slash

## getsubset#assign:latin~14/item:0x2044 {trail}
fraction slash

## getsubset#assign:latin~15/item:0xe0ff {trail}
PUA: Font logo

## getsubset#assign:latin~16/item:0xeffd {trail}
PUA: Font version number

## getsubset#assign:latin~17/item:0xf000 {trail}
PUA: font ppem size indicator: run `ftview -f 1255 10 Ubuntu-Regular.ttf` to see it in action!

## getsubset#if:'latin-ext' in subset/assign:result {lead}
These ranges include Extended A, B, C, D, and Additional with the
exception of Vietnamese, which is a separate range

## getsubset#if:'vietnamese' in subset/assign:result {lead}
2011-07-16 DC: Charset from http://vietunicode.sourceforge.net/charset/ + U+1ef9 from Fontaine

## getsubset#if:'greek' in subset/assign:result {lead}
Could probably be more aggressive here and exclude archaic characters,
but lack data

## getsubset#if:'cyrillic' in subset/assign:result {lead}
Based on character frequency analysis

## getsubset#if:'cyrillic-ext' in subset/assign:result {lead}
0x2116 is the russian No, a number abbreviation similar to the latin #, suggested by Alexei Vanyashin

## getsubset#if:'arabic' in subset/assign:result {lead}
Based on Droid Arabic Kufi 1.0

## getsubset#if:'arabic' in subset/assign:result/item:0x063b {lead}
Added from https://groups.google.com/d/topic/googlefontdirectory-discuss/MwlMWMPNCXs/discussion

## getsubset#if:'dejavu-ext' in subset/assign:font {lead}
add all glyphnames ending in .display

## Sfnt {lead}
code for extracting vertical metrics from a TrueType font

## extract_vert_to_script {lead}
Extract vertical metrics data directly out of font file, and emit
script code to set the values in the generated font. This is a (rather
ugly) workaround for the issue described in:
http://sourceforge.net/mailarchive/forum.php?thread_name=20100906085718.GB1907%40khaled-laptop&forum_name=fontforge-users
