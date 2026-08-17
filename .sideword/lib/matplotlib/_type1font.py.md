---
style: numpy
---

## <module> {doc}

A class representing a Type 1 font.

This version reads pfa and pfb files and splits them for embedding in
pdf files. It also supports SlantFont and ExtendFont transformations,
similarly to pdfTeX and friends. There is no support yet for subsetting.

Usage::

    font = Type1Font(filename)
    clear_part, encrypted_part, finale = font.parts
    slanted_font = font.transform({'slant': 0.167})
    extended_font = font.transform({'extend': 1.2})

Sources:

* Adobe Technical Note #5040, Supporting Downloadable PostScript
  Language Fonts.

* Adobe Type 1 Font Format, Adobe Systems Incorporated, third printing,
  v1.1, 1993. ISBN 0-201-57044-0.


## _Token {doc}

    A token in a PostScript stream.

    Attributes
    ----------
    pos : int
        Position, i.e. offset from the beginning of the data.
    raw : str
        Raw text of the token.
    kind : str
        Description of the token (for debugging or testing).
    

## _Token.endpos {doc}
Position one past the end of the token

## _Token.is_keyword {doc}
Is this a name token with one of the names?

## _Token.is_slash_name {doc}
Is this a name token that starts with a slash?

## _Token.is_delim {doc}
Is this a delimiter token?

## _Token.is_number {doc}
Is this a number token?

## _tokenize {doc}

    A generator that produces _Token instances from Type-1 font code.

    The consumer of the generator may send an integer to the tokenizer to
    indicate that the next token should be _BinaryToken of the given length.

    Parameters
    ----------
    data : bytes
        The data of the font to tokenize.

    skip_ws : bool
        If true, the generator will drop any _WhitespaceTokens from the output.
    

## _tokenize#while:pos < len(text)/if:match/elif:text[pos] == '('/assign:start {lead}
PostScript string rules:
- parentheses must be balanced
- backslashes escape backslashes and parens
- also codes \n\r\t\b\f and octal escapes are recognized
- other backslashes do not escape anything

## _tokenize#while:pos < len(text)/if:match/elif:text[pos] == '('/while:depth/if:match.group() == '('/else {trail}
a backslash

## _tokenize#while:pos < len(text)/if:match/elif:text[pos] == '('/while:depth/if:match.group() == '('/else/if:char in r'\()nrtbf'/else/if:octal/else/pass {trail}
non-escaping backslash

## _expression {doc}

    Consume some number of tokens and return a balanced PostScript expression.

    Parameters
    ----------
    initial : _Token
        The token that triggered parsing a balanced expression.
    tokens : iterator of _Token
        Following tokens.
    data : bytes
        Underlying data that the token positions point to.

    Returns
    -------
    _BalancedExpression
    

## Type1Font {doc}

    A class representing a Type-1 font, for use by backends.

    Attributes
    ----------
    parts : tuple
        A 3-tuple of the cleartext part, the encrypted part, and the finale of
        zeros.

    decrypted : bytes
        The decrypted form of ``parts[1]``.

    prop : dict[str, Any]
        A dictionary of font properties. Noteworthy keys include:

        - FontName: PostScript name of the font
        - Encoding: dict from numeric codes to glyph names
        - FontMatrix: bytes object encoding a matrix
        - UniqueID: optional font identifier, dropped when modifying the font
        - CharStrings: dict from glyph names to byte code
        - Subrs: array of byte code subroutines
        - OtherSubrs: bytes object encoding some PostScript code
    

## Type1Font.__slots__#item:'parts' {post}
the _pos dict contains (begin, end) indices to parts[0] + decrypted
so that they can be replaced when transforming the font;
but since sometimes a definition appears in both parts[0] and decrypted,
_pos[name] is an array of such pairs

_abbr maps three standard abbreviations to their particular names in
this font (e.g. 'RD' is named '-|' in some fonts)

## Type1Font.__init__ {doc}

        Initialize a Type-1 font.

        Parameters
        ----------
        input : str or 3-tuple
            Either a pfb file name, or a 3-tuple of already-decoded Type-1
            font `~.Type1Font.parts`.
        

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

## Type1Font._split#if:zeros/call:_log.info {lead}
this may have been a problem on old implementations that
used the zeros as necessary padding

## Type1Font._split#assign:idx1 {lead}
Convert encrypted part to binary (if we read a pfb file, we may end
up converting binary to hexadecimal to binary again; but if we read
a pfa file, this part is already in hex, and I am not quite sure if
even the pfb format guarantees that it will be in binary).

## Type1Font._split#assign:idx1 {trail}
ensure an even number of bytes

## Type1Font._decrypt {doc}

        Decrypt ciphertext using the Type-1 font algorithm.

        The algorithm is described in Adobe's "Adobe Type 1 Font Format".
        The key argument can be an integer, or one of the strings
        'eexec' and 'charstring', which map to the key specified for the
        corresponding part of Type-1 fonts.

        The ndiscard argument should be an integer, usually 4.
        That number of bytes is discarded from the beginning of plaintext.
        

## Type1Font._encrypt {doc}

        Encrypt plaintext using the Type-1 font algorithm.

        The algorithm is described in Adobe's "Adobe Type 1 Font Format".
        The key argument can be an integer, or one of the strings
        'eexec' and 'charstring', which map to the key specified for the
        corresponding part of Type-1 fonts.

        The ndiscard argument should be an integer, usually 4. That
        number of bytes is prepended to the plaintext before encryption.
        This function prepends NUL bytes for reproducibility, even though
        the original algorithm uses random bytes, presumably to avoid
        cryptanalysis.
        

## Type1Font._parse {doc}

        Find the values of various font properties. This limited kind
        of parsing is described in Chapter 10 "Adobe Type Manager
        Compatibility" of the Type-1 spec.
        

## Type1Font._parse#assign:prop {lead}
Start with reasonable defaults

## Type1Font._parse#while:True/try~1 {lead}
See if there is a key to be assigned a value
e.g. /FontName in /FontName /Helvetica def

## Type1Font._parse#while:True/if:token.is_delim()~1/call:_expression {lead}
skip over this - we want top-level keys only

## Type1Font._parse#while:True/if:key in ('Subrs', 'CharStrings', 'Encoding', 'OtherSubrs') {lead}
Some values need special parsing

## Type1Font._parse#while:True/if:isinstance(token, _KeywordToken)/continue {lead}
constructs like
FontDirectory /Helvetica known {...} {...} ifelse
mean the key was not really a key

## Type1Font._parse#while:True/try~3 {lead}
look for a 'def' possibly preceded by access modifiers

## Type1Font._parse#while:True/if:kw.is_keyword('def', self._abbr['ND'], self._abbr['NP']) {lead}
sometimes noaccess def and readonly def are abbreviated

## Type1Font._parse#while:True/if:value == '{noaccess def}' {lead}
detect the standard abbreviations

## Type1Font._parse#if:'FontName' not in prop {lead}
Fill in the various *Name properties

## Type1Font._parse#assign:ndiscard {lead}
Decrypt the encrypted parts

## Type1Font._parse_charstrings#while:True/call:next/arg:tokens {trail}
usually RD or |-

## Type1Font._parse_encoding#assign:encoding {lead}
this only works for encodings that follow the Adobe manual
but some old fonts include non-compliant data - we log a warning
and return a possibly incomplete encoding

## Type1Font.transform {doc}

        Return a new font that is slanted and/or extended.

        Parameters
        ----------
        effects : dict
            A dict with optional entries:

            - 'slant' : float, default: 0
                Tangent of the angle that the font is to be slanted to the
                right. Negative values slant to the left.
            - 'extend' : float, default: 1
                Scaling factor for the font width. Values less than 1 condense
                the glyphs.

        Returns
        -------
        `Type1Font`
        
