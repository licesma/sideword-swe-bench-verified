---
style: numpy
---

## escape_cdata {lead~1}
----------------------------------------------------------------------
SimpleXMLWriter class

Based on an original by Fredrik Lundh, but modified here to:
  1. Support modern Python idioms
  2. Remove encoding support (it's handled by the file writer instead)
  3. Support proper indentation
  4. Minify things a little bit

## escape_cdata {lead~2}
--------------------------------------------------------------------
The SimpleXMLWriter module is

Copyright (c) 2001-2004 by Fredrik Lundh

By obtaining, using, and/or copying this software and/or its
associated documentation, you agree that you have read, understood,
and will comply with the following terms and conditions:

Permission to use, copy, modify, and distribute this software and
its associated documentation for any purpose and without fee is
hereby granted, provided that the above copyright notice appears in
all copies, and that both that copyright notice and this permission
notice appear in supporting documentation, and that the name of
Secret Labs AB or the author not be used in advertising or publicity
pertaining to distribution of the software without specific, written
prior permission.

SECRET LABS AB AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH REGARD
TO THIS SOFTWARE, INCLUDING ALL IMPLIED WARRANTIES OF MERCHANT-
ABILITY AND FITNESS.  IN NO EVENT SHALL SECRET LABS AB OR THE AUTHOR
BE LIABLE FOR ANY SPECIAL, INDIRECT OR CONSEQUENTIAL DAMAGES OR ANY
DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS
ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE
OF THIS SOFTWARE.
--------------------------------------------------------------------

## short_float_fmt {doc}

    Create a short string representation of a float, which is %f
    formatting with trailing zeros and the decimal point removed.
    

## XMLWriter {doc}

    Parameters
    ----------
    file : writable text file-like object
    

## XMLWriter.__open {trail}
true if start tag is open

## XMLWriter.__flush#if:self.__open {lead}
flush internal buffers

## XMLWriter.start {doc}

        Opens a new element.  Attributes can be given as keyword
        arguments, or as a string/string dictionary. The method returns
        an opaque identifier that can be passed to the :meth:`close`
        method, to close all open elements up to and including this one.

        Parameters
        ----------
        tag
            Element tag.
        attrib
            Attribute dictionary.  Alternatively, attributes can be given as
            keyword arguments.

        Returns
        -------
        An element identifier.
        

## XMLWriter.comment {doc}

        Adds a comment to the output stream.

        Parameters
        ----------
        comment : str
            Comment text.
        

## XMLWriter.data {doc}

        Adds character data to the output stream.

        Parameters
        ----------
        text : str
            Character data.
        

## XMLWriter.end {doc}

        Closes the current element (opened by the most recent call to
        :meth:`start`).

        Parameters
        ----------
        tag
            Element tag.  If given, the tag must match the start tag.  If
            omitted, the current element is closed.
       

## XMLWriter.close {doc}

        Closes open elements, up to (and including) the element identified
        by the given identifier.

        Parameters
        ----------
        id
            Element identifier, as returned by the :meth:`start` method.
        

## XMLWriter.element {doc}

        Adds an entire element.  This is the same as calling :meth:`start`,
        :meth:`data`, and :meth:`end` in sequence. The *text* argument can be
        omitted.
        

## XMLWriter.flush {doc}
Flushes the output stream.

## XMLWriter.flush#pass {trail}
replaced by the constructor

## RendererSVG.image_dpi {trail}
actual dpi at which we rasterize stuff

## RendererSVG._get_hatch {doc}

        Create a new hatch pattern
        

## RendererSVG._get_style_dict {doc}
Generate a style string from the GraphicsContext and rgbFace.

## RendererSVG.open_group#if:gid {lead}
docstring inherited

## RendererSVG.close_group#call:self.writer.end {lead}
docstring inherited

## RendererSVG.option_image_nocomposite#return {lead}
docstring inherited

## RendererSVG.draw_path#assign:trans_and_flip {lead}
docstring inherited

## RendererSVG.draw_markers#param:self {post}
docstring inherited

## RendererSVG.draw_path_collection#assign:len_path {lead}
Is the optimization worth it? Rough calculation:
cost of emitting a path in-line is
   (len_path + 5) * uses_per_path
cost of definition+use is
   (len_path + 3) + 9 * uses_per_path

## RendererSVG.draw_gouraud_triangle#param:self {post}
This uses a method described here:

  http://www.svgopen.org/2005/papers/Converting3DFaceToSVG/index.html

that uses three overlapping linear gradients to simulate a
Gouraud triangle.  Each gradient goes from fully opaque in
one corner to fully transparent along the opposite edge.
The line between the stop points is perpendicular to the
opposite edge.  Underlying these three gradients is a solid
triangle whose color is the average of all three points.

## RendererSVG.draw_gouraud_triangle#if:not self._has_gouraud/call:writer.start~2 {lead}
feColorMatrix filter to correct opacity

## RendererSVG.draw_gouraud_triangle#if:avg_color[-1] == 0.0 {lead}
Just skip fully-transparent triangles

## RendererSVG.draw_gouraud_triangle#assign:dpath~1 {lead}
triangle formation using "path"

## RendererSVG.option_scale_image#return {lead}
docstring inherited

## RendererSVG.draw_image#param:self {post}
docstring inherited

## RendererSVG.draw_image#if:clipid is not None~1/call:self.writer.start {lead}
Can't apply clip-path directly to the image because the
image has a transformation, which would also be applied
to the clip-path

## RendererSVG._draw_text_as_path {doc}

        draw the text by converting them to paths using textpath module.

        Parameters
        ----------
        prop : `matplotlib.font_manager.FontProperties`
          font property

        s : str
          text to be converted

        usetex : bool
          If True, use matplotlib usetex mode.

        ismath : bool
          If True, use mathtext parser. If "TeX", use *usetex* mode.

        

## RendererSVG._draw_text_as_path#if:not ismath/else/if:glyph_map_new {lead}
We store the character glyphs w/o flipping.  Instead, the
coordinate will be flipped when these characters are used.

## RendererSVG._draw_text_as_path#if:not ismath/else/if:glyph_map_new/for:char_id, glyph_path in glyph_map_new.items()/if:not len(glyph_path[0]) {lead}
Some characters are blank

## RendererSVG._draw_text_as_text#if:not ismath/assign:style['font-size'] {lead}
Must add "px" to workaround a Firefox bug

## RendererSVG._draw_text_as_text#if:not ismath/if:mtext and (angle == 0 or mtext.get_rotation_mode() == "anchor")/assign:transform {lead~1}
If text anchoring can be supported, get the original
coordinates and add alignment information.

## RendererSVG._draw_text_as_text#if:not ismath/if:mtext and (angle == 0 or mtext.get_rotation_mode() == "anchor")/assign:transform {lead~2}
Get anchor coordinates.

## RendererSVG._draw_text_as_text#if:not ismath/if:mtext and (angle == 0 or mtext.get_rotation_mode() == "anchor")/assign:angle_rad {lead}
Don't do vertical anchor alignment. Most applications do not
support 'alignment-baseline' yet. Apply the vertical layout
to the anchor point manually for now.

## RendererSVG._draw_text_as_text#if:not ismath/else/call:writer.start~1 {lead}
Apply attributes to 'g', not 'text', because we likely have some
rectangles as well with the same style and transformation.

## RendererSVG._draw_text_as_text#if:not ismath/else/assign:spans {lead}
Sort the characters by font, and output one tspan for each.

## RendererSVG._draw_text_as_text#if:not ismath/else/for:font, fontsize, thetext, new_x, new_y, metrics in svg_glyphs/if:thetext == 32/assign:thetext {trail}
non-breaking space

## RendererSVG._draw_text_as_text#if:not ismath/else/for:style, chars in spans.items()/if:len({y for x, y, t in chars}) == 1 {trail}
Are all y's the same?

## RendererSVG.draw_tex#call:self._draw_text_as_path {lead}
docstring inherited

## RendererSVG.draw_text#param:self {post}
docstring inherited

## RendererSVG.draw_text#if:clipid is not None~1/call:self.writer.start {lead}
Cannot apply clip-path directly to the text, because
is has a transformation

## RendererSVG.flipy#return {lead}
docstring inherited

## RendererSVG.get_canvas_width_height#return {lead}
docstring inherited

## RendererSVG.get_text_width_height_descent#return {lead}
docstring inherited

## FigureCanvasSVG.print_svg#with:cbook.open_file_cm(filename, "w", encoding="utf-8")/if:detach {lead}
Detach underlying stream from wrapper so that it remains open in
the caller.
