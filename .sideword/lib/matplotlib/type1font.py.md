---
style: plain
---

## _TokenType {lead}
token types

## Type1Font {doc}

    A class representing a Type-1 font, for use by backends.

    Attributes
    ----------
    parts : tuple
        A 3-tuple of the cleartext part, the encrypted part, and the finale of
        zeros.

    prop : Dict[str, Any]
        A dictionary of font properties.

    

## Type1Font.__init__ {doc}

        Initialize a Type-1 font. *input* can be either the file name of
        a pfb file or a 3-tuple of already-decoded Type-1 font parts.
        

## Type1Font._read {doc}

        Read the font from a file, decoding into usable parts.
        

## Type1Font._read#while:rawdata/if:type == 1 {trail}
ASCII text: include verbatim

## Type1Font._read#while:rawdata/if:type == 1/elif:type == 2 {trail}
binary data: encode in hexadecimal

## Type1Font._read#while:rawdata/if:type == 1/elif:type == 3 {trail}
end of file

## Type1Font._split {doc}

        Split the Type 1 font into its three main parts.

        The three parts are: (1) the cleartext part, which ends in a
        eexec operator; (2) the encrypted part; (3) the fixed part,
        which contains 512 ASCII zeros possibly divided on various
        lines, a cleartomark operator, and possibly something else.
        

## Type1Font._split#assign:idx~1 {lead}
Cleartext part: just find the eexec and skip whitespace

## Type1Font._split#assign:idx~3 {lead}
Encrypted part: find the cleartomark operator and count
zeros backward

## Type1Font._split#assign:binary {lead}
Convert encrypted part to binary (if we read a pfb file, we may end
up converting binary to hexadecimal to binary again; but if we read
a pfa file, this part is already in hex, and I am not quite sure if
even the pfb format guarantees that it will be in binary).

## Type1Font._tokens {doc}

        A PostScript tokenizer. Yield (token, value) pairs such as
        (_TokenType.whitespace, '   ') or (_TokenType.name, '/Foobar').
        

## Type1Font._tokens#while:pos < len(text)/if:match/elif:text[pos] == b'('/while:depth/if:match.group() == b'('/else {trail}
a backslash - skip the next character

## Type1Font._parse {doc}

        Find the values of various font properties. This limited kind
        of parsing is described in Chapter 10 "Adobe Type Manager
        Compatibility" of the Type-1 spec.
        

## Type1Font._parse#assign:prop {lead}
Start with reasonable defaults

## Type1Font._parse#assign:convert {lead}
The spec calls this an ASCII format; in Python 2.x we could
just treat the strings and names as opaque bytes but let's
turn them into proper Unicode, and be lenient in case of high bytes.

## Type1Font._parse#for:token, value in filtered/if:token is _TokenType.name and value.startswith(b'/')/if:token is _TokenType.name/else {trail}
more complicated value such as an array

## Type1Font._parse#if:'FontName' not in prop {lead}
Fill in the various *Name properties

## Type1Font._transformer.fontmatrix#assign:as_string {lead}
Not directly using `b'%a' % x for x in array` for now as that
produces longer reprs on numpy<1.14, causing test failures.

## Type1Font._transformer.replace.replacer#assign:token, value~1/arg:tokens {trail}
name, e.g., /FontMatrix

## Type1Font._transformer.replace.replacer#assign:token, value~2/arg:tokens {trail}
possible whitespace

## Type1Font._transformer.replace.replacer#if:value != b'[' {trail}
name/number/etc.

## Type1Font._transformer.replace.replacer#if:value != b'['/else {trail}
array, e.g., [1 2 3]

## Type1Font.transform {doc}

        Transform the font by slanting or extending. *effects* should
        be a dict where ``effects['slant']`` is the tangent of the
        angle that the font is to be slanted to the right (so negative
        values slant to the left) and ``effects['extend']`` is the
        multiplier by which the font is to be extended (so values less
        than 1.0 condense). Returns a new :class:`Type1Font` object.
        
