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
https://ctan.org/pkg/dvitype
https://texdoc.org/serve/dvitype.pdf/0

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

## Text {lead}
Also a namedtuple, for backcompat.

## Text {doc}

    A glyph in the dvi file.

    The *x* and *y* attributes directly position the glyph.  The *font*,
    *glyph*, and *width* attributes are kept public for back-compatibility,
    but users wanting to draw the glyph themselves are encouraged to instead
    load the font specified by `font_path` at `font_size`, warp it with the
    effects specified by `font_effects`, and load the glyph specified by
    `glyph_name_or_index`.
    

## Text.font_path {doc}
The `~pathlib.Path` to the font for this glyph.

## Text.font_size {doc}
The font size.

## Text.font_effects {doc}

        The "font effects" dict for this glyph.

        This dict contains the values for this glyph of SlantFont and
        ExtendFont (if any), read off :file:`pdftex.map`.
        

## Text.glyph_name_or_index {doc}

        Either the glyph name or the native charmap glyph index.

        If :file:`pdftex.map` specifies an encoding for this glyph's font, that
        is a mapping of glyph indices to Adobe glyph names; use it to convert
        dvi indices to glyph names.  Callers can then convert glyph names to
        glyph indices (with FT_Get_Name_Index/get_name_index), and load the
        glyph using FT_Load_Glyph/load_glyph.

        If :file:`pdftex.map` specifies no encoding, the indices directly map
        to the font's "native" charmap; glyphs should directly load using
        FT_Load_Char/load_char after selecting the native charmap.
        

## _arg_raw {lead}
Opcode argument parsing

Each of the following functions takes a Dvi object and delta,
which is the difference between the opcode and the minimum opcode
with the same meaning. Dvi opcodes often encode the number of
argument bytes in this delta.

## _arg_raw {doc}
Return *delta* without reading anything more from the dvi file.

## _arg {doc}

    Read *nbytes* bytes, returning the bytes interpreted as a signed integer
    if *signed* is true, unsigned otherwise.
    

## _arg_slen {doc}

    Read *delta* bytes, returning None if *delta* is zero, and the bytes
    interpreted as a signed integer otherwise.
    

## _arg_slen1 {doc}

    Read *delta*+1 bytes, returning the bytes interpreted as signed.
    

## _arg_ulen1 {doc}

    Read *delta*+1 bytes, returning the bytes interpreted as unsigned.
    

## _arg_olen1 {doc}

    Read *delta*+1 bytes, returning the bytes interpreted as
    unsigned integer for 0<=*delta*<3 and signed if *delta*==3.
    

## _dispatch {doc}

    Decorator for dispatch by opcode. Sets the values in *table*
    from *min* to *max* to this method, adds a check that the Dvi state
    matches *state* if not None, reads arguments from the file according
    to *args*.

    Parameters
    ----------
    table : dict[int, callable]
        The dispatch table to be filled in.

    min, max : int
        Range of opcodes that calls the registered function; *max* defaults to
        *min*.

    state : _dvistate, optional
        State of the Dvi object in which these opcodes are allowed.

    args : list[str], default: ['raw']
        Sequence of argument specifications:

        - 'raw': opcode minus minimum
        - 'u1': read one unsigned byte
        - 'u4': read four bytes, treat as an unsigned number
        - 's4': read four bytes, treat as a signed number
        - 'slen': read (opcode - minimum) bytes, treat as signed
        - 'slen1': read (opcode - minimum + 1) bytes, treat as signed
        - 'ulen1': read (opcode - minimum + 1) bytes, treat as unsigned
        - 'olen1': read (opcode - minimum + 1) bytes, treat as unsigned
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

## Dvi._output#if:self._baseline_v is not None/assign:maxy_pure {trail}
This should normally be the case.

## Dvi._output#if:not self.text and not self.boxes {trail}
Avoid infs/nans from inf+/-inf.

## Dvi._output#if:self.dpi is None/return {lead}
special case for ease of debugging: output raw dvi coordinates

## Dvi._output#assign:d {lead}
convert from TeX's "scaled points" to dpi units

## Dvi._read {doc}

        Read one page from the file. Return True if successful,
        False if there were no more pages.
        

## Dvi._read#assign:down_stack {lead}
Pages appear to start with the sequence
  bop (begin of page)
  xxx comment
  <push, ..., pop>  # if using chemformula
  down
  push
    down
    <push, push, xxx, right, xxx, pop, pop>  # if using xcolor
    down
    push
      down (possibly multiple)
      push  <=  here, v is the baseline position.
        etc.
(dviasm is useful to explore this structure.)
Thus, we use the vertical position at the first time the stack depth
reaches 3, while at least three "downs" have been executed (excluding
those popped out (corresponding to the chemformula preamble)), as the
baseline (the "down" count is necessary to handle xcolor).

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

## Dvi._pre#call:self.file.read/arg:k {trail}
comment in the dvi file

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
       Name of the font as used internally by TeX and friends, as an ASCII
       bytestring.  This is usually very different from any external font
       names; `PsfontsMap` can be used to find the external name of the font.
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

## DviFont._height_depth_of#if:re.match(br'^cmsy\d+$', self.texname) and char == 0 {lead}
cmsyXX (symbols font) glyph 0 ("minus") has a nonzero descent
so that TeX aligns equations properly
(https://tex.stackexchange.com/q/526103/)
but we actually care about the rasterization depth to align
the dvipng-generated images.

## Vf {doc}

    A virtual font (\*.vf file) containing subroutines for dvi files.

    Parameters
    ----------
    filename : str or path-like

    Notes
    -----
    The virtual font format is a derivative of dvi:
    http://mirrors.ctan.org/info/knuth/virtual-fonts
    This class reuses some of the machinery of `Dvi`
    but replaces the `_read` loop and dispatch mechanism.

    Examples
    --------
    ::

        vf = Vf(filename)
        glyph = vf[code]
        glyph.text, glyph.boxes, glyph.width
    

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

## _mul2012 {doc}
Multiply two numbers in 20.12 fixed point format.

## _mul2012#return {lead}
Separated into a function because >> has surprising precedence

## Tfm {doc}

    A TeX Font Metric file.

    This implementation covers only the bare minimum needed by the Dvi class.

    Parameters
    ----------
    filename : str or path-like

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

## PsfontsMap.__new__#with:open(filename, 'rb') {lead}
Some TeX distributions have enormous pdftex.map files which would
take hundreds of milliseconds to parse, but it is easy enough to just
store the unparsed lines (keyed by the first word, which is the
texname) and parse them on-demand.

## PsfontsMap._parse_and_cache_line {doc}

        Parse a line in the font mapping file.

        The format is (partially) documented at
        http://mirrors.ctan.org/systems/doc/pdftex/manual/pdftex-a.pdf
        https://tug.org/texinfohtml/dvips.html#psfonts_002emap
        Each line can have the following fields:

        - tfmname (first, only required field),
        - psname (defaults to tfmname, must come immediately after tfmname if
          present),
        - fontflags (integer, must come immediately after psname if present,
          ignored by us),
        - special (SlantFont and ExtendFont, only field that is double-quoted),
        - fontfile, encodingfile (optional, prefixed by <, <<, or <[; << always
          precedes a font, <[ always precedes an encoding, < can precede either
          but then an encoding file must have extension .enc; < and << also
          request different font subsetting behaviors but we ignore that; < can
          be separated from the filename by whitespace).

        special, fontfile, and encodingfile can appear in any order.
        

## PsfontsMap._parse_and_cache_line#param:self {post}
If the map file specifies multiple encodings for a font, we
follow pdfTeX in choosing the last one specified. Such
entries are probably mistakes but they have occurred.
https://tex.stackexchange.com/q/10826/

## PsfontsMap._parse_and_cache_line#for:match in matches/if:unquoted/if:unquoted.startswith(b"<<") {trail}
font

## PsfontsMap._parse_and_cache_line#for:match in matches/if:unquoted/if:unquoted.startswith(b"<<")/elif:unquoted.startswith(b"<[") {trail}
encoding

## PsfontsMap._parse_and_cache_line#for:match in matches/if:unquoted/if:unquoted.startswith(b"<<")/elif:unquoted.startswith(b"<") {trail}
font or encoding

## PsfontsMap._parse_and_cache_line#for:match in matches/if:unquoted/if:unquoted.startswith(b"<<")/elif:unquoted.startswith(b"<")/assign:word {lead~1}
<foo => foo

## PsfontsMap._parse_and_cache_line#for:match in matches/if:unquoted/if:unquoted.startswith(b"<<")/elif:unquoted.startswith(b"<")/assign:word {lead~2}
< by itself => read the next word

## PsfontsMap._parse_and_cache_line#if:fontfile is not None~1 {lead}
Verify some properties of the line that would cause it to be ignored
otherwise.

## _parse_enc {doc}

    Parse a \*.enc file referenced from a psfonts.map style file.

    The format supported by this function is a tiny subset of PostScript.

    Parameters
    ----------
    path : `os.PathLike`

    Returns
    -------
    list
        The nth entry of the list is the PostScript glyph name of the nth
        glyph.
    

## _LuatexKpsewhich.__new__#decorator:lru_cache {trail}
A singleton.

## _LuatexKpsewhich.search#if:self._proc.poll() is not None {trail}
Dead, restart it.

## _find_tex_file {doc}

    Find a file in the texmf tree using kpathsea_.

    The kpathsea library, provided by most existing TeX distributions, both
    on Unix-like systems and on Windows (MikTeX), is invoked via a long-lived
    luatex process if luatex is installed, or via kpsewhich otherwise.

    .. _kpathsea: https://www.tug.org/kpathsea/

    Parameters
    ----------
    filename : str or path-like

    Raises
    ------
    FileNotFoundError
        If the file is not found.
    

## _find_tex_file#if:isinstance(filename, bytes) {lead}
we expect these to always be ascii encoded, but use utf-8
out of caution

## _find_tex_file#try/except:FileNotFoundError/assign:lk {trail}
Fallback to directly calling kpsewhich, as below.

## _find_tex_file#if:lk/else/if:os.name == 'nt'/assign:kwargs {lead}
On Windows only, kpathsea can use utf-8 for cmd args and output.
The `command_line_encoding` environment variable is set to force
it to always use utf-8 encoding.  See Matplotlib issue #11848.

## _find_tex_file#if:lk/else/if:os.name == 'nt'/else {trail}
On POSIX, run through the equivalent of os.fsdecode().

## find_tex_file {lead}
After the deprecation period elapses, delete this shim and rename
_find_tex_file to find_tex_file everywhere.
