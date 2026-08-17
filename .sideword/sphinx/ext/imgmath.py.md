---
style: plain
---

## <module> {doc}
Render math in HTML via dvipng or dvisvgm.

## InvokeError {doc}
errors on invoking converters.

## read_svg_depth {doc}
Read the depth from comment at last line of SVG file
    

## read_svg_depth#with:open(filename, encoding="utf-8")/assign:matched {lead}
Only last line is checked

## write_svg_depth {doc}
Write the depth to SVG file as a comment at end of file
    

## generate_latex_macro {doc}
Generate LaTeX macro.

## generate_latex_macro#assign:variables/key:tightpage {lead}
the dvips option is important when imgmath_latex in ["xelatex", "tectonic"],
it has no impact when imgmath_latex="latex"

## ensure_tempdir {doc}
Create temporary directory.

    use only one tempdir per build -- the use of a directory is cleaner
    than using temporary files, since we can clean up everything at once
    just removing the whole directory (see cleanup_tempdir)
    

## compile_math {doc}
Compile LaTeX macros for math to DVI.

## compile_math#assign:command {lead}
build latex command; old versions of latex don't have the
--output-directory option, so we have to manually chdir to the
temp dir to run it.

## compile_math#call:command.extend {lead}
add custom args from the config file

## convert_dvi_to_image {doc}
Convert DVI file to specific image format.

## convert_dvi_to_png {doc}
Convert DVI file to PNG image.

## convert_dvi_to_svg {doc}
Convert DVI file to SVG image.

## convert_dvi_to_svg#if:builder.config.imgmath_use_preview/for:line in stderr.splitlines() {trail}
not stdout !

## convert_dvi_to_svg#if:builder.config.imgmath_use_preview/for:line in stderr.splitlines()/if:matched/assign:depth/arg:float(matched.group(1)) * 100 / 72.27 {trail}
assume 100ppi

## render_math {doc}
Render the LaTeX math expression *math* using latex and dvipng or
    dvisvgm.

    Return the image absolute filename and the "depth",
    that is, the distance of image bottom and baseline in pixels, if the
    option to use preview_latex is switched on.

    Error handling may seem strange, but follows a pattern: if LaTeX or dvipng
    (dvisvgm) aren't available, only a warning is generated (since that enables
    people on machines without these programs to at least build the rest of the
    docs successfully).  If the programs are there, however, they may not fail
    since that indicates a problem in the math source.
    

## render_math#if:hasattr(self.builder, '_imgmath_warned_latex') or hasattr(self.builder, '_imgmath_warned_image_translator') {lead}
if latex or dvipng (dvisvgm) has failed once, don't bother to try again

## render_math#try~1 {lead}
.tex -> .dvi

## render_math#try~2 {lead}
.dvi -> .png/.svg

## clean_up_files#if:app.builder.config.imgmath_embed/try {lead}
in embed mode, the images are still generated in the math output dir
to be shared across workers, but are not useful to the final document

## html_visit_math#if:rendered_path is None/call:self.body.append {lead}
something failed -- use text-only as a bad substitute

## html_visit_displaymath#if:rendered_path is None/call:self.body.append {lead}
something failed -- use text-only as a bad substitute
