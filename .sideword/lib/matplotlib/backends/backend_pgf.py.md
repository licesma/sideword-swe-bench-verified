---
style: numpy
---

## __getattr__#decorator:_api.caching_module_getattr {lead}
Note: When formatting floating point values, it is important to use the
%f/{:f} format rather than %s/{} to avoid triggering scientific notation,
which is not recognized by TeX.

## get_fontspec {doc}
Build fontspec preamble from rc.

## get_preamble {doc}
Get LaTeX preamble from rc.

## _get_preamble {doc}
Prepare a LaTeX preamble based on the rcParams configuration.

## _get_preamble#assign:preamble/item:r"\def\mathdefault#1{#1}" {lead}
Remove Matplotlib's custom command \mathdefault.  (Not using
\mathnormal instead since this looks odd with Computer Modern.)

## _get_preamble#assign:preamble/item:r"\everymath=\expandafter{\the\everymath\displaystyle}" {lead}
Use displaystyle for all math.

## _get_preamble#assign:preamble/item:mpl.rcParams["pgf.preamble"] {lead}
Allow pgf.preamble to override the above definitions.

## _get_preamble#if:mpl.rcParams["pgf.texsystem"] != "pdflatex"/if:mpl.rcParams["pgf.rcfonts"]/for:family, command in zip(families, commands)/assign:path {lead}
1) Forward slashes also work on Windows, so don't mess with
backslashes.  2) The dirname needs to include a separator.

## _get_preamble#call:preamble.append/arg:mpl.texmanager._usepackage_if_not_loaded( "underscore", option="strings")/arg:"underscore" {trail}
Documented as "must come last".

## latex_pt_to_in {lead}
It's better to use only one unit for all coordinates, since the
arithmetic in latex seems to produce inaccurate conversions.

## _tex_escape {doc}

    Do some necessary and/or useful substitutions for texts to be included in
    LaTeX documents.
    

## _writeln#call:fh.write~1 {lead}
Ending lines with a % prevents TeX from inserting spurious spaces
(https://tex.stackexchange.com/questions/7453).

## _escape_and_apply_props {doc}

    Generate a TeX string that renders string *s* with font properties *prop*,
    also applying any required escapes to *s*.
    

## _escape_and_apply_props#return {lead}
It should normally be enough to set the catcode of % to 12 ("normal
character"); this works on TeXLive 2021 but not on 2018, so we just
make it active too.

## _metadata_to_str {doc}
Convert metadata key/value to a form that hyperref accepts.

## make_pdf_to_png_converter {doc}
Return a function that converts a pdf file to a png file.

## LatexManager {doc}

    The LatexManager opens an instance of the LaTeX application for
    determining the metrics of text elements. The LaTeX environment can be
    modified by setting fonts and/or a custom preamble in `.rcParams`.
    

## LatexManager._build_latex_header#assign:latex_header/item:rf"% !TeX program = {mpl.rcParams['pgf.texsystem']}" {lead}
Include TeX program name as a comment for cache invalidation.
TeX does not allow this to be the first line.

## LatexManager._build_latex_header#assign:latex_header/item:r"\usepackage{graphicx}" {lead}
Test whether \includegraphics supports interpolate option.

## LatexManager._get_cached_or_new {doc}

        Return the previous LatexManager if the header and tex system did not
        change, or a new instance otherwise.
        

## LatexManager._get_cached_or_new_impl {trail}
Helper for _get_cached_or_new.

## LatexManager._tmpdir {lead}
create a tmp directory for running latex, register it for deletion

## LatexManager.__init__#try {lead}
test the LaTeX setup to ensure a clean startup of the subprocess

## LatexManager.__init__#assign:self.latex {trail}
Will be set up on first use.

## LatexManager.__init__#assign:self._get_box_metrics {lead}
Per-instance cache.

## LatexManager._setup_latex_process#assign:self.latex {lead}
Open LaTeX process for real work; register it for deletion.  On
Windows, we must ensure that the subprocess has quit before being
able to delete the tmpdir in which it runs; in order to do so, we
must first `kill()` it, and then `communicate()` with it.

## LatexManager._setup_latex_process#call:self._stdin_writeln {lead}
write header with 'pgf_backend_query_start' token

## LatexManager._setup_latex_process#if:expect_reply {trail}
read until 'pgf_backend_query_start' token appears

## LatexManager.get_width_height_descent {doc}

        Get the width, total height, and descent (in TeX points) for a text
        typeset by the current LaTeX environment.
        

## LatexManager._get_box_metrics {doc}

        Get the width, total height and descent (in TeX points) for a TeX
        command's output in the current LaTeX environment.
        

## LatexManager._get_box_metrics#call:self._stdin_writeln {lead~1}
This method gets wrapped in __init__ for per-instance caching.

## LatexManager._get_box_metrics#call:self._stdin_writeln {lead~2}
Send textbox to TeX & request metrics typeout.

## LatexManager._get_box_metrics#call:self._stdin_writeln/arg:r"{\catcode`\^=\active\catcode`\%%=\active\sbox0{%s}" r"\typeout{\the\wd0,\the\ht0,\the\dp0}}" % tex {lead}
\sbox doesn't handle catcode assignments inside its argument,
so repeat the assignment of the catcode of "^" and "%" outside.

## LatexManager._get_box_metrics#try~1/except:LatexError/raise:ValueError {lead}
Here and below, use '{}' instead of {!r} to avoid doubling all
backslashes.

## LatexManager._get_box_metrics#try~2/assign:width, height, offset {lead}
Parse metrics from the answer string.  Last line is prompt, and
next-to-last-line is blank line from \typeout.

## LatexManager._get_box_metrics#return {lead}
The height returned from LaTeX goes from base to top;
the height Matplotlib expects goes from bottom to top.

## _get_image_inclusion_command#call:man._stdin_writeln/arg:r"\includegraphics[interpolate=true]{%s}" % cbook._get_data_path("images/matplotlib.png").as_posix() {lead}
Don't mess with backslashes on Windows.

## _get_image_inclusion_command#try/except:LatexError/call:LatexManager._get_cached_or_new_impl.cache_clear {lead}
Discard the broken manager.

## RendererPgf.__init__ {doc}

        Create a new PGF renderer that translates any drawing instruction
        into text commands to be interpreted in a latex pgfpicture environment.

        Attributes
        ----------
        figure : `matplotlib.figure.Figure`
            Matplotlib figure to initialize height, width and dpi from.
        fh : file-like
            File handle for the output of the drawing commands.
        

## RendererPgf.draw_markers#param:rgbFace {post}
docstring inherited

## RendererPgf.draw_markers#assign:f {lead}
convert from display units to in

## RendererPgf.draw_markers#call:self._print_pgf_clip {lead}
set style and clip

## RendererPgf.draw_markers#assign:bl, tr {lead}
build marker definition

## RendererPgf.draw_markers#assign:maxcoord {trail}
Max dimensions in LaTeX.

## RendererPgf.draw_markers#for:point, code in path.iter_segments(trans, simplify=False, clip=clip) {lead}
draw marker for each vertex

## RendererPgf.draw_path#call:_writeln~1 {lead}
docstring inherited

## RendererPgf.draw_path#call:self._print_pgf_clip {lead}
draw the path

## RendererPgf.draw_path#if:gc.get_hatch() {lead}
if present, draw pattern on top

## RendererPgf.draw_path#if:gc.get_hatch()/call:self._print_pgf_clip {lead}
combine clip and path for clipping

## RendererPgf.draw_path#if:gc.get_hatch()/call:_writeln~3 {lead}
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

## RendererPgf._print_pgf_path#assign:maxcoord {trail}
Max dimensions in LaTeX.

## RendererPgf._print_pgf_path#for:points, code in path.iter_segments(transform, clip=clip) {lead}
build path

## RendererPgf._print_pgf_path#assign:sketch_params {lead}
apply pgf decorators

## RendererPgf._print_pgf_path#if:sketch_params is not None/assign:scale, length, randomness {lead}
Only "length" directly maps to "segment length" in PGF's API.
PGF uses "amplitude" to pass the combined deviation in both x-
and y-direction, while matplotlib only varies the length of the
wiggle along the line ("randomness" and "length" parameters)
and has a separate "scale" argument for the amplitude.
-> Use "randomness" as PRNG seed to allow the user to force the
same shape on multiple sketched lines

## RendererPgf._print_pgf_path#if:sketch_params is not None/if:scale is not None/assign:length {lead}
make matplotlib and PGF rendering visually similar

## RendererPgf._print_pgf_path#if:sketch_params is not None/if:scale is not None/call:_writeln~1 {lead}
PGF guarantees that repeated loading is a no-op

## RendererPgf.option_scale_image#return {lead}
docstring inherited

## RendererPgf.option_image_nocomposite#return {lead}
docstring inherited

## RendererPgf.draw_image#param:self {post}
docstring inherited

## RendererPgf.draw_image#assign:path {lead}
save the images to png files

## RendererPgf.draw_image#call:_writeln~1 {lead}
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

## RendererPgf.draw_text#if:mtext and ( (angle == 0 or mtext.get_rotation_mode() == "anchor") and mtext.get_verticalalignment() != "center_baseline")/else/call:text_args.append {lead}
if not, use the text layout provided by Matplotlib.

## RendererPgf.get_text_width_height_descent#assign:w, h, d {lead}
docstring inherited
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

## FigureCanvasPgf._print_pgf_to_fh#assign:header_info_preamble~1 {lead}
append the preamble used by the backend as a comment for debugging

## FigureCanvasPgf._print_pgf_to_fh#assign:w, h {lead}
get figure size in inch

## FigureCanvasPgf._print_pgf_to_fh#call:fh.write~1 {lead}
create pgfpicture environment and write the pgf code

## FigureCanvasPgf._print_pgf_to_fh#call:_writeln~6 {lead}
end the pgfpicture environment

## FigureCanvasPgf.print_pgf {doc}

        Output pgf macros for drawing the figure so it can be included and
        rendered in latex documents.
        

## FigureCanvasPgf.print_pdf {doc}
Use LaTeX to compile a pgf generated figure to pdf.

## FigureCanvasPgf.print_pdf#with:TemporaryDirectory() {lead}
print figure to pgf and compile it with latex

## FigureCanvasPgf.print_pdf#with:TemporaryDirectory()/with:(tmppath / "figure.pdf").open("rb") as orig, cbook.open_file_cm(fname_or_fh, "wb")/call:shutil.copyfileobj/arg:orig {trail}
copy file contents to target

## FigureCanvasPgf.print_png {doc}
Use LaTeX to compile a pgf figure to pdf and convert it to png.

## FigureCanvasPgf.print_png#with:TemporaryDirectory()/with:png_path.open("rb") as orig, cbook.open_file_cm(fname_or_fh, "wb")/call:shutil.copyfileobj/arg:orig {trail}
copy file contents to target

## PdfPages.__init__ {doc}

        Create a new PdfPages object.

        Parameters
        ----------
        filename : str or path-like
            Plots using `PdfPages.savefig` will be written to a file at this
            location. Any older file with the same name is overwritten.

        keep_empty : bool, default: True
            If set to False, then empty pdf files will be deleted automatically
            when closed.

        metadata : dict, optional
            Information dictionary object (see PDF reference section 10.2.1
            'Document Information Dictionary'), e.g.:
            ``{'Creator': 'My software', 'Author': 'Me', 'Title': 'Awesome'}``.

            The standard keys are 'Title', 'Author', 'Subject', 'Keywords',
            'Creator', 'Producer', 'CreationDate', 'ModDate', and
            'Trapped'. Values have been predefined for 'Creator', 'Producer'
            and 'CreationDate'. They can be removed by setting them to `None`.

            Note that some versions of LaTeX engines may ignore the 'Producer'
            key and set it to themselves.
        

## PdfPages.close {doc}

        Finalize this object, running LaTeX in a temporary directory
        and moving the final pdf file to *filename*.
        

## PdfPages.savefig {doc}

        Save a `.Figure` to this file as a new page.

        Any other keyword arguments are passed to `~.Figure.savefig`.

        Parameters
        ----------
        figure : `.Figure` or int, default: the active figure
            The figure, or index of the figure, that is saved to the file.
        

## PdfPages.savefig#with:cbook._setattr_cm(figure, canvas=FigureCanvasPgf(figure))/if:self._n_figures == 0/else/call:self._file.write {lead}
\pdfpagewidth and \pdfpageheight exist on pdftex, xetex, and
luatex<0.85; they were renamed to \pagewidth and \pageheight
on luatex>=0.85.

## PdfPages.get_pagecount {doc}
Return the current number of pages in the multipage pdf file.
