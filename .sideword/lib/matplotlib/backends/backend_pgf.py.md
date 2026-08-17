---
style: numpy
---

## get_texcommand#decorator:cbook.deprecated {lead}
\##############################################################################

## get_texcommand {doc}
Get chosen TeX system from rc.

## get_fontspec {doc}
Build fontspec preamble from rc.

## get_fontspec#if:texcommand != "pdflatex" and rcParams["pgf.rcfonts"]/for:family, command in zip(families, commands)/assign:path {lead}
1) Forward slashes also work on Windows, so don't mess with
backslashes.  2) The dirname needs to include a separator.

## get_preamble {doc}
Get LaTeX preamble from rc.

## latex_pt_to_in {lead~1}
\##############################################################################

## latex_pt_to_in {lead~2}
This almost made me cry!!!
In the end, it's better to use only one unit for all coordinates, since the
arithmetic in latex seems to produce inaccurate conversions.

## NO_ESCAPE {lead}
\##############################################################################
helper functions

## common_texification {doc}

    Do some necessary and/or useful substitutions for texts to be included in
    LaTeX documents.
    

## common_texification#assign:text {lead}
Sometimes, matplotlib adds the unknown command \mathdefault.
Not using \mathnormal instead since this looks odd for the latex cm font.

## common_texification#assign:parts {lead}
split text into normaltext and inline math parts

## common_texification#for:i, s in enumerate(parts)/if:not i % 2/assign:s {lead}
textmode replacements

## common_texification#for:i, s in enumerate(parts)/if:not i % 2/else/assign:s {lead}
mathmode replacements

## writeln#call:fh.write~1 {lead}
every line of a file included with \\input must be terminated with %
if not, latex will create additional vertical spaces for some reason

## _font_properties_str#assign:commands {lead}
translate font properties to latex commands, return as string

## _font_properties_str#if:family in families/else/pass {trail}
print warning?

## make_pdf_to_png_converter {doc}
Returns a function that converts a pdf file to a png file.

## LatexManagerFactory.get_latex_manager#if:prev and prev.latex_header == latex_header and prev.texcommand == texcommand {lead}
Check if the previous instance of LatexManager can be reused.

## LatexManager {doc}

    The LatexManager opens an instance of the LaTeX application for
    determining the metrics of text elements. The LaTeX environment can be
    modified by setting fonts and/or a custom preamble in the rc parameters.
    

## LatexManager._build_latex_header#assign:latex_header {lead}
Create LaTeX header with some content, else LaTeX will load some math
fonts later when we don't expect the additional output on stdout.
TODO: is this sufficient?

## LatexManager._build_latex_header#assign:latex_header/item:r"% !TeX program = {}".format(rcParams["pgf.texsystem"]) {lead}
Include TeX program name as a comment for cache invalidation.
TeX does not allow this to be the first line.

## LatexManager._build_latex_header#assign:latex_header/item:r"text $math \mu$" {trail}
force latex to load fonts now

## LatexManager._get_cached_or_new {doc}

        Return the previous LatexManager if the header and tex system did not
        change, or a new instance otherwise.
        

## LatexManager._get_cached_or_new_impl {trail}
Helper for _get_cached_or_new.

## LatexManager._os_path {lead}
store references for __del__

## LatexManager.tmpdir {lead}
create a tmp directory for running latex, remember to cleanup

## LatexManager.texcommand {lead}
test the LaTeX setup to ensure a clean startup of the subprocess

## LatexManager.__init__#assign:latex {lead}
open LaTeX process for real work

## LatexManager.__init__#call:self._stdin_writeln {lead}
write header with 'pgf_backend_query_start' token

## LatexManager.__init__#call:self._expect {lead}
read all lines until our 'pgf_backend_query_start' token appears

## LatexManager.str_cache {lead}
cache for strings already processed

## LatexManager.get_width_height_descent {doc}

        Get the width, total height and descent for a text typeset by the
        current LaTeX environment.
        

## LatexManager.get_width_height_descent#assign:prop_cmds {lead}
apply font properties and define textbox

## LatexManager.get_width_height_descent#if:textbox in self.str_cache {lead}
check cache

## LatexManager.get_width_height_descent#call:self._stdin_writeln~1 {lead}
send textbox to LaTeX and wait for prompt

## LatexManager.get_width_height_descent#call:self._stdin_writeln~2 {lead}
typeout width, height and text offset of the last textbox

## LatexManager.get_width_height_descent#try~2 {lead}
read answer from latex and advance to the next prompt

## LatexManager.get_width_height_descent#try~3 {lead}
parse metrics from the answer string

## LatexManager.get_width_height_descent#assign:self.str_cache[textbox] {lead}
the height returned from LaTeX goes from base to top.
the height matplotlib expects goes from bottom to top.

## RendererPgf.__init__ {doc}

        Creates a new PGF renderer that translates any drawing instruction
        into text commands to be interpreted in a latex pgfpicture environment.

        Attributes
        ----------
        figure : `matplotlib.figure.Figure`
            Matplotlib figure to initialize height, width and dpi from.
        fh : file-like
            File handle for the output of the drawing commands.
        

## RendererPgf.latexManager {lead}
get LatexManager instance

## RendererPgf.__init__#if:dummy/assign:nop {lead}
dummy==True deactivate all methods

## RendererPgf.__init__#if:dummy/else/if:not hasattr(fh, 'name') or not os.path.exists(fh.name) {lead}
if fh does not belong to a filename, deactivate draw_image

## RendererPgf.draw_markers#param:rgbFace {post}
docstring inherited

## RendererPgf.draw_markers#assign:f {lead}
convert from display units to in

## RendererPgf.draw_markers#call:self._print_pgf_clip {lead}
set style and clip

## RendererPgf.draw_markers#assign:bl, tr {lead}
build marker definition

## RendererPgf.draw_markers#for:point, code in path.iter_segments(trans, simplify=False) {lead}
draw marker for each vertex

## RendererPgf.draw_path#call:writeln~1 {lead}
docstring inherited

## RendererPgf.draw_path#call:self._print_pgf_clip {lead}
draw the path

## RendererPgf.draw_path#if:gc.get_hatch() {lead}
if present, draw pattern on top

## RendererPgf.draw_path#if:gc.get_hatch()/call:self._print_pgf_clip {lead}
combine clip and path for clipping

## RendererPgf.draw_path#if:gc.get_hatch()/call:writeln~3 {lead}
build pattern definition

## RendererPgf.draw_path#if:gc.get_hatch()/assign:f {lead}
repeat pattern, filling the bounding rect of the path

## RendererPgf._print_pgf_clip#assign:bbox {lead}
check for clip box

## RendererPgf._print_pgf_clip#assign:clippath, clippath_trans {lead}
check for clip path

## RendererPgf._print_pgf_path_styles#assign:capstyles {lead}
cap style

## RendererPgf._print_pgf_path_styles#assign:joinstyles {lead}
join style

## RendererPgf._print_pgf_path_styles#assign:has_fill {lead}
filling

## RendererPgf._print_pgf_path_styles#assign:lw {lead}
linewidth and color

## RendererPgf._print_pgf_path_styles#assign:dash_offset, dash_list {lead}
line style

## RendererPgf._print_pgf_path#assign:bbox {lead}
check for clip box / ignore clip for filled paths

## RendererPgf._print_pgf_path#for:points, code in path.iter_segments(transform, clip=clip) {lead}
build path

## RendererPgf.option_scale_image#return {lead}
docstring inherited

## RendererPgf.option_image_nocomposite#return {lead}
docstring inherited

## RendererPgf.draw_image#param:self {post}
docstring inherited

## RendererPgf.draw_image#assign:path {lead}
save the images to png files

## RendererPgf.draw_image#call:writeln~1 {lead}
reference the image in the pgf picture

## RendererPgf.draw_image#assign:f {trail}
from display coords to inch

## RendererPgf.draw_image#if:transform is None/else/assign:w {trail}
scale is already included in the transform

## RendererPgf.draw_image#assign:interp/arg:transform is None {trail}
interpolation in PDF reader

## RendererPgf.draw_tex#call:self.draw_text {lead}
docstring inherited

## RendererPgf.draw_text#param:self {post}
docstring inherited

## RendererPgf.draw_text#assign:s~1 {lead}
prepare string for tex

## RendererPgf.draw_text#if:mtext and ( (angle == 0 or mtext.get_rotation_mode() == "anchor") and mtext.get_verticalalignment() != "center_baseline")/assign:pos {lead}
if text anchoring can be supported, get the original coordinates
and add alignment information

## RendererPgf.draw_text#if:mtext and ( (angle == 0 or mtext.get_rotation_mode() == "anchor") and mtext.get_verticalalignment() != "center_baseline")/else/call:text_args.append~1 {lead}
if not, use the text layout provided by matplotlib

## RendererPgf.get_text_width_height_descent#param:self {post}
docstring inherited

## RendererPgf.get_text_width_height_descent#assign:s {lead}
check if the math is supposed to be displaystyled

## RendererPgf.get_text_width_height_descent#assign:w, h, d {lead}
get text metrics in units of latex pt, convert to display units

## RendererPgf.get_text_width_height_descent#assign:f {lead}
TODO: this should be latex_pt_to_in instead of mpl_pt_to_in
but having a little bit more space around the text looks better,
plus the bounding box reported by LaTeX is VERY narrow

## RendererPgf.flipy#return {lead}
docstring inherited

## RendererPgf.get_canvas_width_height#return {lead}
docstring inherited

## RendererPgf.points_to_pixels#return {lead}
docstring inherited

## RendererPgf.new_gc#return {lead}
docstring inherited

## TmpDirCleaner {lead}
\#######################################################################

## FigureCanvasPgf._print_pgf_to_fh#assign:header_info_preamble~1 {lead}
append the preamble used by the backend as a comment for debugging

## FigureCanvasPgf._print_pgf_to_fh#assign:w, h {lead}
get figure size in inch

## FigureCanvasPgf._print_pgf_to_fh#call:fh.write~1 {lead}
create pgfpicture environment and write the pgf code

## FigureCanvasPgf._print_pgf_to_fh#call:writeln~6 {lead}
end the pgfpicture environment

## FigureCanvasPgf.print_pgf {doc}

        Output pgf commands for drawing the figure so it can be included and
        rendered in latex documents.
        

## FigureCanvasPgf._print_pdf_to_fh#try/assign:tmpdir {lead}
create temporary directory for compiling the figure

## FigureCanvasPgf._print_pdf_to_fh#try/call:self.print_pgf {lead}
print figure to pgf and compile it with latex

## FigureCanvasPgf._print_pdf_to_fh#try/with:open(fname_pdf, "rb") {lead}
copy file contents to target

## FigureCanvasPgf.print_pdf {doc}
Use LaTeX to compile a Pgf generated figure to PDF.

## FigureCanvasPgf._print_png_to_fh#try/assign:tmpdir {lead}
create temporary directory for pdf creation and png conversion

## FigureCanvasPgf._print_png_to_fh#try/call:self.print_pdf {lead}
create pdf and try to convert it to png

## FigureCanvasPgf._print_png_to_fh#try/with:open(fname_png, "rb") {lead}
copy file contents to target

## FigureCanvasPgf.print_png {doc}
Use LaTeX to compile a pgf figure to pdf and convert it to png.

## PdfPages.__init__ {doc}

        Create a new PdfPages object.

        Parameters
        ----------

        filename : str
            Plots using :meth:`PdfPages.savefig` will be written to a file at
            this location. Any older file with the same name is overwritten.
        keep_empty : bool, optional
            If set to False, then empty pdf files will be deleted automatically
            when closed.
        metadata : dictionary, optional
            Information dictionary object (see PDF reference section 10.2.1
            'Document Information Dictionary'), e.g.:
            `{'Creator': 'My software', 'Author': 'Me',
            'Title': 'Awesome fig'}`

            The standard keys are `'Title'`, `'Author'`, `'Subject'`,
            `'Keywords'`, `'Producer'`, `'Creator'` and `'Trapped'`.
            Values have been predefined for `'Creator'` and `'Producer'`.
            They can be removed by setting them to the empty string.
        

## PdfPages._tmpdir {lead}
create temporary directory for compiling the figure

## PdfPages.close {doc}

        Finalize this object, running LaTeX in a temporary directory
        and moving the final pdf file to `filename`.
        

## PdfPages._run_latex#call:shutil.copyfile {lead}
copy file contents to target

## PdfPages.savefig {doc}

        Saves a :class:`~matplotlib.figure.Figure` to this file as a new page.

        Any other keyword arguments are passed to
        :meth:`~matplotlib.figure.Figure.savefig`.

        Parameters
        ----------

        figure : :class:`~matplotlib.figure.Figure` or int, optional
            Specifies what figure is saved to file. If not specified, the
            active figure is saved. If a :class:`~matplotlib.figure.Figure`
            instance is provided, this figure is saved. If an int is specified,
            the figure instance to save is looked up by number.
        

## PdfPages.savefig#try/if:self._n_figures == 0/else/call:self._file.write {lead}
\pdfpagewidth and \pdfpageheight exist on pdftex, xetex, and
luatex<0.85; they were renamed to \pagewidth and \pageheight
on luatex>=0.85.

## PdfPages.get_pagecount {doc}

        Returns the current number of pages in the multipage pdf file.
        
