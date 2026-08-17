---
style: plain
---

## <module> {doc}

Support for embedded TeX expressions in Matplotlib.

Requirements:

* LaTeX.
* \*Agg backends: dvipng>=1.6.
* PS backend: PSfrag, dvips, and Ghostscript>=9.0.
* PDF and SVG backends: if LuaTeX is present, it will be used to speed up some
  post-processing steps, but note that it is not used to parse the TeX string
  itself (only LaTeX is supported).

To enable TeX rendering of all text in your Matplotlib figure, set
:rc:`text.usetex` to True.

TeX and dvipng/dvips processing results are cached
in ~/.matplotlib/tex.cache for reuse between sessions.

`TexManager.get_rgba` can also be used to directly obtain raster output as RGBA
NumPy arrays.


## _usepackage_if_not_loaded {doc}

    Output LaTeX code that loads a package (possibly with an option) if it
    hasn't been loaded yet.

    LaTeX cannot load twice a package with different options, so this helper
    can be used to protect against users loading arbitrary packages/options in
    their custom preamble.
    

## TexManager {doc}

    Convert strings to dvi files using TeX, caching the results to a directory.

    Repeated calls to this constructor always return the same instance.
    

## TexManager._font_preambles#key:monospace {lead}
Loading the type1ec package ensures that cm-super is installed, which
is necessary for Unicode computer modern.  (It also allows the use of
computer modern at arbitrary sizes, but that's just a side effect.)

## TexManager.__new__#decorator:functools.lru_cache {trail}
Always return the same instance.

## TexManager.get_font_config#assign:preambles {lead}
Add a hash of the latex preamble to fontconfig so that the
correct png is selected for strings rendered with same font and dpi
even if the latex preamble changes within the session

## TexManager._get_font_family_and_reduced {doc}
Return the font family name and whether the font is reduced.

## TexManager._get_font_preamble_and_command#assign:cmd {lead}
The following packages and commands need to be included in the latex
file's preamble:

## TexManager.get_basefile {doc}

        Return a filename based on a hash of the string, fontsize, and dpi.
        

## TexManager.get_font_preamble {doc}

        Return a string containing font configuration for the tex preamble.
        

## TexManager.get_custom_preamble {doc}
Return a string containing user additions to the tex preamble.

## TexManager._get_tex_source {doc}
Return the complete TeX source for processing a TeX string.

## TexManager.make_tex {doc}

        Generate a tex file to render the tex string at a specific font size.

        Return the file name.
        

## TexManager.make_dvi {doc}

        Generate a dvi file containing latex's layout of tex string.

        Return the file name.
        

## TexManager.make_dvi#if:not os.path.exists(dvifile)/assign:cwd {lead}
Generate the dvi in a temporary directory to avoid race
conditions e.g. if multiple processes try to process the same tex
string at the same time.  Having tmpdir be a subdirectory of the
final output dir ensures that they are on the same filesystem,
and thus replace() works atomically.  It also allows referring to
the texfile with a relative path (for pathological MPLCONFIGDIRs,
the absolute path may contain characters (e.g. ~) that TeX does
not support; n.b. relative paths cannot traverse parents, or it
will be blocked when `openin_any = p` in texmf.cnf).

## TexManager.make_png {doc}

        Generate a png file containing latex's rendering of tex string.

        Return the file name.
        

## TexManager.make_png#if:not os.path.exists(pngfile) {lead}
see get_rgba for a discussion of the background

## TexManager.make_png#if:not os.path.exists(pngfile)/if:getattr(mpl, "_called_from_pytest", False) and mpl._get_executable_info("dvipng").raw_version != "1.16" {lead}
When testing, disable FreeType rendering for reproducibility; but
dvipng 1.16 has a bug (fixed in f3ff241) that breaks --freetype0
mode, so for it we keep FreeType enabled; the image will be
slightly off.

## TexManager.get_grey {doc}
Return the alpha channel.

## TexManager.get_text_width_height_descent {doc}
Return width, height and descent of the text.

## TexManager.get_text_width_height_descent#return {lead}
A total height (including the descent) needs to be returned.
