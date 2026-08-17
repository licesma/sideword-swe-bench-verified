---
style: google
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Unicode and some other ASCII characters can be used to create programs that run
much different compared to what a human reader would expect from them.

PEP 672 lists some examples.
See: https://www.python.org/dev/peps/pep-0672/

The following checkers are intended to make users are aware of these issues.


## BIDI_UNICODE {lead~1}
Based on:
https://golangexample.com/go-linter-which-checks-for-dangerous-unicode-character-sequences/
We use '\u' because it doesn't require a map lookup and is therefore faster

## BIDI_UNICODE#item:"\u202A" {trail}
\N{LEFT-TO-RIGHT EMBEDDING}

## BIDI_UNICODE#item:"\u202B" {trail}
\N{RIGHT-TO-LEFT EMBEDDING}

## BIDI_UNICODE#item:"\u202C" {trail}
\N{POP DIRECTIONAL FORMATTING}

## BIDI_UNICODE#item:"\u202D" {trail}
\N{LEFT-TO-RIGHT OVERRIDE}

## BIDI_UNICODE#item:"\u202E" {trail}
\N{RIGHT-TO-LEFT OVERRIDE}

## BIDI_UNICODE#item:"\u2066" {trail}
\N{LEFT-TO-RIGHT ISOLATE}

## BIDI_UNICODE#item:"\u2067" {trail}
\N{RIGHT-TO-LEFT ISOLATE}

## BIDI_UNICODE#item:"\u2068" {trail}
\N{FIRST STRONG ISOLATE}

## BIDI_UNICODE#item:"\u2069" {trail}
\N{POP DIRECTIONAL ISOLATE}

## BIDI_UNICODE#item:"\u200F" {lead}
The following was part of PEP 672:
https://www.python.org/dev/peps/pep-0672/
so the list above might not be complete

## BIDI_UNICODE#item:"\u200F" {trail}
\n{RIGHT-TO-LEFT MARK}

## BIDI_UNICODE {lead~2}
We don't use
  "\u200E" # \n{LEFT-TO-RIGHT MARK}
as this is the default for latin files and can't be used
to hide code

## _BadChar {doc}
Representation of an ASCII char considered bad.

## _BadChar.description {doc}
Used for the detailed error message description.

## _BadChar.human_code {doc}
Used to generate the human readable error message.

## BAD_CHARS {lead}
Based on https://www.python.org/dev/peps/pep-0672/

## BAD_CHARS#item:_BadChar( "zero-width-space", "\u200B", "\\u200B", "E2515", "Invisible space character could hide real code execution.", )/arg:"zero-width-space" {lead}
Zero Width with Space. At the time of writing not accepted by Python.
But used in Trojan Source Examples, so still included and tested for.

## BAD_CHARS#item:_BadChar( "zero-width-space", "\u200B", "\\u200B", "E2515", "Invisible space character could hide real code execution.", )/arg:"\u200B" {trail}
\n{ZERO WIDTH SPACE}

## _line_length {doc}
Get the length of a string like line as displayed in an editor.

## _map_positions_to_result {doc}
Get all occurrences of search dict keys within line.

    Ignores Windows end of line and can handle bytes as well as string.
    Also takes care of encodings for which the length of an encoded code point does not
    default to 8 Bit.
    

## _map_positions_to_result#for:search_for, char in search_dict.items()/if:char.unescaped == "\r" and line.endswith(new_line) {lead}
Special Handling for Windows '\r\n'

## _map_positions_to_result#for:search_for, char in search_dict.items()/while:pos > 0/if:pos != ignore_pos/assign:col {lead}
Calculate the column

## BOM_SORTED_TO_CODEC#arg:(UNICODE_BOMS[codec], codec) for codec in ("utf-32le", "utf-32be", "utf-8", "utf-16le", "utf-16be") {lead}
Sorted by length of BOM of each codec

## _normalize_codec_name {doc}
Make sure the codec name is always given as defined in the BOM dict.

## _remove_bom {doc}
Remove the bom if given from a line.

## _encode_without_bom {doc}
Encode a string but remove the BOM.

## _byte_to_str_length {doc}
Return how many byte are usually(!) a character point.

## _cached_encode_search {doc}
A cached version of encode used for search pattern.

## _fix_utf16_32_line_stream {doc}
Handle line ending for UTF16 and UTF32 correctly.

    Currently, Python simply strips the required zeros after \n after the
    line ending. Leading to lines that can't be decoded properly
    

## _fix_utf16_32_line_stream#if:not codec.startswith("utf-16") and not codec.startswith("utf-32")/else/assign:content {lead}
First we get all the bytes in memory

## _fix_utf16_32_line_stream#if:not codec.startswith("utf-16") and not codec.startswith("utf-32")/else/assign:start {lead}
Now we split the line by the real new line in the correct encoding
we can't use split as it would strip the \n that we need

## _fix_utf16_32_line_stream#if:not codec.startswith("utf-16") and not codec.startswith("utf-32")/else/while:True/if:pos >= 0/else/if:content[start:] {lead}
Yield the rest and finish

## extract_codec_from_bom {doc}
Try to extract the codec (unicode only) by checking for the BOM.

    For details about BOM see https://unicode.org/faq/utf_bom.html#BOM

    Args:
        first_line: the first line of a file

    Returns:
        a codec name

    Raises:
        ValueError: if no codec was found
    

## UnicodeChecker {doc}
Check characters that could be used to hide bad code to humans.

    This includes:

    - Bidirectional Unicode (see https://trojansource.codes/)

    - Bad ASCII characters (see PEP672)

        If a programmer requires to use such a character they should use the escaped
        version, that is also much easier to read and does not depend on the editor used.

    The Checker also includes a check that UTF-16 and UTF-32 are not used to encode
    Python files.

    At the time of writing Python supported only UTF-8. See
    https://stackoverflow.com/questions/69897842/ and https://bugs.python.org/issue1503789
    for background.
    

## UnicodeChecker.msgs#key:E2501/item:"UTF-16 and UTF-32 aren't backward compatible. Use UTF-8 instead" {lead}
This error will be only displayed to users once Python Supports
UTF-16/UTF-32 (if at all)

## UnicodeChecker._find_line_matches {doc}
Find all matches of BAD_CHARS within line.

        Args:
            line: the input
            codec: that will be used to convert line/or search string into

        Return:
            A dictionary with the column offset and the BadASCIIChar
        

## UnicodeChecker._find_line_matches#try {lead}
We try to decode in Unicode to get the correct column offset
if we would use bytes, it could be off because UTF-8 has no fixed length

## UnicodeChecker._find_line_matches#try/except:UnicodeDecodeError/assign:line_search_byte {lead}
If we can't decode properly, we simply use bytes, even so the column offsets
might be wrong a bit, but it is still better then nothing

## UnicodeChecker._find_line_matches#try/except:UnicodeDecodeError/for:char in BAD_CHARS/with:contextlib.suppress(UnicodeDecodeError) {lead}
Some characters might not exist in all encodings

## UnicodeChecker._determine_codec {doc}
Determine the codec from the given stream.

        first tries https://www.python.org/dev/peps/pep-0263/
        and if this fails also checks for BOMs of UTF-16 and UTF-32
        to be future-proof.

        Args:
            stream: The byte stream to analyse

        Returns: A tuple consisting of:
                  - normalized codec name
                  - the line in which the codec was found

        Raises:
            SyntaxError: if failing to detect codec
        

## UnicodeChecker._determine_codec#try/assign:codec, lines {lead}
First try to detect encoding with PEP 263
Doesn't work with UTF-16/32 at the time of writing
see https://bugs.python.org/issue1503789

## UnicodeChecker._determine_codec#try/assign:codec_definition_line {lead}
lines are empty if UTF-8 BOM is found

## UnicodeChecker._determine_codec#try/except:SyntaxError/call:stream.seek {lead}
Codec could not be detected by Python, we try manually to check for
UTF 16/32 BOMs, which aren't supported by Python at the time of writing.
This is only included to be future save and handle these codecs as well

## UnicodeChecker._determine_codec#try/except:SyntaxError/try/except:ValueError/raise:e {lead}
Failed to detect codec, so the syntax error originated not from
UTF16/32 codec usage. So simply raise the error again.

## UnicodeChecker._check_codec {doc}
Check validity of the codec.

## UnicodeChecker._check_codec#if:codec != "utf-8"/call:self.add_message/arg:line {lead}
Currently Nodes will lead to crashes of pylint
node=node,

## UnicodeChecker._check_invalid_chars {doc}
Look for chars considered bad.

## UnicodeChecker._check_invalid_chars#for:col, char in matches.items()/call:self.add_message/arg:line {lead}
Currently Nodes will lead to crashes of pylint
node=node,

## UnicodeChecker._check_bidi_chars {doc}
Look for Bidirectional Unicode, if we use unicode.

## UnicodeChecker._check_bidi_chars#for:dangerous in BIDI_UNICODE/if:_cached_encode_search(dangerous, codec) in line/call:self.add_message {lead}
Note that we don't add a col_offset on purpose:
  Using these unicode characters it depends on the editor
  how it displays the location of characters in the line.
  So we mark the complete line.

## UnicodeChecker._check_bidi_chars#for:dangerous in BIDI_UNICODE/if:_cached_encode_search(dangerous, codec) in line/call:self.add_message/arg:line {lead}
Currently Nodes will lead to crashes of pylint
node=node,

## UnicodeChecker._check_bidi_chars#for:dangerous in BIDI_UNICODE/if:_cached_encode_search(dangerous, codec) in line/call:self.add_message/arg:col_offset {lead}
We mark the complete line, as bidi controls make it hard
to determine the correct cursor position within an editor

## UnicodeChecker._check_bidi_chars#for:dangerous in BIDI_UNICODE/if:_cached_encode_search(dangerous, codec) in line/break {lead}
We look for bidirectional unicode only once per line
as we mark the complete line anyway

## UnicodeChecker.process_module {doc}
Perform the actual check by checking module stream.

## UnicodeChecker.process_module#with:node.stream()/for:(lineno, line) in enumerate( _fix_utf16_32_line_stream(stream, codec), start=1 ) {lead}
Check for invalid content (controls/chars)
