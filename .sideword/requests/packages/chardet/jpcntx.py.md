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

## jp2CharContext {lead}
This is hiragana 2-char sequence table, the number in each cell represents its frequency category

## JapaneseContextAnalysis._mTotalRel {trail}
total sequence received

## JapaneseContextAnalysis._mRelSample {lead}
category counters, each interger counts sequence in its category

## JapaneseContextAnalysis._mNeedToSkipCharNum {lead}
if last byte in current buffer is not the last byte of a character,
we need to know how many bytes to skip in next buffer

## JapaneseContextAnalysis._mLastCharOrder {trail}
The order of previous char

## JapaneseContextAnalysis._mDone {lead}
If this flag is set to True, detection is done and conclusion has
been made

## JapaneseContextAnalysis.feed#assign:i {lead}
The buffer we got is byte oriented, and a character may span in more than one
buffers. In case the last one or two byte in last buffer is not
complete, we record how many byte needed to complete that character
and skip these bytes here.  We can choose to record those bytes as
well and analyse the character once it is complete, but since a
character will not make much difference, by simply skipping
this character will simply our logic and improve performance.

## JapaneseContextAnalysis.get_confidence#if:self._mTotalRel > MINIMUM_DATA_THRESHOLD {lead}
This is just one way to calculate confidence. It works well for me.

## SJISContextAnalysis.get_order#assign:first_char {lead}
find out current char's byte length

## SJISContextAnalysis.get_order#if:len(aBuf) > 1 {lead}
return its order if it is hiragana

## EUCJPContextAnalysis.get_order#assign:first_char {lead}
find out current char's byte length

## EUCJPContextAnalysis.get_order#if:len(aBuf) > 1 {lead}
return its order if it is hiragana
