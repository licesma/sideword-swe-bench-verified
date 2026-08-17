---
style: plain
---

## <module> {doc}

This module supports embedded TeX expressions in matplotlib via dvipng
and dvips for the raster and postscript backends.  The tex and
dvipng/dvips information is cached in ~/.matplotlib/tex.cache for reuse between
sessions

Requirements:

* latex
* \*Agg backends: dvipng>=1.6
* PS backend: psfrag, dvips, and Ghostscript>=8.60

Backends:

* \*Agg
* PS
* PDF

For raster output, you can get RGBA numpy arrays from TeX expressions
as follows::

  texmanager = TexManager()
  s = ('\TeX\ is Number '
       '$\displaystyle\sum_{n=1}^\infty\frac{-e^{i\pi}}{2^n}$!')
  Z = texmanager.get_rgba(s, fontsize=12, dpi=80, rgb=(1,0,0))

To enable tex rendering of all text in your matplotlib figure, set
:rc:`text.usetex` to True.


## TexManager {doc}

    Convert strings to dvi files using TeX, caching the results to a directory.

    Repeated calls to this constructor always return the same instance.
    

## TexManager#if:cachedir is not None/else/assign:texcache {lead}
Should only happen in a restricted environment (such as Google App
Engine). Deal with this gracefully by not creating a cache directory.

## TexManager.rgba_arrayd {lead}
Caches.

## TexManager.__new__#decorator:functools.lru_cache {trail}
Always return the same instance.

## TexManager._reinit#assign:preamble_bytes {lead}
Add a hash of the latex preamble to self._fontconfig so that the
correct png is selected for strings rendered with same font and dpi
even if the latex preamble changes within the session

## TexManager._reinit#assign:cmd {lead}
The following packages and commands need to be included in the latex
file's preamble:

## TexManager.get_basefile {doc}

        Return a filename based on a hash of the string, fontsize, and dpi.
        

## TexManager.get_font_config {doc}
Reinitializes self if relevant rcParams on have changed.

## TexManager.get_font_config#if:changed/for:k in changed/assign:self._rc_cache[k] {lead}
deepcopy may not be necessary, but feels more future-proof

## TexManager.get_font_preamble {doc}

        Return a string containing font configuration for the tex preamble.
        

## TexManager.get_custom_preamble {doc}
Return a string containing user additions to the tex preamble.

## TexManager.make_tex {doc}

        Generate a tex file to render the tex string at a specific font size.

        Return the file name.
        

## TexManager.make_tex_preview {doc}

        Generate a tex file to render the tex string at a specific font size.

        It uses the preview.sty to determine the dimension (width, height,
        descent) of the output.

        Return the file name.
        

## TexManager.make_tex_preview#assign:s {lead}
newbox, setbox, immediate, etc. are used to find the box
extent of the rendered text.

## TexManager.make_dvi {doc}

        Generate a dvi file containing latex's layout of tex string.

        Return the file name.
        

## TexManager.make_dvi_preview {doc}

        Generate a dvi file containing latex's layout of tex string.

        It calls make_tex_preview() method and store the size information
        (width, height, descent) in a separate file.

        Return the file name.
        

## TexManager.make_dvi_preview#if:not os.path.exists(dvifile) or not os.path.exists(baselinefile)/assign:m {lead}
find the box extent information in the latex output
file and store them in ".baseline" file

## TexManager.make_png {doc}

        Generate a png file containing latex's rendering of tex string.

        Return the file name.
        

## TexManager.make_png#if:not os.path.exists(pngfile) {lead}
see get_rgba for a discussion of the background

## TexManager.get_grey {doc}
Return the alpha channel.

## TexManager.get_rgba {doc}
Return latex's rendering of the tex string as an rgba array.

## TexManager.get_text_width_height_descent {doc}
Return width, height and descent of the text.

## TexManager.get_text_width_height_descent#if:rcParams['text.latex.preview']/assign:basefile {lead}
use preview.sty

## TexManager.get_text_width_height_descent#if:rcParams['text.latex.preview']/else/assign:dvifile {lead}
use dviread. It sometimes returns a wrong descent.

## TexManager.get_text_width_height_descent#if:rcParams['text.latex.preview']/else/return {lead}
A total height (including the descent) needs to be returned.
