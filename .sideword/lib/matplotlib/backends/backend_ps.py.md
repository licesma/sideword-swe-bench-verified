---
style: numpy
---

## <module> {doc}

A PostScript backend, which can produce both PostScript .ps and .eps.


## __getattr__.ps_backend_helper {lead}
module-level deprecations

## quote_ps_string {doc}

    Quote dangerous characters of S for use in a PostScript string constant.
    

## _move_path_to_path_or_stream {doc}

    Move the contents of file at *src* to path-or-filelike *dst*.

    If *dst* is a path, the metadata of *src* are *not* copied.
    

## _font_to_ps_type3 {doc}

    Subset *chars* from the font at *font_path* into a Type 3 font.

    Parameters
    ----------
    font_path : path-like
        Path to the font to be subsetted.
    chars : str
        The characters to include in the subsetted font.

    Returns
    -------
    str
        The string representation of a Type 3 font, which can be included
        verbatim into a PostScript file.
    

## _font_to_ps_type3#for:glyph_id in glyph_ids/call:entries.append/arg:"/%(name)s{%(bbox)s sc\n" % { "name": font.get_glyph_name(glyph_id), "bbox": " ".join(map(str, [g.horiAdvance, 0, *g.bbox])), } + _path.convert_to_string( Path(v * 64, c), None, None, False, None, 0, [b"m", b"l", b"", b"c", b""], True).decode("ascii") + "ce} _d" {lead~1}
Convert back to TrueType's internal units (1/64's).
(Other dimensions are already in these units.)

## _font_to_ps_type3#for:glyph_id in glyph_ids/call:entries.append/arg:"/%(name)s{%(bbox)s sc\n" % { "name": font.get_glyph_name(glyph_id), "bbox": " ".join(map(str, [g.horiAdvance, 0, *g.bbox])), } + _path.convert_to_string( Path(v * 64, c), None, None, False, None, 0, [b"m", b"l", b"", b"c", b""], True).decode("ascii") + "ce} _d" {lead~2}
No code for quad Beziers triggers auto-conversion to cubics.
Drop intermediate closepolys (relying on the outline
decomposer always explicitly moving to the closing point
first).

## _font_to_ps_type42 {doc}

    Subset *chars* from the font at *font_path* into a Type 42 font at *fh*.

    Parameters
    ----------
    font_path : path-like
        Path to the font to be subsetted.
    chars : str
        The characters to include in the subsetted font.
    fh : file-like
        Where to write the font.
    

## _font_to_ps_type42#try/assign:font {lead}
Give ttconv a subsetted font along with updated glyph_ids.

## _font_to_ps_type42#try/with:TemporaryDirectory()/call:convert_ttf_to_ps {lead}
TODO: allow convert_ttf_to_ps to input file objects (BytesIO)

## _log_if_debug_on {doc}

    Wrap `RendererPS` method *meth* to emit a PS comment with the method name,
    if the global flag `debugPS` is set.
    

## RendererPS {doc}

    The renderer handles all the drawing primitives using a graphics
    context instance that controls the colors/styles.
    

## RendererPS.__init__#call:super().__init__ {lead}
Although postscript itself is dpi independent, we need to inform the
image code about a requested dpi to generate high resolution images
and them scale them before embedding them.

## RendererPS.color {lead}
current renderer state (None=uninitialised)

## RendererPS._is_transparent#if:rgb_or_rgba is None/return {trail}
Consistent with rgbFace semantics.

## RendererPS._is_transparent#if:rgb_or_rgba is None/else {trail}
len() == 3.

## RendererPS._linejoin_cmd#assign:linejoin {lead}
Support for directly passing integer values is for backcompat.

## RendererPS._linecap_cmd#assign:linecap {lead}
Support for directly passing integer values is for backcompat.

## RendererPS.get_image_magnification {doc}

        Get the factor by which to magnify images passed to draw_image.
        Allows a backend to have images at a different resolution to other
        artists.
        

## RendererPS.draw_image#param:self {post}
docstring inherited

## RendererPS.draw_image#assign:data/item:::-1 {trail}
Vertically flipped rgb values.

## RendererPS.draw_image#assign:hexdata/arg:"\n" {trail}
Linewrap to 128 chars.

## RendererPS.draw_path#assign:clip {lead}
docstring inherited

## RendererPS.draw_markers#param:self {post}
docstring inherited

## RendererPS.draw_markers#assign:ps_cmd {lead~1}
construct the generic marker command:

## RendererPS.draw_markers#assign:ps_cmd {lead~2}
don't want the translate to be global

## RendererPS.draw_path_collection#assign:len_path {lead}
Is the optimization worth it? Rough calculation:
cost of emitting a path in-line is
    (len_path + 2) * uses_per_path
cost of definition+use is
    (len_path + 3) + 3 * uses_per_path

## RendererPS.draw_tex#if:self._is_transparent(gc.get_rgb()) {lead}
docstring inherited

## RendererPS.draw_tex#if:self._is_transparent(gc.get_rgb())/return {trail}
Special handling for fully transparent.

## RendererPS.draw_tex#assign:pos {lead}
Stick to the bottom alignment.

## RendererPS.draw_text#param:self {post}
docstring inherited

## RendererPS.draw_text#if:self._is_transparent(gc.get_rgb())/return {trail}
Special handling for fully transparent.

## RendererPS.draw_text#assign:stream {trail}
list of (ps_name, x, char_name)

## RendererPS.draw_text#if:mpl.rcParams['ps.useafm']/assign:last_name {trail}
kerns returns 0 for None.

## RendererPS.draw_mathtext {doc}
Draw the math text using matplotlib.mathtext.

## RendererPS.draw_gouraud_triangles#assign:hexdata/arg:"\n" {trail}
Linewrap to 128 chars.

## RendererPS._draw_ps {doc}

        Emit the PostScript snippet *ps* with all the attributes from *gc*
        applied.  *ps* must consist of PostScript commands to construct a path.

        The *fill* and/or *stroke* kwargs can be set to False if the *ps*
        string already includes filling and/or stroking, in which case
        `_draw_ps` is just supplying properties and clipping.
        

## FigureCanvasPS._print_ps#assign:self.figure.dpi {trail}
Override the dpi kwarg

## FigureCanvasPS._print_ps#assign:source_date_epoch {lead}
See https://reproducible-builds.org/specs/source-date-epoch/

## FigureCanvasPS._print_figure {doc}

        Render the figure to a filesystem path or a file-like object.

        Parameters are as for `.print_figure`, except that *dsc_comments* is a
        string containing Document Structuring Convention comments,
        generated from the *metadata* parameter to `.print_figure`.
        

## FigureCanvasPS._print_figure#assign:width, height {lead}
find the appropriate papertype

## FigureCanvasPS._print_figure#if:mpl.rcParams['ps.usedistiller']~1/if:width > paper_width or height > paper_height {lead}
distillers improperly clip eps files if pagesize is too small

## FigureCanvasPS._print_figure#assign:xo {lead}
center the figure on the paper

## FigureCanvasPS._print_figure#assign:ps_renderer {lead}
mixed mode rendering

## FigureCanvasPS._print_figure.print_figure_impl#if:is_eps {lead}
write the PostScript headers

## FigureCanvasPS._print_figure.print_figure_impl#if:not mpl.rcParams['ps.useafm']~2/for:font_path, chars in ps_renderer._character_tracker.used.items()/if:len(chars) > 255 {lead}
Can't use more than 255 chars from a single Type 3 font.

## FigureCanvasPS._print_figure.print_figure_impl#if:not mpl.rcParams['ps.useafm']~2/for:font_path, chars in ps_renderer._character_tracker.used.items()/if:fonttype == 3/else {trail}
Type 42 only.

## FigureCanvasPS._print_figure.print_figure_impl#call:print~11 {lead}
write the figure

## FigureCanvasPS._print_figure.print_figure_impl#call:print~12 {lead}
write the trailer

## FigureCanvasPS._print_figure#if:mpl.rcParams['ps.usedistiller']~2/with:TemporaryDirectory() {lead}
We are going to use an external program to process the output.
Write to a temporary file.

## FigureCanvasPS._print_figure#if:mpl.rcParams['ps.usedistiller']~2/else {trail}
Write directly to outfile.

## FigureCanvasPS._print_figure_tex {doc}

        If :rc:`text.usetex` is True, a temporary pair of tex/eps files
        are created to allow tex to manage the text layout via the PSFrags
        package. These files are processed to yield the final ps or eps file.

        The rest of the behavior is as for `._print_figure`.
        

## FigureCanvasPS._print_figure_tex#assign:ps_renderer {lead}
mixed mode rendering

## FigureCanvasPS._print_figure_tex#with:TemporaryDirectory() {lead}
write to a temp file, we'll move it to outfile when done

## FigureCanvasPS._print_figure_tex#with:TemporaryDirectory()/if:orientation is _Orientation.landscape {trail}
now, ready to rotate

## FigureCanvasPS._print_figure_tex#with:TemporaryDirectory()/if:is_eps {lead}
set the paper size to the figure size if is_eps. The
resulting ps file has the given size with correct bounding
box so that there is no need to call 'pstoeps'

## _convert_psfrags {doc}

    When we want to use the LaTeX backend with postscript, we write PSFrag tags
    to a temporary postscript file, each one marking a position for LaTeX to
    render some text. convert_psfrags generates a LaTeX document containing the
    commands to convert those tags to text. LaTeX/dvips produces the postscript
    file that includes the actual text.
    

## _convert_psfrags#with:mpl.rc_context({ "text.latex.preamble": mpl.rcParams["text.latex.preamble"] + mpl.texmanager._usepackage_if_not_loaded("color") + mpl.texmanager._usepackage_if_not_loaded("graphicx") + mpl.texmanager._usepackage_if_not_loaded("psfrag") + r"\geometry{papersize={%(width)sin,%(height)sin},margin=0in}" % {"width": paper_width, "height": paper_height} })/assign:dvifile/arg:fontsize {trail}
tex's default fontsize.

## _convert_psfrags#with:open(tmppath) {lead}
check if the dvips created a ps in landscape paper.  Somehow,
above latex+dvips results in a ps file in a landscape mode for a
certain figure sizes (e.g., 8.3in, 5.8in which is a5). And the
bounding box of the final output got messed up. We check see if
the generated ps file is in landscape and return this
information. The return value is used in pstoeps step to recover
the correct bounding box. 2010-06-05 JJL

## gs_distill {doc}

    Use ghostscript's pswrite or epswrite device to distill a file.
    This yields smaller files without illegal encapsulated postscript
    operators. The output is low-level, converting text to outlines.
    

## gs_distill#if:eps~2 {lead}
While it is best if above steps preserve the original bounding
box, there seem to be cases when it is not. For those cases,
the original bbox can be restored during the pstoeps step.

## gs_distill#if:eps~2/call:pstoeps {lead}
For some versions of gs, above steps result in a ps file where the
original bbox is no more correct. Do not adjust bbox for now.

## xpdf_distill {doc}

    Use ghostscript's ps2pdf and xpdf's/poppler's pdftops to distill a file.
    This yields smaller files without illegal encapsulated postscript
    operators. This distiller is preferred, generating high-level postscript
    output that treats text as text.
    

## xpdf_distill#call:mpl._get_executable_info~1/arg:"gs" {trail}
Effectively checks for ps2pdf.

## xpdf_distill#with:TemporaryDirectory()/call:cbook._check_and_log_subprocess~1 {lead}
Pass options as `-foo#bar` instead of `-foo=bar` to keep Windows
happy (https://ghostscript.com/doc/9.56.1/Use.htm#MS_Windows).

## get_bbox_header {doc}

    Return a postscript header string for the given bbox lbrt=(l, b, r, t).
    Optionally, return rotate command.
    

## pstoeps {doc}

    Convert the postscript to encapsulated postscript.  The bbox of
    the eps file will be replaced with the given *bbox* argument. If
    None, original bbox will be used.
    

## pstoeps#if:bbox {lead}
if rotated==True, the output eps file need to be rotated

## pstoeps#with:open(epsfile, 'wb') as epsh, open(tmpfile, 'rb')/for:line in tmph~1 {lead}
Modify the header:

## pstoeps#with:open(epsfile, 'wb') as epsh, open(tmpfile, 'rb')/for:line in tmph~2 {lead}
Now rewrite the rest of the file, and modify the trailer.
This is done in a second loop such that the header of the embedded
eps file is not modified.

## psDefs {lead~1}
The following Python dictionary psDefs contains the entries for the
PostScript dictionary mpldict.  This dictionary implements most of
the matplotlib primitives and some abbreviations.

References:
https://www.adobe.com/content/dam/acom/en/devnet/actionscript/articles/PLRM.pdf
http://preserve.mactech.com/articles/mactech/Vol.09/09.04/PostscriptTutorial
http://www.math.ubc.ca/people/faculty/cass/graphics/text/www/


## psDefs {lead~2}
The usage comments use the notation of the operator summary
in the PostScript Language reference manual.

## psDefs#item:"/_d { bind def } bind def" {lead}
name proc  *_d*  -
Note that this cannot be bound to /d, because when embedding a Type3 font
we may want to define a "d" glyph using "/d{...} d" which would locally
overwrite the definition.

## psDefs#item:"/m { moveto } _d" {lead}
x y  *m*  -

## psDefs#item:"/l { lineto } _d" {lead}
x y  *l*  -

## psDefs#item:"/r { rlineto } _d" {lead}
x y  *r*  -

## psDefs#item:"/c { curveto } _d" {lead}
x1 y1 x2 y2 x y *c*  -

## psDefs#item:"/cl { closepath } _d" {lead}
*cl*  -

## psDefs#item:"/ce { closepath eofill } _d" {lead}
*ce*  -

## psDefs#item:"""/box { m 1 index 0 r 0 exch r neg 0 r cl } _d""" {lead}
w h x y  *box*  -

## psDefs#item:"""/clipbox { box clip newpath } _d""" {lead}
w h x y  *clipbox*  -

## psDefs#item:"/sc { setcachedevice } _d" {lead}
wx wy llx lly urx ury  *setcachedevice*  -
