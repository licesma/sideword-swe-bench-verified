---
style: plain
---

## <module>#import:jinja2 {trail}
Sphinx dependency.

## _option_boolean {lead}
-----------------------------------------------------------------------------
Registration hook
-----------------------------------------------------------------------------

## _option_boolean#if:not arg or not arg.strip()/return {lead}
no argument given, assume used as a flag

## mark_plot_labels {doc}

    To make plots referenceable, we need to move the reference from the
    "htmlonly" (or "latexonly") node to the actual figure node itself.
    

## PlotDirective {doc}
The ``.. plot::`` directive, as documented in the module's docstring.

## PlotDirective.run {doc}
Run the plot directive.

## contains_doctest {lead}
-----------------------------------------------------------------------------
Doctest handling
-----------------------------------------------------------------------------

## contains_doctest#try/call:compile {lead}
check if it's valid Python as-is

## unescape_doctest {doc}

    Extract code from a piece of text, which contains either Python code
    or doctests.
    

## split_code_at_show {doc}
Split code at plt.show().

## _split_code_at_show {doc}
Split code at plt.show().

## TEMPLATE {lead}
-----------------------------------------------------------------------------
Template
-----------------------------------------------------------------------------

## plot_context {lead}
the context of the plot for all directives specified with the
:context: option

## out_of_date {doc}

    Return whether *derived* is out-of-date relative to *original* or any of
    the RST files included in it using the RST include directive (*includes*).
    *derived* and *original* are full paths, and *includes* is optionally a
    list of full paths which may have been included in the *original*.
    

## run_code {doc}

    Import a Python module from a path, and run the function given by
    name, if function_name is not None.
    

## _run_code {doc}

    Import a Python module from a path, and run the function given by
    name, if function_name is not None.
    

## _run_code#assign:pwd {lead}
Change the working directory to the directory of the example, so
it can get at its data files, if any.  Add its path to sys.path
so it can import any helper modules sitting beside it.

## _run_code#with:cbook._setattr_cm( sys, argv=[code_path], path=[os.getcwd(), *sys.path]), contextlib.redirect_stdout(StringIO())/try/with:cbook._setattr_cm(FigureManagerBase, show=lambda self: None) {lead}
Patch out non-interactive show() to avoid triggering a warning.

## render_figures {doc}

    Run a pyplot script and save the images in *output_dir*.

    Save the images under *output_dir* with file names derived from
    *output_base*
    

## render_figures#assign:is_doctest, code_pieces {lead}
Try to determine if all images already exist

## render_figures#assign:all_exists~1 {lead}
Look for single-figure output files first

## render_figures#assign:results~1 {lead}
Then look for multi-figure output files

## render_figures#for:i, code_piece in enumerate(code_pieces)~1/for:j in itertools.count()/if:not all_exists {lead}
assume that if we have one, we have them all

## render_figures#assign:results~2 {lead}
We didn't find the files, so build them

## run#if:'class' in options/assign:options['class'] {lead}
classes are parsed into a list of string, and output by simply
printing the list, abusing the fact that RST guarantees to strip
non-conforming characters

## run#if:len(arguments)/assign:caption {lead}
If there is content, it will be passed as a caption.

## run#if:len(arguments)/if:"caption" in options {lead}
Enforce unambiguous use of captions.

## run#if:len(arguments)/if:"caption" in options/assign:caption {lead}
Use caption option

## run#if:len(arguments)/if:len(arguments) == 2 {lead}
If the optional function name is provided, use it

## run#assign:output_base {lead}
ensure that LaTeX includegraphics doesn't choke in foo.bar.pdf filenames

## run#assign:is_doctest {lead}
is it in doctest format?

## run#assign:source_rel_name {lead}
determine output directory name fragment

## run#assign:build_dir~1 {lead}
build_dir: where to place output files (temporarily)

## run#assign:build_dir~2 {lead}
get rid of .. in paths, also changes pathsep
see note in Python docs for warning about symbolic links on Windows.
need to compare source and dest paths at end

## run#assign:dest_dir {lead}
output_dir: final location in the builder's directory

## run#assign:dest_dir_link {lead}
how to link to files from the RST file

## run#try~1/except:ValueError/assign:build_dir_link {lead}
on Windows, relpath raises ValueError when path and start are on
different mounts/drives

## run#try~2 {lead}
get list of included rst files so that the output is updated when any
plots in the included files change. These attributes are modified by the
include directive (see the docutils.parsers.rst.directives.misc module).

## run#try~2/except:AttributeError/assign:possible_sources {lead}
the document.include_log attribute only exists in docutils >=0.17,
before that we need to inspect the state machine

## run#try~3 {lead}
remove the source file itself from the includes

## run#try~4 {lead}
make figures

## run#assign:caption {lead}
Properly indent the caption

## run#assign:total_lines {lead}
generate output restructuredtext

## run#for:j, (code_piece, images) in enumerate(results)/if:j == 0 and config.plot_html_show_source_link {lead}
Not-None src_link signals the need for a source link in the generated
html

## run#call:Path(dest_dir).mkdir {lead}
copy image files to builder's output directory, if necessary

## run#if:config.plot_html_show_source_link {lead}
copy script (if necessary)
