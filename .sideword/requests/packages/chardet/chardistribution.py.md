---
style: plain
---

## <module> {lead}
\####################### BEGIN LICENSE BLOCK ########################
The Original Code is Mozilla Communicator client code.

The Initial Developer of the Original Code is
Netscape Communications Corporation.
Portions created by the Initial Developer are Copyright (C) 1998
the Initial Developer. All Rights Reserved.

Contributor(s):
  Mark Pilgrim - port to Python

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

## CharDistributionAnalysis._mCharToFreqOrder {lead}
Mapping table to get frequency order from char order (get from
GetOrder())

## CharDistributionAnalysis._mTableSize {trail}
Size of above table

## CharDistributionAnalysis._mTypicalDistributionRatio {lead}
This is a constant value which varies from language to language,
used in calculating confidence.  See
http://www.mozilla.org/projects/intl/UniversalCharsetDetection.html
for further detail.

## CharDistributionAnalysis.reset {doc}
reset analyser, clear any state

## CharDistributionAnalysis._mDone {lead}
If this flag is set to True, detection is done and conclusion has
been made

## CharDistributionAnalysis._mTotalChars {trail}
Total characters encountered

## CharDistributionAnalysis._mFreqChars {lead}
The number of characters whose frequency order is less than 512

## CharDistributionAnalysis.feed {doc}
feed a character with known length

## CharDistributionAnalysis.feed#if:aCharLen == 2/assign:order {lead}
we only care about 2-bytes character in our distribution analysis

## CharDistributionAnalysis.feed#if:order >= 0/if:order < self._mTableSize {lead}
order is valid

## CharDistributionAnalysis.get_confidence {doc}
return confidence based on existing data

## CharDistributionAnalysis.get_confidence#if:self._mTotalChars <= 0 or self._mFreqChars <= MINIMUM_DATA_THRESHOLD {lead}
if we didn't receive any character in our consideration range,
return negative answer

## CharDistributionAnalysis.get_confidence#return {lead}
normalize confidence (we don't want to be 100% sure)

## CharDistributionAnalysis.got_enough_data#return {lead}
It is not necessary to receive all data to draw conclusion.
For charset detection, certain amount of data is enough

## CharDistributionAnalysis.get_order#return {lead}
We do not handle characters based on the original encoding string,
but convert this encoding string to a number, here called order.
This allows multiple encodings of a language to share one frequency
table.

## EUCTWDistributionAnalysis.get_order#assign:first_char {lead}
for euc-TW encoding, we are interested
  first  byte range: 0xc4 -- 0xfe
  second byte range: 0xa1 -- 0xfe
no validation needed here. State machine has done that

## EUCKRDistributionAnalysis.get_order#assign:first_char {lead}
for euc-KR encoding, we are interested
  first  byte range: 0xb0 -- 0xfe
  second byte range: 0xa1 -- 0xfe
no validation needed here. State machine has done that

## GB2312DistributionAnalysis.get_order#assign:first_char, second_char {lead}
for GB2312 encoding, we are interested
 first  byte range: 0xb0 -- 0xfe
 second byte range: 0xa1 -- 0xfe
no validation needed here. State machine has done that

## Big5DistributionAnalysis.get_order#assign:first_char, second_char {lead}
for big5 encoding, we are interested
  first  byte range: 0xa4 -- 0xfe
  second byte range: 0x40 -- 0x7e , 0xa1 -- 0xfe
no validation needed here. State machine has done that

## SJISDistributionAnalysis.get_order#assign:first_char, second_char {lead}
for sjis encoding, we are interested
  first  byte range: 0x81 -- 0x9f , 0xe0 -- 0xfe
  second byte range: 0x40 -- 0x7e,  0x81 -- oxfe
no validation needed here. State machine has done that

## EUCJPDistributionAnalysis.get_order#assign:char {lead}
for euc-JP encoding, we are interested
  first  byte range: 0xa0 -- 0xfe
  second byte range: 0xa1 -- 0xfe
no validation needed here. State machine has done that
