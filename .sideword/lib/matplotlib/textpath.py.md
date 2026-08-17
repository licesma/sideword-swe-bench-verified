---
style: numpy
---

## TextToPath {doc}
A class that converts strings to paths.

## TextToPath._get_font {doc}

        Find the `FT2Font` matching font properties *prop*, with its size set.
        

## TextToPath._get_char_id {doc}

        Return a unique id for the given font and character-code set.
        

## TextToPath.get_text_width_height_descent#assign:w {trail}
convert from subpixels

## TextToPath.get_text_path {doc}

        Convert text *s* to path (a tuple of vertices and codes for
        matplotlib.path.Path).

        Parameters
        ----------
        prop : `~matplotlib.font_manager.FontProperties`
            The font properties for the text.

        s : str
            The text to be converted.

        ismath : {False, True, "TeX"}
            If True, use mathtext parser.  If "TeX", use tex for rendering.

        Returns
        -------
        verts : list
            A list of numpy arrays containing the x and y coordinates of the
            vertices.

        codes : list
            A list of path codes.

        Examples
        --------
        Create a list of vertices and codes from a text, and create a `.Path`
        from those::

            from matplotlib.path import Path
            from matplotlib.textpath import TextToPath
            from matplotlib.font_manager import FontProperties

            fp = FontProperties(family="Humor Sans", style="italic")
            verts, codes = TextToPath().get_text_path(fp, "ABC")
            path = Path(verts, codes, closed=False)

        Also see `TextPath` for a more direct way to create a path from a text.
        

## TextToPath.get_text_path#if:not verts {lead}
Make sure an empty string or one with nothing to print
(e.g. only spaces & newlines) will be valid/empty path

## TextToPath.get_glyphs_with_font {doc}

        Convert string *s* to vertices and codes using the provided ttf font.
        

## TextToPath.get_glyphs_mathtext {doc}

        Parse mathtext string *s* and convert it to a (vertices, codes) pair.
        

## TextToPath.get_texmanager {doc}
Return the cached `~.texmanager.TexManager` instance.

## TextToPath.get_glyphs_tex {doc}
Convert the string *s* to vertices and codes using usetex mode.

## TextToPath.get_glyphs_tex#param:return_new_glyphs_only {post}
Mostly borrowed from pdf backend.

## TextToPath.get_glyphs_tex#for:text in page.text {lead}
Gather font information and do some setup for combining
characters into strings.

## TextToPath.get_glyphs_tex#for:text in page.text/if:char_id not in glyph_map/if:isinstance(glyph_name_or_index, str)/else {trail}
Should not occur.

## TextToPath._select_native_charmap#for:charmap_code in [ 1094992451, 1094995778, ] {lead~1}
Select the native charmap. (we can't directly identify it but it's
typically an Adobe charmap).

## TextToPath._select_native_charmap#for:charmap_code in [ 1094992451, 1094995778, ] {lead~2}
ADOBE_CUSTOM.

## TextToPath._select_native_charmap#for:charmap_code in [ 1094992451, 1094995778, ] {lead~3}
ADOBE_STANDARD.

## TextPath {doc}

    Create a path from the text.
    

## TextPath.__init__ {doc}

        Create a path from the text. Note that it simply is a path,
        not an artist. You need to use the `.PathPatch` (or other artists)
        to draw this path onto the canvas.

        Parameters
        ----------
        xy : tuple or array of two float values
            Position of the text. For no offset, use ``xy=(0, 0)``.

        s : str
            The text to convert to a path.

        size : float, optional
            Font size in points. Defaults to the size specified via the font
            properties *prop*.

        prop : `matplotlib.font_manager.FontProperties`, optional
            Font property. If not provided, will use a default
            ``FontProperties`` with parameters from the
            :ref:`rcParams<customizing-with-dynamic-rc-settings>`.

        _interpolation_steps : int, optional
            (Currently ignored)

        usetex : bool, default: False
            Whether to use tex rendering.

        Examples
        --------
        The following creates a path from the string "ABC" with Helvetica
        font face; and another path from the latex fraction 1/2::

            from matplotlib.textpath import TextPath
            from matplotlib.font_manager import FontProperties

            fp = FontProperties(family="Helvetica", style="italic")
            path1 = TextPath((12, 12), "ABC", size=12, prop=fp)
            path2 = TextPath((0, 0), r"$\frac{1}{2}$", size=12, usetex=True)

        Also see :doc:`/gallery/text_labels_and_annotations/demo_text_path`.
        

## TextPath.__init__#import:matplotlib.text {lead}
Circular import.

## TextPath.set_size {doc}
Set the text size.

## TextPath.get_size {doc}
Get the text size.

## TextPath.vertices {doc}

        Return the cached path after updating it if necessary.
        

## TextPath.codes {doc}

        Return the codes
        

## TextPath._revalidate_path {doc}

        Update the path if necessary.

        The path for the text is initially create with the font size of
        `.FONT_SCALE`, and this path is rescaled to other size when necessary.
        
