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

## POSITIVE_CAT {post}
NEGATIVE_CAT = 0

## SingleByteCharSetProber._mReversed {lead}
TRUE if we need to reverse every pair in the model lookup

## SingleByteCharSetProber._mNameProber {lead}
Optional auxiliary prober for name decision

## SingleByteCharSetProber._mLastOrder {lead}
char order of last character

## SingleByteCharSetProber._mFreqChar {lead}
characters that fall in our sampling range

## SingleByteCharSetProber.feed#for:c in aBuf/if:order < SAMPLE_SIZE/if:self._mLastOrder < SAMPLE_SIZE/if:not self._mReversed/else {trail}
reverse the order of the letters in the lookup
