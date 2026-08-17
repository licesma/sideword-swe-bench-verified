---
style: plain
---

## <module> {doc}

A PostScript backend, which can produce both PostScript .ps and .eps.


## PsBackendHelper.gs_exe {doc}

        executable name of ghostscript.
        

## PsBackendHelper.gs_version {doc}

        version of ghostscript.
        

## PsBackendHelper.gs_version#try~2/except:ValueError/assign:gs_version {lead}
if something went wrong parsing return null version number

## PsBackendHelper.supports_ps2write {doc}

        True if the installed ghostscript supports ps2write device.
        

## quote_ps_string {doc}
Quote dangerous characters of S for use in a PostScript string constant.

## _move_path_to_path_or_stream {doc}

    Move the contents of file at *src* to path-or-filelike *dst*.

    If *dst* is a path, the metadata of *src* are *not* copied.
    

## RendererPS {doc}

    The renderer handles all the drawing primitives using a graphics
    context instance that controls the colors/styles.
    

## RendererPS.__init__#call:RendererBase.__init__ {lead}
Although postscript itself is dpi independent, we need to inform the
image code about a requested dpi to generate high resolution images
and them scale them before embedding them.

## RendererPS.color {lead}
current renderer state (None=uninitialised)

## RendererPS.track_characters {doc}
Keeps track of which characters are required from each font.

## RendererPS.get_image_magnification {doc}

        Get the factor by which to magnify images passed to draw_image.
        Allows a backend to have images at a different resolution to other
        artists.
        

## RendererPS.draw_image#param:self {post}
docstring inherited

## RendererPS.draw_image#assign:data/item:::-1 {trail}
Vertically flipped rgb values.

## RendererPS.draw_image#assign:hexlines {lead}
data.tobytes().hex() has no spaces, so can be linewrapped by relying
on textwrap.fill breaking long words.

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

## RendererPS.draw_tex#param:self {post}
docstring inherited

## RendererPS.draw_tex#assign:corr {trail}
w/2*(fontsize-10)/10

## RendererPS.draw_tex#if:rcParams['text.latex.preview']/assign:pos {lead}
use baseline alignment!

## RendererPS.draw_tex#if:rcParams['text.latex.preview']/else/assign:pos {lead}
Stick to the bottom alignment, but this may give incorrect
baseline some times.

## RendererPS.draw_text#param:self {post}
docstring inherited

## RendererPS.draw_text#assign:write {lead}
local to avoid repeated attribute lookups

## RendererPS.draw_text#if:_is_transparent(gc.get_rgb())/return {trail}
Special handling for fully transparent.

## RendererPS.new_gc#return {lead}
docstring inherited

## RendererPS.draw_mathtext {doc}
Draw the math text using matplotlib.mathtext.

## RendererPS._draw_ps {doc}

        Emit the PostScript snippet 'ps' with all the attributes from 'gc'
        applied.  'ps' must consist of PostScript commands to construct a path.

        The fill and/or stroke kwargs can be set to False if the
        'ps' string already includes filling and/or stroking, in
        which case _draw_ps is just supplying properties and
        clipping.
        

## RendererPS._draw_ps#assign:write {lead}
local variable eliminates all repeated attribute lookups

## RendererPS._draw_ps#call:write~2 {lead}
Jochen, is the strip necessary? - this could be a honking big string

## _is_transparent#if:rgb_or_rgba is None/return {trail}
Consistent with rgbFace semantics.

## _is_transparent#if:rgb_or_rgba is None/else {trail}
len() == 3.

## FigureCanvasPS._print_ps#call:self.figure.set_dpi/arg:72 {trail}
Override the dpi kwarg

## FigureCanvasPS._print_figure {doc}

        Render the figure to hardcopy.  Set the figure patch face and
        edge colors.  This is useful because some of the GUIs have a
        gray figure face color background and you'll probably want to
        override this on hardcopy

        If outfile is a string, it is interpreted as a file name.
        If the extension matches .ep* write encapsulated postscript,
        otherwise write a stand-alone PostScript file.

        If outfile is a file object, a stand-alone PostScript file is
        written into this file object.

        metadata must be a dictionary. Currently, only the value for
        the key 'Creator' is used.
        

## FigureCanvasPS._print_figure#assign:width, height {lead}
find the appropriate papertype

## FigureCanvasPS._print_figure#if:rcParams['ps.usedistiller'] and not papertype == 'auto'/if:width > paperWidth or height > paperHeight {lead}
distillers will improperly clip eps files if the pagesize is
too small

## FigureCanvasPS._print_figure#assign:xo {lead}
center the figure on the paper

## FigureCanvasPS._print_figure#assign:origfacecolor {lead}
generate PostScript code for the figure and store it in a string

## FigureCanvasPS._print_figure#assign:ps_renderer {lead}
mixed mode rendering

## FigureCanvasPS._print_figure#if:dryrun~2 {trail}
return immediately if dryrun (tightbbox=True)

## FigureCanvasPS._print_figure#if:metadata is not None and 'Creator' in metadata {lead}
check for custom metadata

## FigureCanvasPS._print_figure.print_figure_impl#if:isEPSF {lead}
write the PostScript headers

## FigureCanvasPS._print_figure.print_figure_impl#assign:source_date_epoch {lead}
get source date from SOURCE_DATE_EPOCH, if set
See https://reproducible-builds.org/specs/source-date-epoch/

## FigureCanvasPS._print_figure.print_figure_impl#if:not rcParams['ps.useafm']~2/for:font_filename, chars in ps_renderer.used_characters.values()/if:len(chars)/if:len(glyph_ids) > 255 {lead}
Can not use more than 255 characters from a
single font for Type 3

## FigureCanvasPS._print_figure.print_figure_impl#if:not rcParams['ps.useafm']~2/for:font_filename, chars in ps_renderer.used_characters.values()/if:len(chars)/if:is_opentype_cff_font(font_filename) {lead}
The ttf to ps (subsetting) support doesn't work for
OpenType fonts that are Postscript inside (like the
STIX fonts).  This will simply turn that off to avoid
errors.

## FigureCanvasPS._print_figure.print_figure_impl#assign:content {lead}
write the figure

## FigureCanvasPS._print_figure.print_figure_impl#call:print~11 {lead}
write the trailer

## FigureCanvasPS._print_figure#if:rcParams['ps.usedistiller']/with:TemporaryDirectory() {lead}
We are going to use an external program to process the output.
Write to a temporary file.

## FigureCanvasPS._print_figure#if:rcParams['ps.usedistiller']/else/if:passed_in_file_object {lead}
Write directly to outfile.

## FigureCanvasPS._print_figure#if:rcParams['ps.usedistiller']/else/if:passed_in_file_object/if:not requires_unicode/assign:fh.close {lead}
Prevent the TextIOWrapper from closing the underlying
file.

## FigureCanvasPS._print_figure_tex {doc}

        If text.usetex is True in rc, a temporary pair of tex/eps files
        are created to allow tex to manage the text layout via the PSFrags
        package. These files are processed to yield the final ps or eps file.

        metadata must be a dictionary. Currently, only the value for
        the key 'Creator' is used.
        

## FigureCanvasPS._print_figure_tex#assign:self.figure.dpi {trail}
ignore the dpi kwarg

## FigureCanvasPS._print_figure_tex#assign:origfacecolor {lead}
generate PostScript code for the figure and store it in a string

## FigureCanvasPS._print_figure_tex#assign:ps_renderer {lead}
mixed mode rendering

## FigureCanvasPS._print_figure_tex#if:dryrun~2 {trail}
return immediately if dryrun (tightbbox=True)

## FigureCanvasPS._print_figure_tex#if:metadata is not None and 'Creator' in metadata {lead}
check for custom metadata

## FigureCanvasPS._print_figure_tex#with:TemporaryDirectory() {lead}
write to a temp file, we'll move it to outfile when done

## FigureCanvasPS._print_figure_tex#with:TemporaryDirectory()/with:open(tmpfile, 'w', encoding='latin-1')/call:print~1 {lead}
write the Encapsulated PostScript headers

## FigureCanvasPS._print_figure_tex#with:TemporaryDirectory()/with:open(tmpfile, 'w', encoding='latin-1')/assign:source_date_epoch {lead}
get source date from SOURCE_DATE_EPOCH, if set
See https://reproducible-builds.org/specs/source-date-epoch/

## FigureCanvasPS._print_figure_tex#with:TemporaryDirectory()/with:open(tmpfile, 'w', encoding='latin-1')/call:print~7 {lead}
write the figure

## FigureCanvasPS._print_figure_tex#with:TemporaryDirectory()/with:open(tmpfile, 'w', encoding='latin-1')/call:print~8 {lead}
write the trailer

## FigureCanvasPS._print_figure_tex#with:TemporaryDirectory()/if:isLandscape {trail}
now we are ready to rotate

## FigureCanvasPS._print_figure_tex#with:TemporaryDirectory()/if:isEPSF {lead}
set the paper size to the figure size if isEPSF. The
resulting ps file has the given size with correct bounding
box so that there is no need to call 'pstoeps'

## convert_psfrags {doc}

    When we want to use the LaTeX backend with postscript, we write PSFrag tags
    to a temporary postscript file, each one marking a position for LaTeX to
    render some text. convert_psfrags generates a LaTeX document containing the
    commands to convert those tags to text. LaTeX/dvips produces the postscript
    file that includes the actual text.
    

## convert_psfrags#assign:latexfile~2 {lead}
Replace \\ for / so latex does not think there is a function call

## convert_psfrags#assign:latexfile~3 {lead}
Replace ~ so Latex does not think it is line break

## convert_psfrags#with:open(tmpfile) {lead}
check if the dvips created a ps in landscape paper.  Somehow,
above latex+dvips results in a ps file in a landscape mode for a
certain figure sizes (e.g., 8.3in,5.8in which is a5). And the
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
For some versions of gs, above steps result in an ps file where the
original bbox is no more correct. Do not adjust bbox for now.

## xpdf_distill {doc}

    Use ghostscript's ps2pdf and xpdf's/poppler's pdftops to distill a file.
    This yields smaller files without illegal encapsulated postscript
    operators. This distiller is preferred, generating high-level postscript
    output that treats text as text.
    

## xpdf_distill#call:cbook._check_and_log_subprocess~1 {lead}
Pass options as `-foo#bar` instead of `-foo=bar` to keep Windows happy
(https://www.ghostscript.com/doc/9.22/Use.htm#MS_Windows).

## get_bbox_header {doc}

    return a postscript header string for the given bbox lbrt=(l, b, r, t).
    Optionally, return rotate command.
    

## get_bbox#decorator:cbook.deprecated {lead}
get_bbox is deprecated. I don't see any reason to use ghostscript to
find the bounding box, as the required bounding box is alread known.

## get_bbox {doc}

    Use ghostscript's bbox device to find the center of the bounding box.
    Return an appropriately sized bbox centered around that point. A bit of a
    hack.
    

## get_bbox#if:bbox is None {lead}
this is a hack to deal with the fact that ghostscript does not return the
intended bbox, but a tight bbox. For now, we just center the ink in the
intended bbox. This is not ideal, users may intend the ink to not be
centered.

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
http://www.adobe.com/products/postscript/pdfs/PLRM.pdf
http://www.mactech.com/articles/mactech/Vol.09/09.04/PostscriptTutorial/
http://www.math.ubc.ca/people/faculty/cass/graphics/text/www/


## psDefs {lead~2}
The usage comments use the notation of the operator summary
in the PostScript Language reference manual.

## psDefs#item:"/m { moveto } bind def" {lead}
x y  *m*  -

## psDefs#item:"/l { lineto } bind def" {lead}
x y  *l*  -

## psDefs#item:"/r { rlineto } bind def" {lead}
x y  *r*  -

## psDefs#item:"/c { curveto } bind def" {lead}
x1 y1 x2 y2 x y *c*  -

## psDefs#item:"/cl { closepath } bind def" {lead}
*closepath*  -

## psDefs#item:"""/box { m 1 index 0 r 0 exch r neg 0 r cl } bind def""" {lead}
w h x y  *box*  -

## psDefs#item:"""/clipbox { box clip newpath } bind def""" {lead}
w h x y  *clipbox*  -
