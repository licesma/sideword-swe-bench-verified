---
style: numpy
---

## <module> {doc}

A module for reading dvi files output by TeX. Several limitations make
this not (currently) useful as a general-purpose dvi preprocessor, but
it is currently used by the pdf backend for processing usetex text.

Interface::

  with Dvi(filename, 72) as dvi:
      # iterate over pages:
      for page in dvi:
          w, h, d = page.width, page.height, page.descent
          for x, y, font, glyph, width in page.text:
              fontname = font.texname
              pointsize = font.size
              ...
          for x, y, height, width in page.boxes:
              ...


## _dvistate {lead~1}
Many dvi related files are looked for by external processes, require
additional parsing, and are used many times per rendering, which is why they
are cached using lru_cache().

## _dvistate {lead~2}
Dvi is a bytecode format documented in
http://mirrors.ctan.org/systems/knuth/dist/texware/dvitype.web
http://texdoc.net/texmf-dist/doc/generic/knuth/texware/dvitype.pdf

The file consists of a preamble, some number of pages, a postamble,
and a finale. Different opcodes are allowed in different contexts,
so the Dvi object has a parser state:

  pre:       expecting the preamble
  outer:     between pages (followed by a page or the postamble,
             also e.g. font definitions are allowed)
  page:      processing a page
  post_post: state after the postamble (our current implementation
             just stops reading)
  finale:    the finale (unimplemented in our current implementation)

## Page {lead}
The marks on a page consist of text and boxes. A page also has dimensions.

## _arg_raw {lead}
Opcode argument parsing

Each of the following functions takes a Dvi object and delta,
which is the difference between the opcode and the minimum opcode
with the same meaning. Dvi opcodes often encode the number of
argument bytes in this delta.

## _arg_raw {doc}
Return *delta* without reading anything more from the dvi file

## _arg {doc}
Read *bytes* bytes, returning the bytes interpreted as a
    signed integer if *signed* is true, unsigned otherwise.

## _arg_slen {doc}
Signed, length *delta*

    Read *delta* bytes, returning None if *delta* is zero, and
    the bytes interpreted as a signed integer otherwise.

## _arg_slen1 {doc}
Signed, length *delta*+1

    Read *delta*+1 bytes, returning the bytes interpreted as signed.

## _arg_ulen1 {doc}
Unsigned length *delta*+1

    Read *delta*+1 bytes, returning the bytes interpreted as unsigned.

## _arg_olen1 {doc}
Optionally signed, length *delta*+1

    Read *delta*+1 bytes, returning the bytes interpreted as
    unsigned integer for 0<=*delta*<3 and signed if *delta*==3.

## _dispatch {doc}
Decorator for dispatch by opcode. Sets the values in *table*
    from *min* to *max* to this method, adds a check that the Dvi state
    matches *state* if not None, reads arguments from the file according
    to *args*.

    *table*
        the dispatch table to be filled in

    *min*
        minimum opcode for calling this function

    *max*
        maximum opcode for calling this function, None if only *min* is allowed

    *state*
        state of the Dvi object in which these opcodes are allowed

    *args*
        sequence of argument specifications:

        ``'raw'``: opcode minus minimum
        ``'u1'``: read one unsigned byte
        ``'u4'``: read four bytes, treat as an unsigned number
        ``'s4'``: read four bytes, treat as a signed number
        ``'slen'``: read (opcode - minimum) bytes, treat as signed
        ``'slen1'``: read (opcode - minimum + 1) bytes, treat as signed
        ``'ulen1'``: read (opcode - minimum + 1) bytes, treat as unsigned
        ``'olen1'``: read (opcode - minimum + 1) bytes, treat as unsigned
                     if under four bytes, signed if four bytes
    

## Dvi._dtable {lead}
dispatch table

## Dvi.__init__ {doc}

        Read the data from the file named *filename* and convert
        TeX's internal units to units of *dpi* per inch.
        *dpi* only sets the units and does not limit the resolution.
        Use None to return TeX's internal units.
        

## Dvi.__enter__ {doc}

        Context manager enter method, does nothing.
        

## Dvi.__exit__ {doc}

        Context manager exit method, closes the underlying file if it is open.
        

## Dvi.__iter__ {doc}

        Iterate through the pages of the file.

        Yields
        ------
        Page
            Details of all the text and box objects on the page.
            The Page tuple contains lists of Text and Box tuples and
            the page dimensions, and the Text and Box tuples contain
            coordinates transformed into a standard Cartesian
            coordinate system at the dpi value given when initializing.
            The coordinates are floating point numbers, but otherwise
            precision is not lost and coordinate values are not clipped to
            integers.
        

## Dvi.close {doc}

        Close the underlying file if it is open.
        

## Dvi._output {doc}

        Output the text and boxes belonging to the most recent page.
        page = dvi._output()
        

## Dvi._output#for:elt in self.text + self.boxes/if:isinstance(elt, Box)/assign:e {trail}
zero depth

## Dvi._output#for:elt in self.text + self.boxes/if:isinstance(elt, Box)/else {trail}
glyph

## Dvi._output#if:self.dpi is None/return {lead}
special case for ease of debugging: output raw dvi coordinates

## Dvi._output#assign:d {lead}
convert from TeX's "scaled points" to dpi units

## Dvi._read {doc}

        Read one page from the file. Return True if successful,
        False if there were no more pages.
        

## Dvi._read#while:True/if:byte == 140 {trail}
end of page

## Dvi._read#while:True/if:self.state is _dvistate.post_post {trail}
end of file

## Dvi._arg {doc}

        Read and return an integer argument *nbytes* long.
        Signedness is determined by the *signed* keyword.
        

## Dvi.text {trail}
list of Text objects

## Dvi.boxes {trail}
list of Box objects

## Dvi._pre#if:num != 25400000 or den != 7227 * 2**16/raise:ValueError {post}
meaning: TeX always uses those exact values, so it
should be enough for us to support those
(There are 72.27 pt to an inch so 7227 pt =
7227 * 2**16 sp to 100 in. The numerator is multiplied
by 10^5 to get units of 10**-7 meters.)

## Dvi._pre#if:mag != 1000/raise:ValueError {post}
meaning: LaTeX seems to frown on setting \mag, so
I think we can assume this is constant

## Dvi._post#assign:self.state {post}
TODO: actually read the postamble and finale?
currently post_post just triggers closing the file

## DviFont {doc}

    Encapsulation of a font that a DVI file can refer to.

    This class holds a font's texname and size, supports comparison,
    and knows the widths of glyphs in the same units as the AFM file.
    There are also internal attributes (for use by dviread.py) that
    are *not* used for comparison.

    The size is in Adobe points (converted from TeX points).

    Parameters
    ----------

    scale : float
        Factor by which the font is scaled from its natural size.
    tfm : Tfm
        TeX font metrics for this font
    texname : bytes
       Name of the font as used internally by TeX and friends, as an
       ASCII bytestring. This is usually very different from any external
       font names, and :class:`dviread.PsfontsMap` can be used to find
       the external name of the font.
    vf : Vf
       A TeX "virtual font" file, or None if this font is not virtual.

    Attributes
    ----------

    texname : bytes
    size : float
       Size of the font in Adobe points, converted from the slightly
       smaller TeX points.
    widths : list
       Widths of glyphs in glyph-space units, typically 1/1000ths of
       the point size.

    

## DviFont._width_of {doc}
Width of char in dvi units.

## DviFont._height_depth_of {doc}
Height and depth of char in dvi units.

## Vf {doc}

    A virtual font (\*.vf file) containing subroutines for dvi files.

    Usage::

      vf = Vf(filename)
      glyph = vf[code]
      glyph.text, glyph.boxes, glyph.width

    Parameters
    ----------
    filename : string or bytestring

    Notes
    -----
    The virtual font format is a derivative of dvi:
    http://mirrors.ctan.org/info/knuth/virtual-fonts
    This class reuses some of the machinery of `Dvi`
    but replaces the `_read` loop and dispatch mechanism.
    

## Vf._read {doc}

        Read one page from the file. Return True if successful,
        False if there were no more pages.
        

## Vf._read#while:True/if:self.state is _dvistate.inpage {lead}
If we are in a packet, execute the dvi instructions

## Vf._read#while:True/if:self.state is _dvistate.inpage/if:byte_at == packet_ends/assign:packet_len, packet_char, packet_width/item:None~1 {post}
fall through to out-of-packet code

## Vf._read#while:True/if:byte < 242 {lead}
We are outside a packet

## Vf._read#while:True/if:byte < 242 {trail}
a short packet (length given by byte)

## Vf._read#while:True/if:byte < 242/elif:byte == 242 {trail}
a long packet

## Vf._read#while:True/if:byte < 242/elif:byte == 247 {trail}
preamble

## Vf._read#while:True/if:byte < 242/elif:byte == 248 {trail}
postamble (just some number of 248s)

## Vf._pre#assign:self.state {post}
cs = checksum, ds = design size

## _fix2comp {doc}
Convert from two's complement to negative.

## _mul2012 {doc}
Multiply two numbers in 20.12 fixed point format.

## _mul2012#return {lead}
Separated into a function because >> has surprising precedence

## Tfm {doc}

    A TeX Font Metric file.

    This implementation covers only the bare minimum needed by the Dvi class.

    Parameters
    ----------
    filename : string or bytestring

    Attributes
    ----------
    checksum : int
       Used for verifying against the dvi file.
    design_size : int
       Design size of the font (unknown units)
    width, height, depth : dict
       Dimensions of each character, need to be scaled by the factor
       specified in the dvi file. These are dicts because indexing may
       not start from 0.
    

## Tfm.__init__#with:open(filename, 'rb')/assign:char_info {lead}
there is also encoding information etc.

## PsfontsMap.__new__#decorator:lru_cache {lead}
Create a filename -> PsfontsMap cache, so that calling
`PsfontsMap(filename)` with the same filename a second time immediately
returns the same object.

## PsfontsMap._parse {doc}

        Parse the font mapping file.

        The format is, AFAIK: texname fontname [effects and filenames]
        Effects are PostScript snippets like ".177 SlantFont",
        filenames begin with one or two less-than signs. A filename
        ending in enc is an encoding file, other filenames are font
        files. This can be overridden with a left bracket: <[foobar
        indicates an encoding file named foobar.

        There is some difference between <foo.pfb and <<bar.pfb in
        subsetting, but I have no example of << in my TeX installation.
        

## PsfontsMap._parse#param:self {post}
If the map file specifies multiple encodings for a font, we
follow pdfTeX in choosing the last one specified. Such
entries are probably mistakes but they have occurred.
http://tex.stackexchange.com/questions/10826/
http://article.gmane.org/gmane.comp.tex.pdftex/4914

## PsfontsMap._parse#for:line in lines/assign:w~1 {lead}
The named groups are mutually exclusive and are
referenced below at an estimated order of probability of
occurrence based on looking at my copy of pdftex.map.
The font names are probably unquoted:

## PsfontsMap._parse#for:line in lines/for:w in words/assign:eff {lead}
Any effects are almost always quoted:

## PsfontsMap._parse#for:line in lines/for:w in words/assign:enc {lead}
Encoding files usually have the .enc suffix
and almost never need quoting:

## PsfontsMap._parse#for:line in lines/for:w in words/assign:filename {lead}
File names are probably unquoted:

## Encoding {doc}

    Parses a \*.enc file referenced from a psfonts.map style file.
    The format this class understands is a very limited subset of
    PostScript.

    Usage (subject to change)::

      for name in Encoding(filename):
          whatever(name)

    Parameters
    ----------
    filename : string or bytestring

    Attributes
    ----------
    encoding : list
        List of character names
    

## _parse_enc {lead}
Note: this function should ultimately replace the Encoding class, which
appears to be mostly broken: because it uses b''.join(), there is no
whitespace left between glyph names (only slashes) so the final re.findall
returns a single string with all glyph names.  However this does not appear
to bother backend_pdf, so that needs to be investigated more.  (The fixed
version below is necessary for textpath/backend_svg, though.)

## _parse_enc {doc}

    Parses a \*.enc file referenced from a psfonts.map style file.
    The format this class understands is a very limited subset of PostScript.

    Parameters
    ----------
    path : os.PathLike

    Returns
    -------
    encoding : list
        The nth entry of the list is the PostScript glyph name of the nth
        glyph.
    

## find_tex_file {doc}

    Find a file in the texmf tree.

    Calls :program:`kpsewhich` which is an interface to the kpathsea
    library [1]_. Most existing TeX distributions on Unix-like systems use
    kpathsea. It is also available as part of MikTeX, a popular
    distribution on Windows.

    *If the file is not found, an empty string is returned*.

    Parameters
    ----------
    filename : string or bytestring
    format : string or bytestring
        Used as the value of the `--format` option to :program:`kpsewhich`.
        Could be e.g. 'tfm' or 'vf' to limit the search to that type of files.

    References
    ----------

    .. [1] `Kpathsea documentation <http://www.tug.org/kpathsea/>`_
        The library that :program:`kpsewhich` is part of.
    

## find_tex_file#if:isinstance(filename, bytes) {lead}
we expect these to always be ascii encoded, but use utf-8
out of caution

## find_tex_file#if:os.name == 'nt'~1/assign:kwargs {lead}
On Windows only, kpathsea can use utf-8 for cmd args and output.
The `command_line_encoding` environment variable is set to force it
to always use utf-8 encoding. See mpl issue #11848 for more info.
