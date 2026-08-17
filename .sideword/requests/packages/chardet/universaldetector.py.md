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

## <module>#import:.latin1prober/item:Latin1Prober {trail}
windows-1252

## <module>#import:.mbcsgroupprober/item:MBCSGroupProber {trail}
multi-byte character sets

## <module>#import:.sbcsgroupprober/item:SBCSGroupProber {trail}
single-byte character sets

## <module>#import:.escprober/item:EscCharSetProber {trail}
ISO-2122, etc.

## UniversalDetector.feed#if:not self._mGotData/if:aBuf[:3] == codecs.BOM_UTF8 {lead}
If the data starts with BOM, we know it is UTF

## UniversalDetector.feed#if:not self._mGotData/if:aBuf[:3] == codecs.BOM_UTF8/assign:self.result {lead}
EF BB BF  UTF-8 with BOM

## UniversalDetector.feed#if:not self._mGotData/if:aBuf[:3] == codecs.BOM_UTF8/elif:aBuf[:4] == codecs.BOM_UTF32_LE/assign:self.result {lead}
FF FE 00 00  UTF-32, little-endian BOM

## UniversalDetector.feed#if:not self._mGotData/if:aBuf[:3] == codecs.BOM_UTF8/elif:aBuf[:4] == codecs.BOM_UTF32_BE/assign:self.result {lead}
00 00 FE FF  UTF-32, big-endian BOM

## UniversalDetector.feed#if:not self._mGotData/if:aBuf[:3] == codecs.BOM_UTF8/elif:aBuf[:4] == b'\xFE\xFF\x00\x00'/assign:self.result {lead}
FE FF 00 00  UCS-4, unusual octet order BOM (3412)

## UniversalDetector.feed#if:not self._mGotData/if:aBuf[:3] == codecs.BOM_UTF8/elif:aBuf[:4] == b'\x00\x00\xFF\xFE'/assign:self.result {lead}
00 00 FF FE  UCS-4, unusual octet order BOM (2143)

## UniversalDetector.feed#if:not self._mGotData/if:aBuf[:3] == codecs.BOM_UTF8/elif:aBuf[:2] == codecs.BOM_LE/assign:self.result {lead}
FF FE  UTF-16, little endian BOM

## UniversalDetector.feed#if:not self._mGotData/if:aBuf[:3] == codecs.BOM_UTF8/elif:aBuf[:2] == codecs.BOM_BE/assign:self.result {lead}
FE FF  UTF-16, big endian BOM
