---
style: numpy
---

## <module> {doc}

A module for parsing a subset of the TeX math syntax and rendering it to a
Matplotlib backend.

For a tutorial of its usage, see :doc:`/tutorials/text/mathtext`.  This
document is primarily concerned with implementation details.

The module uses pyparsing_ to parse the TeX expression.

.. _pyparsing: https://pypi.org/project/pyparsing/

The Bakoma distribution of the TeX Computer Modern fonts, and STIX
fonts are supported.  There is experimental support for using
arbitrary fonts, but results may vary without proper tweaking and
metrics for those fonts.


## MathtextBackend {doc}

    The base class for the mathtext backend-specific code.  `MathtextBackend`
    subclasses interface between mathtext and specific Matplotlib graphics
    backends.

    Subclasses need to override the following:

    - :meth:`render_glyph`
    - :meth:`render_rect_filled`
    - :meth:`get_results`

    And optionally, if you need to use a FreeType hinting style:

    - :meth:`get_hinting_type`
    

## MathtextBackend.set_canvas_size {doc}
Set the dimension of the drawing canvas.

## MathtextBackend.render_glyph {doc}

        Draw a glyph described by *info* to the reference point (*ox*,
        *oy*).
        

## MathtextBackend.render_rect_filled {doc}

        Draw a filled black rectangle from (*x1*, *y1*) to (*x2*, *y2*).
        

## MathtextBackend.get_results {doc}

        Return a backend-specific tuple to return to the backend after
        all processing is done.
        

## MathtextBackend.get_hinting_type {doc}

        Get the FreeType hinting type to use with this particular
        backend.
        

## MathtextBackendAgg {doc}

    Render glyphs and rectangles to an FTImage buffer, which is later
    transferred to the Agg image by the Agg backend.
    

## MathtextBackendPath {doc}

    Store information to write a mathtext rendering to the text path
    machinery.
    

## MathTextParser {lead}
\#############################################################################
MAIN

## MathTextParser.__init__ {doc}

        Create a MathTextParser for the given backend *output*.

        Parameters
        ----------
        output : {"path", "agg"}
            Whether to return a `VectorParse` ("path") or a
            `RasterParse` ("agg", or its synonym "macosx").
        

## MathTextParser.parse {doc}

        Parse the given math expression *s* at the given *dpi*.  If *prop* is
        provided, it is a `.FontProperties` object specifying the "default"
        font to use in the math expression, used for all non-math text.

        The results are cached, so multiple calls to `parse`
        with the same expression should be fast.

        Depending on the *output* type, this returns either a `VectorParse` or
        a `RasterParse`.
        

## MathTextParser.parse#assign:prop {lead}
lru_cache can't decorate parse() directly because prop
is mutable; key the cache using an internal copy (see
text._get_text_metrics_with_cache for a similar case).

## MathTextParser._parse_cached#if:self._parser is None {trail}
Cache the parser globally.

## math_to_image {doc}

    Given a math expression, renders it in a closely-clipped bounding
    box to an image file.

    Parameters
    ----------
    s : str
        A math expression.  The math portion must be enclosed in dollar signs.
    filename_or_obj : str or path-like or file-like
        Where to write the image data.
    prop : `.FontProperties`, optional
        The size and style of the text.
    dpi : float, optional
        The output dpi.  If not set, the dpi is determined as for
        `.Figure.savefig`.
    format : str, optional
        The output format, e.g., 'svg', 'pdf', 'ps' or 'png'.  If not set, the
        format is determined as for `.Figure.savefig`.
    color : str, optional
        Foreground color, defaults to :rc:`text.color`.
    
