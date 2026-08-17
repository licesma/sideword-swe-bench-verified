---
style: numpy
---

## <module> {doc}

Implementation details for :mod:`.mathtext`.


## get_unicode_index#decorator:_api.delete_parameter {lead}
\#############################################################################
FONTS

## get_unicode_index {trail}
Publicly exported.

## get_unicode_index {doc}

    Return the integer index (from the Unicode table) of *symbol*.

    Parameters
    ----------
    symbol : str
        A single (Unicode) character, a TeX command (e.g. r'\pi') or a Type1
        symbol name (e.g. 'phi').
    math : bool, default: False
        If True (deprecated), replace ASCII hyphen-minus by Unicode minus.
    

## get_unicode_index#if:math and symbol == '-' {lead}
From UTF #25: U+2212 minus sign is the preferred
representation of the unary and binary minus sign rather than
the ASCII-derived U+002D hyphen-minus, because minus sign is
unambiguous and because it is rendered with a more desirable
length, usually longer than a hyphen.
Remove this block when the 'math' parameter is deleted.

## get_unicode_index#try~1 {trail}
This will succeed if symbol is a single Unicode char

## get_unicode_index#try~2 {trail}
Is symbol a TeX symbol (i.e. \alpha)

## Output {doc}

    Result of `ship`\ping a box: lists of positioned glyphs and rectangles.

    This class is not exposed to end users, but converted to a `VectorParse` or
    a `RasterParse` by `.MathTextParser.parse`.
    

## Output.glyphs {trail}
(ox, oy, info)

## Output.rects {trail}
(x1, y1, x2, y2)

## Output.to_raster#assign:xmin {lead}
Metrics y's and mathtext y's are oriented in opposite directions,
hence the switch between ymin and ymax.

## Output.to_raster#assign:shifted {lead}
Ideally, we could just use self.glyphs and self.rects here, shifting
their coordinates by (-xmin, -ymin), but this yields slightly
different results due to floating point slop; shipping twice is the
old approach and keeps baseline images backcompat.

## Fonts {doc}

    An abstract base class for a system of fonts to use for mathtext.

    The class must be able to take symbol keys and font file names and
    return the character metrics.  It also delegates to a backend class
    to do the actual drawing.
    

## Fonts.__init__ {doc}

        Parameters
        ----------
        default_font_prop : `~.font_manager.FontProperties`
            The default non-math font, or the base font for Unicode (generic)
            font rendering.
        load_glyph_flags : int
            Flags passed to the glyph loader (e.g. ``FT_Load_Glyph`` and
            ``FT_Load_Char`` for FreeType-based fonts).
        

## Fonts.get_kern {doc}

        Get the kerning distance for font between *sym1* and *sym2*.

        See `~.Fonts.get_metrics` for a detailed description of the parameters.
        

## Fonts.get_metrics {doc}

        Parameters
        ----------
        font : str
            One of the TeX font names: "tt", "it", "rm", "cal", "sf", "bf",
            "default", "regular", "bb", "frak", "scr".  "default" and "regular"
            are synonyms and use the non-math font.
        font_class : str
            One of the TeX font names (as for *font*), but **not** "bb",
            "frak", or "scr".  This is used to combine two font classes.  The
            only supported combination currently is ``get_metrics("frak", "bf",
            ...)``.
        sym : str
            A symbol in raw TeX form, e.g., "1", "x", or "\sigma".
        fontsize : float
            Font size in points.
        dpi : float
            Rendering dots-per-inch.

        Returns
        -------
        object

            The returned object has the following attributes (all floats,
            except *slanted*):

            - *advance*: The advance distance (in points) of the glyph.
            - *height*: The height of the glyph in points.
            - *width*: The width of the glyph in points.
            - *xmin*, *xmax*, *ymin*, *ymax*: The ink rectangle of the glyph
            - *iceberg*: The distance from the baseline to the top of the
              glyph.  (This corresponds to TeX's definition of "height".)
            - *slanted*: Whether the glyph should be considered as "slanted"
              (currently used for kerning sub/superscripts).
        

## Fonts.render_glyph {doc}

        At position (*ox*, *oy*), draw the glyph specified by the remaining
        parameters (see `get_metrics` for their detailed description).
        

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
        

## Fonts.get_sized_alternatives_for_symbol {doc}

        Override if your font provides multiple sizes of the same
        symbol.  Should return a list of symbols matching *sym* in
        various sizes.  The expression renderer will select the most
        appropriate size for a given situation from this list.
        

## TruetypeFonts {doc}

    A generic base class for all font setups that use Truetype fonts
    (through FT2Font).
    

## TruetypeFonts.__init__#assign:self._get_info {lead}
Per-instance cache.

## TruetypeFonts._get_info {lead}
The return value of _get_info is cached per-instance.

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
    

## UnicodeFonts._cmr10_substitutions {lead}
Some glyphs are not present in the `cmr10` font, and must be brought in
from `cmsy10`. Map the Unicode indices of those glyphs to the indices at
which they are found in `cmsy10`.

## UnicodeFonts._cmr10_substitutions#key:0x00D7 {trail}
Multiplication sign.

## UnicodeFonts._cmr10_substitutions#key:0x2212 {trail}
Minus sign.

## UnicodeFonts.__init__#assign:fallback_rc {lead}
This must come first so the backend's owner is set correctly

## UnicodeFonts.__init__#if:isinstance(self._fallback_font, StixFonts) {lead}
include STIX sized alternatives for glyphs if fallback is STIX

## UnicodeFonts._get_glyph#if:found_symbol {lead}
Only characters in the "Letter" class should be italicized in 'it'
mode.  Greek capital letters should be Roman.

## UnicodeFonts._get_glyph#if:not found_symbol/if:self._fallback_font/else/assign:uniindex {trail}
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

## StixFonts._map_virtual_font#if:fontname in ('rm', 'it') {lead}
Fix some incorrect glyphs.

## StixFonts._map_virtual_font#if:fontname in ('it', 'rm', 'bf') and 0xe000 <= uniindex <= 0xf8ff {lead}
Handle private use area glyphs

## StixFonts.get_sized_alternatives_for_symbol#if:sym == r'\__sqrt__' {lead}
The largest size of the radical symbol in STIX has incorrect
metrics that cause it to be disconnected from the stem.

## StixSansFonts {doc}

    A font handling class for the STIX fonts (that uses sans-serif
    characters by default).
    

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
   Shipping pages out (ship())
   Packaging (hpack() and vpack())
   Data structures for math mode
   Subroutines for math mode
   Typesetting math formulas

Many of the docstrings below refer to a numbered "node" in that
book, e.g., node123

Note that (as TeX) y increases downward, unlike many other parts of
matplotlib.

## SHRINK_FACTOR {lead~3}
How much text shrinks when going to the next-smallest level.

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
Percentage of x-height that sub/superscripts are offset relative to the
nucleus edge for non-slanted nuclei

## FontConstantsBase.delta_slanted {lead}
Additional percentage of last character height above 2/3 of the
x-height that superscripts are offset relative to the subscript
for slanted nuclei

## FontConstantsBase.delta_integral {lead}
Percentage of x-height that superscripts and subscripts are offset for
integrals

## _font_constant_mapping {lead}
Maps font family names to the FontConstantBase subclass to use

## _font_constant_mapping#key:Bitstream Vera Sans {lead}
Map the fonts we used to ship, just for good measure

## _get_font_constant_set#if:constants is STIXFontConstants and isinstance(state.fontset, StixSansFonts) {lead}
STIX sans isn't really its own fonts, just different code points
in the STIX fonts, so we have to detect this one separately.

## Node {doc}
A node in the TeX box model.

## Node.shrink {doc}

        Shrinks one level smaller.  There are only three levels of
        sizes, after which things will no longer get smaller.
        

## Node.render {doc}
Render this node.

## Box {doc}
A node with a physical location.

## Vbox {doc}
A box with only height (zero width).

## Hbox {doc}
A box with only width (zero height and depth).

## Char {doc}

    A single character.

    Unlike TeX, the font information and metrics are stored with each `Char`
    to make it easier to lookup the font metrics when needed.  Note that TeX
    boxes have a width, height, and depth, unlike Type1 and TrueType which use
    a full bounding box and an advance in the x-direction.  The metrics must
    be converted to the TeX model, and the advance (if different from width)
    must be converted into a `Kern` node when the `Char` is added to its parent
    `Hlist`.
    

## Char.__init__#call:self._update_metrics {lead}
The real width, height and depth will be set during the
pack phase, after we know the real fontsize

## Char.get_kerning {doc}

        Return the amount of kerning between this and the given character.

        This method is called when characters are strung together into `Hlist`
        to create `Kern` nodes.
        

## Accent {doc}

    The font metrics need to be dealt with differently for accents,
    since they are already offset correctly from the baseline in
    TrueType fonts.
    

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

## List._set_glue#assign:self.glue_order/arg:0 {lead}
Highest order of glue used by the members of this list.

## Hlist {doc}
A horizontal list of boxes.

## Hlist.kern {doc}

        Insert `Kern` nodes between `Char` nodes to set kerning.

        The `Char` nodes themselves determine the amount of kerning they need
        (in `~Char.get_kerning`), and this function just creates the correct
        linked list.
        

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

        Compute the dimensions of the resulting boxes, and adjust the glue if
        one of those dimensions is pre-specified.  The computed sizes normally
        enclose all of the material inside the new box; but some items may
        stick out if negative glue is used, if the box is overfull, or if a
        ``\vbox`` includes other boxes that have been shifted left.

        Parameters
        ----------
        w : float, default: 0
            A width.
        m : {'exactly', 'additional'}, default: 'additional'
            Whether to produce a box whose width is 'exactly' *w*; or a box
            with the natural width of the contents, plus *w* ('additional').

        Notes
        -----
        The defaults produce a box with the natural width of the contents.
        

## Hlist.hpack#assign:h {lead}
I don't know why these get reset in TeX.  Shift_amount is pretty
much useless if we do.
self.shift_amount = 0.

## Vlist {doc}
A vertical list of boxes.

## Vlist.vpack {doc}

        Compute the dimensions of the resulting boxes, and to adjust the glue
        if one of those dimensions is pre-specified.

        Parameters
        ----------
        h : float, default: 0
            A height.
        m : {'exactly', 'additional'}, default: 'additional'
            Whether to produce a box whose height is 'exactly' *h*; or a box
            with the natural height of the contents, plus *h* ('additional').
        l : float, default: np.inf
            The maximum height.

        Notes
        -----
        The defaults produce a box with the natural height of the contents.
        

## Vlist.vpack#assign:w {lead}
I don't know why these get reset in TeX.  Shift_amount is pretty
much useless if we do.
self.shift_amount = 0.

## Rule {doc}

    A solid black rectangle.

    It has *width*, *depth*, and *height* fields just as in an `Hlist`.
    However, if any of these dimensions is inf, the actual value will be
    determined by running the rule up to the boundary of the innermost
    enclosing box.  This is called a "running dimension".  The width is never
    running in an `Hlist`; the height and depth are never running in a `Vlist`.
    

## Hrule {doc}
Convenience class to create a horizontal rule.

## Vrule {doc}
Convenience class to create a vertical rule.

## Glue {doc}

    Most of the information in this object is stored in the underlying
    ``_GlueSpec`` class, which is shared between multiple glue objects.
    (This is a memory optimization which probably doesn't matter anymore, but
    it's easier to stick to what TeX does.)
    

## HCentered {doc}

    A convenience class to create an `Hlist` whose contents are
    centered within its enclosing box.
    

## VCentered {doc}

    A convenience class to create a `Vlist` whose contents are
    centered within its enclosing box.
    

## Kern {doc}

    A `Kern` node has a width field to specify a (normally
    negative) amount of spacing. This spacing correction appears in
    horizontal lists between letters like A and V when the font
    designer said that it looks better to move them closer together or
    further apart. A kern node can also appear in a vertical list,
    when its *width* denotes additional spacing in the vertical
    direction.
    

## AutoHeightChar {doc}

    A character as close to the given height and depth as possible.

    When using a font with multiple height versions of some characters (such as
    the BaKoMa fonts), the correct glyph will be selected, otherwise this will
    always just return a scaled version of the glyph.
    

## AutoHeightChar.__init__#for:fontname, sym in alternatives/if:char.height + char.depth >= target_total - 0.2 * xHeight {lead}
Ensure that size 0 is chosen when the text is regular sized but
with descender glyphs by subtracting 0.2 * xHeight

## AutoWidthChar {doc}

    A character as close to the given width as possible.

    When using a font with multiple width versions of some characters (such as
    the BaKoMa fonts), the correct glyph will be selected, otherwise this will
    always just return a scaled version of the glyph.
    

## ship {doc}

    Ship out *box* at offset *xy*, converting it to an `Output`.

    Since boxes can be inside of boxes inside of boxes, the main work of `ship`
    is done by two mutually recursive routines, `hlist_out` and `vlist_out`,
    which traverse the `Hlist` nodes and `Vlist` nodes inside of horizontal
    and vertical boxes.  The global variables used in TeX to store state as it
    processes have become local variables here.
    

## ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, List)/if:len(p.children) == 0 {lead}
node623

## ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, List)/if:len(p.children) == 0/else/if:isinstance(p, Hlist)/else/call:vlist_out {lead}
p.vpack(box.height + box.depth, 'exactly')

## ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, Box)/assign:rule_height {lead}
node624

## ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, Glue)/assign:glue_spec {lead}
node625

## ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, Glue)/if:glue_sign != 0 {trail}
normal

## ship.hlist_out#for:p in box.children/if:isinstance(p, Char)/elif:isinstance(p, Glue)/if:glue_sign != 0/if:glue_sign == 1 {trail}
stretching

## ship.vlist_out#for:p in box.children/if:isinstance(p, Kern)/elif:isinstance(p, Glue)/if:glue_sign != 0 {trail}
normal

## ship.vlist_out#for:p in box.children/if:isinstance(p, Kern)/elif:isinstance(p, Glue)/if:glue_sign != 0/if:glue_sign == 1 {trail}
stretching

## ship.vlist_out#for:p in box.children/if:isinstance(p, Kern)/elif:isinstance(p, Glue)/if:glue_sign != 0/if:glue_sign == 1/elif:glue_spec.shrink_order == glue_order {trail}
shrinking

## Error {lead}
\#############################################################################
PARSER

## Error {doc}
Helper class to raise parser errors.

## ParserState {doc}

    Parser state.

    States are pushed and popped from a stack as necessary, and the "current"
    state is always at the top of the stack.

    Upon entering and leaving a group { } or math/non-math, the stack is pushed
    and popped accordingly.
    

## ParserState.get_current_underline_thickness {doc}
Return the underline thickness for this state.

## cmd {doc}

    Helper to define TeX commands.

    ``cmd("\cmd", args)`` is equivalent to
    ``"\cmd" - (args | Error("Expected \cmd{arg}{...}"))`` where the names in
    the error message are taken from element names in *args*.  If *expr*
    already includes arguments (e.g. "\cmd{arg}{...}"), then they are stripped
    when constructing the parse element, but kept (and *expr* is used as is) in
    the error message.
    

## Parser {doc}

    A pyparsing-based parser for strings containing math expressions.

    Raw text may also appear outside of pairs of ``$``.

    The grammar is based directly on that in TeX, though it cuts a few corners.
    

## Parser.__init__.set_names_and_parse_actions#for:key, val in vars(p).items()/if:not key.startswith('_')/call:val.setName {lead}
Set names on everything -- very useful for debugging

## Parser.__init__.set_names_and_parse_actions#for:key, val in vars(p).items()/if:not key.startswith('_')/if:hasattr(self, key) {lead}
Set actions

## Parser.__init__.csnames {lead~1}
Root definitions.

## Parser.__init__.csnames {lead~2}
In TeX parlance, a csname is a control sequence name (a "\foo").

## Parser.__init__#call:set_names_and_parse_actions~1 {trail}
for root definitions.

## Parser.__init__#assign:p.accent~1 {lead}
Mutually recursive definitions.  (Minimizing the number of Forward
elements is important for speed.)

## Parser.__init__#call:set_names_and_parse_actions~2 {trail}
for mutually recursive definitions.

## Parser.__init__#assign:p.placeable~2 {lead~1}
Must be before symbol as all accents are symbols

## Parser.__init__#assign:p.placeable~2 {lead~2}
Must be second to catch all named symbols and single

## Parser.__init__#assign:p.placeable~2 {lead~3}
chars not in a group

## Parser.__init__#assign:p.token~2 {lead}
Must be last

## Parser.__init__#assign:p.math {lead}
Leaf definitions.

## Parser.__init__#call:set_names_and_parse_actions~3 {trail}
for leaf definitions.

## Parser._in_subscript_or_superscript {lead}
To add space to nucleus operators after sub/superscripts

## Parser.parse {doc}

        Parse expression *s* using the given *fonts_object* for
        output, at the given *fontsize* and *dpi*.

        Returns the parse tree of `Node` instances.
        

## Parser.parse#try/except:ParseBaseException/raise:ValueError {lead}
explain becomes a plain method on pyparsing 3 (err.explain(0)).

## Parser.parse#assign:self._em_width_cache~2 {lead}
prevent operator spacing from leaking into a new expression

## Parser.get_state {doc}
Get the current `State` of the parser.

## Parser.pop_state {doc}
Pop a `State` off of the stack.

## Parser.push_state {doc}
Push a new `State` onto the stack, copying the current state.

## Parser.non_math#call:self.push_state {lead}
We're going into math now, so set font to 'it'

## Parser._make_space#assign:state {lead}
In TeX, an em (the unit usually used to measure horizontal lengths)
is not the width of the character 'm'; it is the same in different
font styles (e.g. roman or italic). Mathtext, however, uses 'm' in
the italic style so that horizontal spaces don't depend on the
current font style.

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

## Parser.symbol#if:c == "-"/assign:c {lead}
"U+2212 minus sign is the preferred representation of the unary
and binary minus sign rather than the ASCII-derived U+002D
hyphen-minus, because minus sign is unambiguous and because it
is rendered with a more desirable length, usually longer than a
hyphen." (https://www.unicode.org/reports/tr25/)

## Parser.symbol#if:c in self._spaced_symbols/assign:prev_char {lead}
iterate until we find previous character, needed for cases
such as ${ -2}$, $ -2$, or $   -2$.

## Parser.symbol#if:c in self._spaced_symbols/if:c in self._binary_operators and (len(s[:loc].split()) == 0 or prev_char == '{' or prev_char in self._left_delims) {lead}
Binary operators at start of string should not be spaced

## Parser.symbol#if:c in self._spaced_symbols/elif:c in self._punctuation_symbols/if:c == ',' {lead}
Do not space commas between brackets

## Parser.symbol#if:c in self._spaced_symbols/elif:c in self._punctuation_symbols/if:c == '.' and prev_char.isdigit() and next_char.isdigit() {lead}
Do not space dots as decimal separators

## Parser.operatorname#assign:name {lead}
Change the font of Chars, but leave Kerns alone

## Parser.operatorname#if:next_char not in delimiters and name not in self._overunder_functions/assign:hlist_list {lead}
Add thin space except when followed by parenthesis, bracket, etc.

## Parser.operatorname#if:next_char in {'^', '_'} {lead}
if followed by a super/subscript, set flag to true
This flag tells subsuper to add space after this operator

## Parser.start_group#if:toks.get("font") {lead}
Deal with LaTeX-style font tokens

## Parser.subsuper#if:napostrophes/call:super.kern {lead}
kern() and hpack() needed to get the metrics right after
extending

## Parser.subsuper#if:self.is_overunder(nucleus) {lead}
Handle over/under symbols, such as sum or prod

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

## Parser.subsuper#assign:spaced_nucleus {lead}
Do we need to add a space after the nucleus?
To find out, check the flag set by operatorname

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

## Parser._genset#if:s[loc + 1] == "u" {trail}
\underset

## Parser._genset#if:s[loc + 1] == "u"/assign:vlist/arg:[cbody, Vbox(0, vgap), cannotation ]/item:cbody {trail}
body

## Parser._genset#if:s[loc + 1] == "u"/assign:vlist/arg:[cbody, Vbox(0, vgap), cannotation ]/item:Vbox(0, vgap)/arg:0 {trail}
space

## Parser._genset#if:s[loc + 1] == "u"/assign:vlist/arg:[cbody, Vbox(0, vgap), cannotation ]/item:cannotation {trail}
annotation

## Parser._genset#if:s[loc + 1] == "u"/assign:vlist.shift_amount {lead}
Shift so the body sits in the same vertical position

## Parser._genset#if:s[loc + 1] == "u"/else {trail}
\overset

## Parser._genset#if:s[loc + 1] == "u"/else/assign:vlist/arg:[cannotation, Vbox(0, vgap), cbody ]/item:cannotation {trail}
annotation

## Parser._genset#if:s[loc + 1] == "u"/else/assign:vlist/arg:[cannotation, Vbox(0, vgap), cbody ]/item:Vbox(0, vgap)/arg:0 {trail}
space

## Parser._genset#if:s[loc + 1] == "u"/else/assign:vlist/arg:[cannotation, Vbox(0, vgap), cbody ]/item:cbody {trail}
body

## Parser._genset#return {lead}
To add horizontal gap between symbols: wrap the Vlist into
an Hlist and extend it with an Hbox(0, horizontal_gap)

## Parser.sqrt#assign:height~1 {lead}
Determine the height of the body, and add a little extra to
the height so it doesn't seem cramped

## Parser.sqrt#assign:padded_body {lead}
Put a little extra space to the left and right of the body

## Parser.sqrt#call:rightside.vpack {lead}
Stretch the glue between the hrule and the body

## Parser.sqrt#if:not root {lead}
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

## Parser.auto_delim#return/arg:toks["mid"].asList() if "mid" in toks else [] {lead}
if "mid" in toks ... can be removed when requiring pyparsing 3.
