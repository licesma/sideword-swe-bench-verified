---
style: numpy
---

## <module> {doc}

==========
Font table
==========

Matplotlib's font support is provided by the FreeType library.

Here, we use `~.Axes.table` to draw a table that shows the glyphs by Unicode
codepoint. For brevity, the table only contains the first 256 glyphs.

The example is a full working script. You can download it and use it to
investigate a font by running ::

    python font_table.py /path/to/font/file


## print_glyphs {doc}

    Print the all glyphs in the given font file to stdout.

    Parameters
    ----------
    path : str or None
        The path to the font file.  If None, use Matplotlib's default font.
    

## print_glyphs#if:path is None/assign:path/arg:fm.FontProperties() {trail}
The default font.

## draw_font_table {doc}

    Draw a font table of the first 255 chars of the given font.

    Parameters
    ----------
    path : str or None
        The path to the font file.  If None, use Matplotlib's default font.
    

## draw_font_table#if:path is None/assign:path/arg:fm.FontProperties() {trail}
The default font.

## draw_font_table#assign:codes {lead}
A charmap is a mapping of "character codes" (in the sense of a character
encoding, e.g. latin-1) to glyph indices (i.e. the internal storage table
of the font face).
In FreeType>=2.1, a Unicode charmap (i.e. mapping Unicode codepoints)
is selected by default.  Moreover, recent versions of FreeType will
automatically synthesize such a charmap if the font does not include one
(this behavior depends on the font format; for example it is present
since FreeType 2.0 for Type 1 fonts but only since FreeType 2.8 for
TrueType (actually, SFNT) fonts).
The code below (specifically, the ``chr(char_code)`` call) assumes that
we have indeed selected a Unicode charmap.

## draw_font_table#for:key, cell in table.get_celld().items()/if:row > 0 and col > -1 {trail}
Beware of table's idiosyncratic indexing...
