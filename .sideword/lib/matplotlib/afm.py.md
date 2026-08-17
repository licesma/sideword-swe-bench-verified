---
style: numpy
---

## _to_int#return {lead}
Some AFM files have floats where we are expecting ints -- there is
probably a better way to handle this (support floats, round rather
than truncate).  But I don't know what the best approach is now and
this change to _to_int should at least prevent mpl from crashing on
these JDH (2009-11-06)

## _to_float#if:isinstance(x, bytes) {lead}
Some AFM files use "," instead of "." as decimal separator -- this
shouldn't be ambiguous (unless someone is wicked enough to use "," as
thousands separator...).

## _to_float#if:isinstance(x, bytes)/assign:x {lead}
Encoding doesn't really matter -- if we have codepoints >127 the call
to float() will error anyways.

## _sanity_check {doc}

    Check if the file looks like AFM; if it doesn't, raise `RuntimeError`.
    

## _sanity_check#assign:pos {lead}
Remember the file position in case the caller wants to
do something else with the file.

## _sanity_check#if:not line.startswith(b'StartFontMetrics') {lead}
AFM spec, Section 4: The StartFontMetrics keyword [followed by a
version number] must be the first line in the file, and the
EndFontMetrics keyword must be the last non-empty line in the
file. We just check the first line.

## _parse_header {doc}

    Reads the font metrics header (up to the char metrics) and returns
    a dictionary mapping *key* to *val*.  *val* will be converted to the
    appropriate python type as necessary; e.g.:

        * 'False'->False
        * '0'->0
        * '-168 -218 1000 898'-> [-168, -218, 1000, 898]

    Dictionary keys are

      StartFontMetrics, FontName, FullName, FamilyName, Weight,
      ItalicAngle, IsFixedPitch, FontBBox, UnderlinePosition,
      UnderlineThickness, Version, Notice, EncodingScheme, CapHeight,
      XHeight, Ascender, Descender, StartCharMetrics

    

## _parse_header#assign:header_converters/key:b'Notice' {lead}
Some AFM files have non-ASCII characters (which are not allowed by
the spec).  Given that there is actually no public API to even access
this field, just return it as straight bytes.

## _parse_header#assign:header_converters/key:b'CapHeight' {trail}
Is the second version a mistake, or

## _parse_header#assign:header_converters/key:b'Capheight' {trail}
do some AFM files contain 'Capheight'? -JKS

## _parse_char_metrics {doc}

    Parse the given filehandle for character metrics information and return
    the information as dicts.

    It is assumed that the file cursor is on the line behind
    'StartCharMetrics'.

    Returns
    -------
    ascii_d : dict
         A mapping "ASCII num of the character" to `.CharMetrics`.
    name_d : dict
         A mapping "character name" to `.CharMetrics`.

    Notes
    -----
    This function is incomplete per the standard, but thus far parses
    all the sample afm files tried.
    

## _parse_char_metrics#for:line in fh/assign:line {lead}
We are defensively letting values be utf8. The spec requires
ascii, but there are non-compliant fonts in circulation

## _parse_char_metrics#for:line in fh/assign:line/arg:line.rstrip() {trail}
Convert from byte-literal

## _parse_char_metrics#for:line in fh/assign:vals {lead}
Split the metric line into a dictionary, keyed by metric identifiers

## _parse_char_metrics#for:line in fh/if:not required_keys.issubset(vals) {lead}
There may be other metrics present, but only these are needed

## _parse_char_metrics#for:line in fh/if:name == 'Euro' {lead}
Workaround: If the character name is 'Euro', give it the
corresponding character code, according to WinAnsiEncoding (see PDF
Reference).

## _parse_kern_pairs {doc}

    Return a kern pairs dictionary; keys are (*char1*, *char2*) tuples and
    values are the kern pair value.  For example, a kern pairs line like
    ``KPX A y -50``

    will be represented as::

      d[ ('A', 'y') ] = -50

    

## _parse_kern_pairs#for:line in fh/if:line.startswith(b'EndKernPairs')/call:next/arg:fh {trail}
EndKernData

## _parse_composites {doc}

    Parse the given filehandle for composites information return them as a
    dict.

    It is assumed that the file cursor is on the line behind 'StartComposites'.

    Returns
    -------
    composites : dict
        A dict mapping composite character names to a parts list. The parts
        list is a list of `.CompositePart` entries describing the parts of
        the composite.

    Example
    -------
    A composite definition line::

      CC Aacute 2 ; PCC A 0 0 ; PCC acute 160 170 ;

    will be represented as::

      composites['Aacute'] = [CompositePart(name='A', dx=0, dy=0),
                              CompositePart(name='acute', dx=160, dy=170)]

    

## _parse_optional {doc}

    Parse the optional fields for kern pair data and composites.

    Returns
    -------
    kern_data : dict
        A dict containing kerning information. May be empty.
        See `._parse_kern_pairs`.
    composites : dict
        A dict containing composite information. May be empty.
        See `._parse_composites`.
    

## _parse_afm {doc}

    Parse the Adobe Font Metrics file in file handle *fh*.

    Returns
    -------
    header : dict
        A header dict. See :func:`_parse_header`.
    cmetrics_by_ascii : dict
        From :func:`_parse_char_metrics`.
    cmetrics_by_name : dict
        From :func:`_parse_char_metrics`.
    kernpairs : dict
        From :func:`_parse_kern_pairs`.
    composites : dict
        From :func:`_parse_composites`

    

## AFM.__init__ {doc}
Parse the AFM file in file object *fh*.

## AFM.string_width_height {doc}

        Return the string width (including kerning) and string height
        as a (*w*, *h*) tuple.
        

## AFM.get_str_bbox_and_descent {doc}
Return the string bounding box and the maximal descent.

## AFM.get_str_bbox {doc}
Return the string bounding box.

## AFM.get_name_char {doc}
Get the name of the character, i.e., ';' is 'semicolon'.

## AFM.get_width_char {doc}

        Get the width of the character from the character metric WX field.
        

## AFM.get_width_from_char_name {doc}
Get the width of the character from a type1 character name.

## AFM.get_height_char {doc}
Get the bounding box (ink) height of character *c* (space is 0).

## AFM.get_kern_dist {doc}

        Return the kerning pair distance (possibly 0) for chars *c1* and *c2*.
        

## AFM.get_kern_dist_from_name {doc}

        Return the kerning pair distance (possibly 0) for chars
        *name1* and *name2*.
        

## AFM.get_fontname {doc}
Return the font name, e.g., 'Times-Roman'.

## AFM.get_fullname {doc}
Return the font full name, e.g., 'Times-Roman'.

## AFM.get_fullname#if:name is None {trail}
use FontName as a substitute

## AFM.get_familyname {doc}
Return the font family name, e.g., 'Times'.

## AFM.get_familyname#assign:name~2 {lead}
FamilyName not specified so we'll make a guess

## AFM.family_name {doc}
The font family name, e.g., 'Times'.

## AFM.get_weight {doc}
Return the font weight, e.g., 'Bold' or 'Roman'.

## AFM.get_angle {doc}
Return the fontangle as float.

## AFM.get_capheight {doc}
Return the cap height as float.

## AFM.get_xheight {doc}
Return the xheight as float.

## AFM.get_underline_thickness {doc}
Return the underline thickness as float.

## AFM.get_horizontal_stem_width {doc}

        Return the standard horizontal stem width as float, or *None* if
        not specified in AFM file.
        

## AFM.get_vertical_stem_width {doc}

        Return the standard vertical stem width as float, or *None* if
        not specified in AFM file.
        
