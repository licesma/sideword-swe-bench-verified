---
style: numpy
---

## <module> {doc}

:mod:`~matplotlib.mathtext` is a module for parsing a subset of the
TeX math syntax and drawing them to a matplotlib backend.

For a tutorial of its usage see :doc:`/tutorials/text/mathtext`.  This
document is primarily concerned with implementation details.

The module uses pyparsing_ to parse the TeX expression.

.. _pyparsing: http://pyparsing.wikispaces.com/

The Bakoma distribution of the TeX Computer Modern fonts, and STIX
fonts are supported.  There is experimental support for using
arbitrary fonts, but results may vary without proper tweaking and
metrics for those fonts.


## get_unicode_index {lead}
\#############################################################################
FONTS

## get_unicode_index {doc}

    Return the integer index (from the Unicode table) of *symbol*.

    Parameters
    ----------
    symbol : str
        A single unicode character, a TeX command (e.g. r'\pi') or a Type1
        symbol name (e.g. 'phi').
    math : bool, default is True
        If False, always treat as a single unicode character.
    

## get_unicode_index#if:not math {lead}
for a non-math symbol, simply return its unicode index

## get_unicode_index#if:symbol == '-' {lead}
From UTF #25: U+2212 minus sign is the preferred
representation of the unary and binary minus sign rather than
the ASCII-derived U+002D hyphen-minus, because minus sign is
unambiguous and because it is rendered with a more desirable
length, usually longer than a hyphen.

## get_unicode_index#try~1 {trail}
This will succeed if symbol is a single unicode char

## get_unicode_index#try~2 {trail}
Is symbol a TeX symbol (i.e. \alpha)

## MathtextBackend {doc}

    The base class for the mathtext backend-specific code.  The
    purpose of :class:`MathtextBackend` subclasses is to interface
    between mathtext and a specific matplotlib graphics backend.

    Subclasses need to override the following:

      - :meth:`render_glyph`
      - :meth:`render_rect_filled`
      - :meth:`get_results`

    And optionally, if you need to use a FreeType hinting style:

      - :meth:`get_hinting_type`
    

## MathtextBackend.set_canvas_size {doc}
Dimension the drawing canvas

## MathtextBackend.render_glyph {doc}

        Draw a glyph described by *info* to the reference point (*ox*,
        *oy*).
        

## MathtextBackend.render_rect_filled {doc}

        Draw a filled black rectangle from (*x1*, *y1*) to (*x2*, *y2*).
        

## MathtextBackend.get_results {doc}

        Return a backend-specific tuple to return to the backend after
        all processing is done.
        

## MathtextBackend.get_hinting_type {doc}

        Get the FreeType hinting type to use with this particular
        backend.
        

## MathtextBackendAgg {doc}

    Render glyphs and rectangles to an FTImage buffer, which is later
    transferred to the Agg image by the Agg backend.
    

## MathtextBackendPs {doc}

    Store information to write a mathtext rendering to the PostScript backend.
    

## MathtextBackendPdf {doc}
Store information to write a mathtext rendering to the PDF backend.

## MathtextBackendSvg {doc}

    Store information to write a mathtext rendering to the SVG
    backend.
    

## MathtextBackendPath {doc}

    Store information to write a mathtext rendering to the text path
    machinery.
    

## MathtextBackendCairo {doc}

    Store information to write a mathtext rendering to the Cairo
    backend.
    

## Fonts {doc}

    An abstract base class for a system of fonts to use for mathtext.

    The class must be able to take symbol keys and font file names and
    return the character metrics.  It also delegates to a backend class
    to do the actual drawing.
    

## Fonts.__init__ {doc}

        *default_font_prop*: A
        :class:`~matplotlib.font_manager.FontProperties` object to use
        for the default non-math font, or the base font for Unicode
        (generic) font rendering.

        *mathtext_backend*: A subclass of :class:`MathTextBackend`
        used to delegate the actual rendering.
        

## Fonts.destroy {doc}

        Fix any cyclical references before the object is about
        to be destroyed.
        

## Fonts.get_kern {doc}

        Get the kerning distance for font between *sym1* and *sym2*.

        *fontX*: one of the TeX font names::

          tt, it, rm, cal, sf, bf or default/regular (non-math)

        *fontclassX*: TODO

        *symX*: a symbol in raw TeX form. e.g., '1', 'x' or '\\sigma'

        *fontsizeX*: the fontsize in points

        *dpi*: the current dots-per-inch
        

## Fonts.get_metrics {doc}

        *font*: one of the TeX font names::

          tt, it, rm, cal, sf, bf or default/regular (non-math)

        *font_class*: TODO

        *sym*:  a symbol in raw TeX form. e.g., '1', 'x' or '\\sigma'

        *fontsize*: font size in points

        *dpi*: current dots-per-inch

        *math*: whether sym is a math character

        Returns an object with the following attributes:

          - *advance*: The advance distance (in points) of the glyph.

          - *height*: The height of the glyph in points.

          - *width*: The width of the glyph in points.

          - *xmin*, *xmax*, *ymin*, *ymax* - the ink rectangle of the glyph

          - *iceberg* - the distance from the baseline to the top of
            the glyph.  This corresponds to TeX's definition of
            "height".
        

## Fonts.set_canvas_size {doc}

        Set the size of the buffer used to render the math expression.
        Only really necessary for the bitmap backends.
        

## Fonts.render_glyph {doc}

        Draw a glyph at

          - *ox*, *oy*: position

          - *facename*: One of the TeX face names

          - *font_class*:

          - *sym*: TeX symbol name or single character

          - *fontsize*: fontsize in points

          - *dpi*: The dpi to draw at.
        

## Fonts.render_rect_filled {doc}

        Draw a filled rectangle from (*x1*, *y1*) to (*x2*, *y2*).
        

## Fonts.get_xheight {doc}

        Get the xheight for the given *font* and *fontsize*.
        

## Fonts.get_underline_thickness {doc}

        Get the line thickness that matches the given font.  Used as a
        base unit for drawing lines such as in a fraction or radical.
        

## Fonts.get_used_characters {doc}

        Get the set of characters that were used in the math
        expression.  Used by backends that need to subset fonts so
        they know which glyphs to include.
        

## Fonts.get_results {doc}

        Get the data needed by the backend to render the math
        expression.  The return value is backend-specific.
        

## Fonts.get_sized_alternatives_for_symbol {doc}

        Override if your font provides multiple sizes of the same
        symbol.  Should return a list of symbols matching *sym* in
        various sizes.  The expression renderer will select the most
        appropriate size for a given situation from this list.
        

## TruetypeFonts {doc}

    A generic base class for all font setups that use Truetype fonts
    (through FT2Font).
    

## TruetypeFonts._get_info#assign:metrics/arg:iceberg {lead}
iceberg is the equivalent of TeX's "height"

## TruetypeFonts.get_xheight#if:pclt is None/assign:metrics {lead}
Some fonts don't store the xHeight, so we do a poor man's xHeight

## TruetypeFonts.get_underline_thickness#return {lead}
This function used to grab underline thickness from the font
metrics, but that information is just too un-reliable, so it
is now hardcoded.

## BakomaFonts {doc}

    Use the Bakoma TrueType fonts for rendering.

    Symbols are strewn about a number of font files, each of which has
    its own proprietary 8-bit encoding.
    

## BakomaFonts._size_alternatives {lead}
The Bakoma fonts contain many pre-sized alternatives for the
delimiters.  The AutoSizedChar class will use these alternatives
and select the best (closest sized) glyph.

## BakomaFonts._size_alternatives#key:[ {lead}
The fourth size of '[' is mysteriously missing from the BaKoMa
font, so I've omitted it for both '[' and ']'

## UnicodeFonts {doc}

    An abstract base class for handling Unicode fonts.

    While some reasonably complete Unicode fonts (such as DejaVu) may
    work in some situations, the only Unicode font I'm aware of with a
    complete set of math symbols is STIX.

    This class will "fallback" on the Bakoma fonts when a required
    symbol can not be found in the font.
    

## UnicodeFonts.__init__#if:rcParams['mathtext.fallback_to_cm'] {lead}
This must come first so the backend's owner is set correctly

## UnicodeFonts._get_glyph#if:found_symbol {lead}
Only characters in the "Letter" class should be italicized in 'it'
mode.  Greek capital letters should be Roman.

## UnicodeFonts._get_glyph#if:not found_symbol~2/if:self.cm_fallback/else/assign:uniindex {trail}
currency char, for lack of anything better

## DejaVuFonts.__init__#if:isinstance(self, DejaVuSerifFonts) {lead}
This must come first so the backend's owner is set correctly

## DejaVuFonts.__init__#call:self._fontmap.update {lead}
Include Stix sized alternatives for glyphs

## DejaVuFonts._get_glyph#if:sym == r'\prime' {lead}
Override prime symbol to use Bakoma.

## DejaVuFonts._get_glyph#if:sym == r'\prime'/else/assign:uniindex {lead}
check whether the glyph is available in the display font

## DejaVuFonts._get_glyph#if:sym == r'\prime'/else/return {lead}
otherwise return regular glyph

## DejaVuSerifFonts {doc}

    A font handling class for the DejaVu Serif fonts

    If a glyph is not found it will fallback to Stix Serif
    

## DejaVuSansFonts {doc}

    A font handling class for the DejaVu Sans fonts

    If a glyph is not found it will fallback to Stix Sans
    

## StixFonts {doc}

    A font handling class for the STIX fonts.

    In addition to what UnicodeFonts provides, this class:

    - supports "virtual fonts" which are complete alpha numeric
      character sets with different font styles at special Unicode
      code points, such as "Blackboard".

    - handles sized alternative characters for the STIXSizeX fonts.
    

## StixFonts._map_virtual_font#assign:mapping {lead}
Handle these "fonts" that are actually embedded in
other fonts.

## StixFonts._map_virtual_font#if:mapping is not None/assign:lo {lead}
Binary search for the source glyph

## StixFonts._map_virtual_font#if:mapping is not None/if:range[0] <= uniindex <= range[1]/elif:not doing_sans_conversion/assign:uniindex {lead}
This will generate a dummy character

## StixFonts._map_virtual_font#if:fontname in ('it', 'rm', 'bf') and 0xe000 <= uniindex <= 0xf8ff {lead}
Handle private use area glyphs

## StixFonts.get_sized_alternatives_for_symbol#if:sym == r'\__sqrt__' {lead}
The largest size of the radical symbol in STIX has incorrect
metrics that cause it to be disconnected from the stem.

## StixSansFonts {doc}

    A font handling class for the STIX fonts (that uses sans-serif
    characters by default).
    

## StandardPsFonts {doc}

    Use the standard postscript fonts for rendering to backend_ps

    Unlike the other font classes, BakomaFont and UnicodeFont, this
    one requires the Ps backend.
    

## StandardPsFonts.fontmap#key:cal {trail}
Zapf Chancery

## StandardPsFonts.fontmap#key:rm {trail}
New Century Schoolbook

## StandardPsFonts.fontmap#key:tt {trail}
Courier

## StandardPsFonts.fontmap#key:it {trail}
New Century Schoolbook Italic

## StandardPsFonts.fontmap#key:sf {trail}
Helvetica

## StandardPsFonts.fontmap#key:bf {trail}
New Century Schoolbook Bold

## StandardPsFonts.fontmap#key:None {trail}
Symbol

## StandardPsFonts._get_info {doc}
load the cmfont, metrics and glyph with caching

## StandardPsFonts._get_info#if:fontname == 'it' and (len(sym) > 1 or not unicodedata.category(sym).startswith("L")) {lead}
Only characters in the "Letter" class should really be italicized.
This class includes greek letters, so we're ok

## StandardPsFonts._get_info#assign:metrics/arg:iceberg {lead}
iceberg is the equivalent of TeX's "height"

## SHRINK_FACTOR {lead~1}
\#############################################################################
TeX-LIKE BOX MODEL

## SHRINK_FACTOR {lead~2}
The following is based directly on the document 'woven' from the
TeX82 source code.  This information is also available in printed
form:

   Knuth, Donald E.. 1986.  Computers and Typesetting, Volume B:
   TeX: The Program.  Addison-Wesley Professional.

The most relevant "chapters" are:
   Data structures for boxes and their friends
   Shipping pages out (Ship class)
   Packaging (hpack and vpack)
   Data structures for math mode
   Subroutines for math mode
   Typesetting math formulas

Many of the docstrings below refer to a numbered "node" in that
book, e.g., node123

Note that (as TeX) y increases downward, unlike many other parts of
matplotlib.

## SHRINK_FACTOR {lead~3}
How much text shrinks when going to the next-smallest level.  GROW_FACTOR
must be the inverse of SHRINK_FACTOR.

## NUM_SIZE_LEVELS {lead}
The number of different sizes of chars to use, beyond which they will not
get any smaller

## FontConstantsBase {doc}

    A set of constants that controls how certain things, such as sub-
    and superscripts are laid out.  These are all metrics that can't
    be reliably retrieved from the font metrics in the font itself.
    

## FontConstantsBase.script_space {lead}
Percentage of x-height of additional horiz. space after sub/superscripts

## FontConstantsBase.subdrop {lead}
Percentage of x-height that sub/superscripts drop below the baseline

## FontConstantsBase.sup1 {lead}
Percentage of x-height that superscripts are raised from the baseline

## FontConstantsBase.sub1 {lead}
Percentage of x-height that subscripts drop below the baseline

## FontConstantsBase.sub2 {lead}
Percentage of x-height that subscripts drop below the baseline when a
superscript is present

## FontConstantsBase.delta {lead}
Percentage of x-height that sub/supercripts are offset relative to the
nucleus edge for non-slanted nuclei

## FontConstantsBase.delta_slanted {lead}
Additional percentage of last character height above 2/3 of the
x-height that supercripts are offset relative to the subscript
for slanted nuclei

## FontConstantsBase.delta_integral {lead}
Percentage of x-height that supercripts and subscripts are offset for
integrals

## _font_constant_mapping {lead}
Maps font family names to the FontConstantBase subclass to use

## _font_constant_mapping#key:Bitstream Vera Sans {lead}
Map the fonts we used to ship, just for good measure

## _get_font_constant_set#if:constants is STIXFontConstants and isinstance(state.font_output, StixSansFonts) {lead}
STIX sans isn't really its own fonts, just different code points
in the STIX fonts, so we have to detect this one separately.

## Node {doc}

    A node in the TeX box model
    

## Node.shrink {doc}

        Shrinks one level smaller.  There are only three levels of
        sizes, after which things will no longer get smaller.
        

## Node.grow {doc}

        Grows one level larger.  There is no limit to how big
        something can get.
        

## Box {doc}

    Represents any node with a physical location.
    

## Vbox {doc}

    A box with only height (zero width).
    

## Hbox {doc}

    A box with only width (zero height and depth).
    

## Char {doc}

    Represents a single character.  Unlike TeX, the font information
    and metrics are stored with each :class:`Char` to make it easier
    to lookup the font metrics when needed.  Note that TeX boxes have
    a width, height, and depth, unlike Type1 and Truetype which use a
    full bounding box and an advance in the x-direction.  The metrics
    must be converted to the TeX way, and the advance (if different
    from width) must be converted into a :class:`Kern` node when the
    :class:`Char` is added to its parent :class:`Hlist`.
    

## Char.__init__#call:self._update_metrics {lead}
The real width, height and depth will be set during the
pack phase, after we know the real fontsize

## Char.get_kerning {doc}

        Return the amount of kerning between this and the given
        character.  Called when characters are strung together into
        :class:`Hlist` to create :class:`Kern` nodes.
        

## Char.render {doc}

        Render the character to the canvas
        

## Accent {doc}

    The font metrics need to be dealt with differently for accents,
    since they are already offset correctly from the baseline in
    TrueType fonts.
    

## Accent.render {doc}

        Render the character to the canvas.
        

## List {doc}

    A list of nodes (either horizontal or vertical).
    

## List.shift_amount {trail}
An arbitrary offset

## List.children {trail}
The child nodes of this list

## List.glue_set {lead}
The following parameters are set in the vpack and hpack functions

## List.glue_set {trail}
The glue setting of this list

## List.glue_sign {trail}
0: normal, -1: shrinking, 1: stretching

## List.glue_order {trail}
The order of infinity (0 - 3) for the glue

## List._determine_order {doc}

        Determine the highest order of glue used by the members of this list.

        Helper function used by vpack and hpack.
        

## Hlist {doc}

    A horizontal list of boxes.
    

## Hlist.kern {doc}

        Insert :class:`Kern` nodes between :class:`Char` nodes to set
        kerning.  The :class:`Char` nodes themselves determine the
        amount of kerning they need (in :meth:`~Char.get_kerning`),
        and this function just creates the linked list in the correct
        way.
        

## Hlist.hpack {lead~1}
This is a failed experiment to fake cross-font kerning.

## Hlist.hpack {lead~2}
    def get_kerning(self, next):
        if len(self.children) >= 2 and isinstance(self.children[-2], Char):
            if isinstance(next, Char):
                print "CASE A"
                return self.children[-2].get_kerning(next)
            elif (isinstance(next, Hlist) and len(next.children)
                  and isinstance(next.children[0], Char)):
                print "CASE B"
                result = self.children[-2].get_kerning(next.children[0])
                print result
                return result
        return 0.0

## Hlist.hpack {doc}

        The main duty of :meth:`hpack` is to compute the dimensions of
        the resulting boxes, and to adjust the glue if one of those
        dimensions is pre-specified.  The computed sizes normally
        enclose all of the material inside the new box; but some items
        may stick out if negative glue is used, if the box is
        overfull, or if a ``\\vbox`` includes other boxes that have
        been shifted left.

          - *w*: specifies a width

          - *m*: is either 'exactly' or 'additional'.

        Thus, ``hpack(w, 'exactly')`` produces a box whose width is
        exactly *w*, while ``hpack(w, 'additional')`` yields a box
        whose width is the natural width plus *w*.  The default values
        produce a box with the natural width.
        

## Hlist.hpack#assign:h {lead}
I don't know why these get reset in TeX.  Shift_amount is pretty
much useless if we do.
self.shift_amount = 0.

## Vlist {doc}

    A vertical list of boxes.
    

## Vlist.vpack {doc}

        The main duty of :meth:`vpack` is to compute the dimensions of
        the resulting boxes, and to adjust the glue if one of those
        dimensions is pre-specified.

          - *h*: specifies a height
          - *m*: is either 'exactly' or 'additional'.
          - *l*: a maximum height

        Thus, ``vpack(h, 'exactly')`` produces a box whose height is
        exactly *h*, while ``vpack(h, 'additional')`` yields a box
        whose height is the natural height plus *h*.  The default
        values produce a box with the natural width.
        

## Vlist.vpack#assign:w {lead}
I don't know why these get reset in TeX.  Shift_amount is pretty
much useless if we do.
self.shift_amount = 0.

## Rule {doc}

    A :class:`Rule` node stands for a solid black rectangle; it has
    *width*, *depth*, and *height* fields just as in an
    :class:`Hlist`. However, if any of these dimensions is inf, the
    actual value will be determined by running the rule up to the
    boundary of the innermost enclosing box. This is called a "running
    dimension." The width is never running in an :class:`Hlist`; the
    height and depth are never running in a :class:`Vlist`.
    

## Hrule {doc}

    Convenience class to create a horizontal rule.
    

## Vrule {doc}

    Convenience class to create a vertical rule.
    

## Glue {doc}

    Most of the information in this object is stored in the underlying
    :class:`GlueSpec` class, which is shared between multiple glue objects.
    (This is a memory optimization which probably doesn't matter anymore, but
    it's easier to stick to what TeX does.)
    

## GlueSpec {doc}

    See :class:`Glue`.
    

## Fil {lead}
Some convenient ways to get common kinds of glue

## HCentered {doc}

    A convenience class to create an :class:`Hlist` whose contents are
    centered within its enclosing box.
    

## VCentered {doc}

    A convenience class to create a :class:`Vlist` whose contents are
    centered within its enclosing box.
    

## Kern {doc}

    A :class:`Kern` node has a width field to specify a (normally
    negative) amount of spacing. This spacing correction appears in
    horizontal lists between letters like A and V when the font
    designer said that it looks better to move them closer together or
    further apart. A kern node can also appear in a vertical list,
    when its *width* denotes additional spacing in the vertical
    direction.
    

## SubSuperCluster {doc}

    :class:`SubSuperCluster` is a sort of hack to get around that fact
    that this code do a two-pass parse like TeX.  This lets us store
    enough information in the hlist itself, namely the nucleus, sub-
    and super-script, such that if another script follows that needs
    to be attached, it can be reconfigured on the fly.
    

## AutoHeightChar {doc}

    :class:`AutoHeightChar` will create a character as close to the
    given height and depth as possible.  When using a font with
    multiple height versions of some characters (such as the BaKoMa
    fonts), the correct glyph will be selected, otherwise this will
    always just return a scaled version of the glyph.
    

## AutoHeightChar.__init__#for:fontname, sym in alternatives/if:char.height + char.depth >= target_total - 0.2 * xHeight {lead}
Ensure that size 0 is chosen when the text is regular sized but
with descender glyphs by subtracting 0.2 * xHeight

## AutoWidthChar {doc}

    :class:`AutoWidthChar` will create a character as close to the
    given width as possible.  When using a font with multiple width
    versions of some characters (such as the BaKoMa fonts), the
    correct glyph will be selected, otherwise this will always just
    return a scaled version of the glyph.
    

## Ship {doc}

    Once the boxes have been set up, this sends them to output.  Since
    boxes can be inside of boxes inside of boxes, the main work of
    :class:`Ship` is done by two mutually recursive routines,
    :meth:`hlist_out` and :meth:`vlist_out`, which traverse the
    :class:`Hlist` nodes and :class:`Vlist` nodes inside of horizontal
    and vertical boxes.  The global variables used in TeX to store
    state as it processes have become member variables here.
    

## Ship.max_push {trail}
Deepest nesting of push commands so far

## Ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, List)/if:len(p.children) == 0 {lead}
node623

## Ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, List)/if:len(p.children) == 0/else/if:isinstance(p, Hlist)/else/call:self.vlist_out {lead}
p.vpack(box.height + box.depth, 'exactly')

## Ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, Box)/assign:rule_height {lead}
node624

## Ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, Glue)/assign:glue_spec {lead}
node625

## Ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, Glue)/if:glue_sign != 0 {trail}
normal

## Ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, Glue)/if:glue_sign != 0/if:glue_sign == 1 {trail}
stretching

## Ship.vlist_out#for:p in box.children/if:isinstance(p, Kern)/elif:isinstance(p, Glue)/if:glue_sign != 0 {trail}
normal

## Ship.vlist_out#for:p in box.children/if:isinstance(p, Kern)/elif:isinstance(p, Glue)/if:glue_sign != 0/if:glue_sign == 1 {trail}
stretching

## Ship.vlist_out#for:p in box.children/if:isinstance(p, Kern)/elif:isinstance(p, Glue)/if:glue_sign != 0/if:glue_sign == 1/elif:glue_spec.shrink_order == glue_order {trail}
shrinking

## Error {lead}
\#############################################################################
PARSER

## Error {doc}

    Helper class to raise parser errors.
    

## Parser {doc}

    This is the pyparsing-based parser for math expressions.  It
    actually parses full strings *containing* math expressions, in
    that raw text may also appear outside of pairs of ``$``.

    The grammar is based directly on that in TeX, though it cuts a few
    corners.
    

## Parser.__init__#assign:p.accent~1 {lead}
All forward declarations are here

## Parser.__init__#for:key, val in vars(p).items()~1 {lead}
Set names on everything -- very useful for debugging

## Parser.__init__#assign:p.placeable~2 {lead~1}
Must be before accent so named symbols that are

## Parser.__init__#assign:p.placeable~2 {lead~2}
prefixed with an accent name work

## Parser.__init__#assign:p.placeable~2 {lead~3}
Must be before symbol as all accents are symbols

## Parser.__init__#assign:p.placeable~2 {lead~4}
Must be third to catch all named symbols and single

## Parser.__init__#assign:p.placeable~2 {lead~5}
chars not in a group

## Parser.__init__#assign:p.token~2 {lead}
Must be last

## Parser.__init__#for:key, val in vars(p).items()~2 {lead}
Set actions

## Parser.parse {doc}

        Parse expression *s* using the given *fonts_object* for
        output, at the given *fontsize* and *dpi*.

        Returns the parse tree of :class:`Node` instances.
        

## Parser.State {lead}
The state of the parser is maintained in a stack.  Upon
entering and leaving a group { } or math/non-math, the stack
is pushed and popped accordingly.  The current state always
exists in the top element of the stack.

## Parser.State {doc}

        Stores the state of the parser.

        States are pushed and popped from a stack as necessary, and
        the "current" state is always at the top of the stack.
        

## Parser.get_state {doc}

        Get the current :class:`State` of the parser.
        

## Parser.pop_state {doc}

        Pop a :class:`State` off of the stack.
        

## Parser.push_state {doc}

        Push a new :class:`State` onto the stack which is just a copy
        of the current state.
        

## Parser.non_math#call:self.push_state {lead}
We're going into math now, so set font to 'it'

## Parser._make_space#assign:state {lead}
All spaces are relative to em width

## Parser._space_widths#key:r'\,' {trail}
3/18 em = 3 mu

## Parser._space_widths#key:r'\thinspace' {trail}
3/18 em = 3 mu

## Parser._space_widths#key:r'\/' {trail}
3/18 em = 3 mu

## Parser._space_widths#key:r'\>' {trail}
4/18 em = 4 mu

## Parser._space_widths#key:r'\:' {trail}
4/18 em = 4 mu

## Parser._space_widths#key:r'\;' {trail}
5/18 em = 5 mu

## Parser._space_widths#key:r'\ ' {trail}
6/18 em = 6 mu

## Parser._space_widths#key:r'~' {trail}
6/18 em = 6 mu, nonbreakable

## Parser._space_widths#key:r'\enspace' {trail}
9/18 em = 9 mu

## Parser._space_widths#key:r'\quad' {trail}
1 em = 18 mu

## Parser._space_widths#key:r'\qquad' {trail}
2 em = 36 mu

## Parser._space_widths#key:r'\!' {trail}
-3/18 em = -3 mu

## Parser.symbol#if:c in self._spaced_symbols/assign:prev_char {lead}
iterate until we find previous character, needed for cases
such as ${ -2}$, $ -2$, or $   -2$.

## Parser.symbol#if:c in self._spaced_symbols/if:c in self._binary_operators and (len(s[:loc].split()) == 0 or prev_char == '{' or prev_char in self._left_delim) {lead}
Binary operators at start of string should not be spaced

## Parser.symbol#if:c in self._spaced_symbols/elif:c in self._punctuation_symbols/if:c == ',' {lead}
Do not space commas between brackets

## Parser.symbol#if:c in self._spaced_symbols/elif:c in self._punctuation_symbols/if:c == '.' and s[loc - 1].isdigit() and s[loc + 1].isdigit() {lead}
Do not space dots as decimal separators

## Parser._char_over_chars#key:r'AA' {lead}
The first 2 entries in the tuple are (font, char, sizescale) for
the two symbols under and over.  The third element is the space
(in multiples of underline height)

## Parser._snowflake {lead}
make a lambda and call it to get the namespace right

## Parser.operatorname#for:c in toks[0] {lead}
Change the font of Chars, but leave Kerns alone

## Parser.start_group#if:len(toks) {lead}
Deal with LaTeX-style font tokens

## Parser.subsuper#assign:napostrophes {lead}
Pick all of the apostrophes out, including first apostrophes that
have been parsed as characters

## Parser.subsuper#if:len(toks) == 0/elif:len(toks) == 1/if:not napostrophes/return {trail}
.asList()

## Parser.subsuper#if:len(toks) == 0/elif:len(toks) in (2, 3)/assign:nucleus {lead}
single subscript or superscript

## Parser.subsuper#if:len(toks) == 0/elif:len(toks) in (4, 5)/assign:nucleus {lead}
subscript and superscript

## Parser.subsuper#if:napostrophes/call:super.kern {lead}
kern() and hpack() needed to get the metrics right after
extending

## Parser.subsuper#if:self.is_overunder(nucleus) {lead}
Handle over/under symbols, such as sum or integral

## Parser.subsuper#assign:last_char {lead}
We remove kerning on the last character for consistency (otherwise
it will compute kerning based on non-shrunk characters and may put
them too close together when superscripted)
We change the width of the last character to match the advance to
consider some fonts with weird metrics: e.g. stix's f has a width of
7.75 and a kerning of -4.0 for an advance of 3.72, and we want to put
the superscript at the advance

## Parser.subsuper#if:isinstance(nucleus, Hlist)/if:len(new_children)/if:isinstance(new_children[-1], Kern) and hasattr(new_children[-2], '_metrics') {lead}
remove last kern

## Parser.subsuper#if:isinstance(nucleus, Hlist)/assign:nucleus {lead}
create new Hlist without kerning

## Parser.subsuper#assign:constants {lead}
Handle regular sub/superscripts

## Parser.subsuper#assign:superkern {lead}
Compute kerning for sub and super

## Parser.subsuper#if:super is None/assign:x {lead}
node757

## Parser.subsuper#if:super is None/else/if:sub is None/else {trail}
Both sub and superscript

## Parser.subsuper#if:super is None/else/if:sub is None/else/assign:clr {lead}
If sub and superscript collide, move super up

## Parser._genfrac#if:style != self._math_style_dict['displaystyle'] {lead}
If style != displaystyle == 0, shrink the num and den

## Parser._genfrac#assign:vlist/arg:[cnum, Vbox(0, thickness * 2.0), Hrule(state, rule), Vbox(0, thickness * 2.0), cden ]/item:cnum {trail}
numerator

## Parser._genfrac#assign:vlist/arg:[cnum, Vbox(0, thickness * 2.0), Hrule(state, rule), Vbox(0, thickness * 2.0), cden ]/item:Vbox(0, thickness * 2.0)~1/arg:0 {trail}
space

## Parser._genfrac#assign:vlist/arg:[cnum, Vbox(0, thickness * 2.0), Hrule(state, rule), Vbox(0, thickness * 2.0), cden ]/item:Hrule(state, rule)/arg:state {trail}
rule

## Parser._genfrac#assign:vlist/arg:[cnum, Vbox(0, thickness * 2.0), Hrule(state, rule), Vbox(0, thickness * 2.0), cden ]/item:Vbox(0, thickness * 2.0)~2/arg:0 {trail}
space

## Parser._genfrac#assign:vlist/arg:[cnum, Vbox(0, thickness * 2.0), Hrule(state, rule), Vbox(0, thickness * 2.0), cden ]/item:cden {trail}
denominator

## Parser._genfrac#assign:metrics {lead}
Shift so the fraction line sits in the middle of the
equals sign

## Parser.sqrt#assign:height~1 {lead}
Determine the height of the body, and add a little extra to
the height so it doesn't seem cramped

## Parser.sqrt#assign:padded_body {lead}
Put a little extra space to the left and right of the body

## Parser.sqrt#call:rightside.vpack {lead}
Stretch the glue between the hrule and the body

## Parser.sqrt#if:root is None {lead}
Add the root and shift it upward so it is above the tick.
The value of 0.6 is a hard-coded hack ;)

## Parser.sqrt#assign:hlist/arg:[root_vlist, Kern(-check.width * 0.5), check, rightside]/item:root_vlist {trail}
Root

## Parser.sqrt#assign:hlist/arg:[root_vlist, Kern(-check.width * 0.5), check, rightside]/item:Kern(-check.width * 0.5) {lead}
Negative kerning to put root over tick

## Parser.sqrt#assign:hlist/arg:[root_vlist, Kern(-check.width * 0.5), check, rightside]/item:check {trail}
Check

## Parser.sqrt#assign:hlist/arg:[root_vlist, Kern(-check.width * 0.5), check, rightside]/item:rightside {trail}
Body

## Parser.overline#assign:rightside {lead}
Place overline above body

## Parser.overline#call:rightside.vpack {lead}
Stretch the glue between the hrule and the body

## Parser._auto_sized_delimiter#if:front != '.' {lead}
\left. and \right. aren't supposed to produce any symbols

## MathTextParser {lead}
\#############################################################################
MAIN

## MathTextParser.__init__ {doc}

        Create a MathTextParser for the given backend *output*.
        

## MathTextParser.parse {doc}

        Parse the given math expression *s* at the given *dpi*.  If
        *prop* is provided, it is a
        :class:`~matplotlib.font_manager.FontProperties` object
        specifying the "default" font to use in the math expression,
        used for all non-math text.

        The results are cached, so multiple calls to :meth:`parse`
        with the same expression should be fast.
        

## MathTextParser.parse#if:self._parser is None {lead}
This is a class variable so we don't rebuild the parser
with each request.

## MathTextParser.to_mask {doc}

        Parameters
        ----------
        texstr : str
            A valid mathtext string, e.g., r'IQ: $\sigma_i=15$'.
        dpi : float
            The dots-per-inch setting used to render the text.
        fontsize : int
            The font size in points

        Returns
        -------
        array : 2D uint8 alpha
            Mask array of rasterized tex.
        depth : int
            Offset of the baseline from the bottom of the image, in pixels.
        

## MathTextParser.to_rgba {doc}

        Parameters
        ----------
        texstr : str
            A valid mathtext string, e.g., r'IQ: $\sigma_i=15$'.
        color : color
            The text color.
        dpi : float
            The dots-per-inch setting used to render the text.
        fontsize : int
            The font size in points.

        Returns
        -------
        array : (M, N, 4) array
            RGBA color values of rasterized tex, colorized with *color*.
        depth : int
            Offset of the baseline from the bottom of the image, in pixels.
        

## MathTextParser.to_png {doc}

        Render a tex expression to a PNG file.

        Parameters
        ----------
        filename
            A writable filename or fileobject.
        texstr : str
            A valid mathtext string, e.g., r'IQ: $\sigma_i=15$'.
        color : color
            The text color.
        dpi : float
            The dots-per-inch setting used to render the text.
        fontsize : int
            The font size in points.

        Returns
        -------
        depth : int
            Offset of the baseline from the bottom of the image, in pixels.
        

## MathTextParser.get_depth {doc}

        Parameters
        ----------
        texstr : str
            A valid mathtext string, e.g., r'IQ: $\sigma_i=15$'.
        dpi : float
            The dots-per-inch setting used to render the text.

        Returns
        -------
        depth : int
            Offset of the baseline from the bottom of the image, in pixels.
        

## math_to_image {doc}

    Given a math expression, renders it in a closely-clipped bounding
    box to an image file.

    *s*
       A math expression.  The math portion should be enclosed in
       dollar signs.

    *filename_or_obj*
       A filepath or writable file-like object to write the image data
       to.

    *prop*
       If provided, a FontProperties() object describing the size and
       style of the text.

    *dpi*
       Override the output dpi, otherwise use the default associated
       with the output format.

    *format*
       The output format, e.g., 'svg', 'pdf', 'ps' or 'png'.  If not
       provided, will be deduced from the filename.
    

## math_to_image#import:matplotlib.backends {lead}
backend_agg supports all of the core output formats
