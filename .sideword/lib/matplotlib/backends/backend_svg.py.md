---
style: numpy
---

## escape_cdata#decorator:_api.deprecated {lead~1}
----------------------------------------------------------------------
SimpleXMLWriter class

Based on an original by Fredrik Lundh, but modified here to:
  1. Support modern Python idioms
  2. Remove encoding support (it's handled by the file writer instead)
  3. Support proper indentation
  4. Minify things a little bit

## escape_cdata#decorator:_api.deprecated {lead~2}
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

## _short_float_fmt {doc}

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

        Open a new element.  Attributes can be given as keyword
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

        Add a comment to the output stream.

        Parameters
        ----------
        comment : str
            Comment text.
        

## XMLWriter.data {doc}

        Add character data to the output stream.

        Parameters
        ----------
        text : str
            Character data.
        

## XMLWriter.end {doc}

        Close the current element (opened by the most recent call to
        :meth:`start`).

        Parameters
        ----------
        tag
            Element tag.  If given, the tag must match the start tag.  If
            omitted, the current element is closed.
        

## XMLWriter.close {doc}

        Close open elements, up to (and including) the element identified
        by the given identifier.

        Parameters
        ----------
        id
            Element identifier, as returned by the :meth:`start` method.
        

## XMLWriter.element {doc}

        Add an entire element.  This is the same as calling :meth:`start`,
        :meth:`data`, and :meth:`end` in sequence. The *text* argument can be
        omitted.
        

## XMLWriter.flush {doc}
Flush the output stream.

## XMLWriter.flush#pass {trail}
replaced by the constructor

## RendererSVG.image_dpi {trail}
actual dpi at which we rasterize stuff

## RendererSVG._write_metadata#if:metadata is None {lead}
Add metadata following the Dublin Core Metadata Initiative, and the
Creative Commons Rights Expression Language. This is mainly for
compatibility with Inkscape.

## RendererSVG._write_metadata#assign:date {lead}
Special handling.

## RendererSVG._write_metadata#if:date is not None/elif:'Date' not in metadata/assign:date {lead}
Do not add `Date` if the user explicitly set `Date` to `None`
Get source date from SOURCE_DATE_EPOCH, if set.
See https://reproducible-builds.org/specs/source-date-epoch/

## RendererSVG._write_metadata#for:key in ['Title', 'Coverage', 'Date', 'Description', 'Format', 'Identifier', 'Language', 'Relation', 'Source'] {lead}
Single value only.

## RendererSVG._write_metadata#for:key in ['Creator', 'Contributor', 'Publisher', 'Rights'] {lead}
Multiple Agent values.

## RendererSVG._write_metadata#for:key in ['Creator', 'Contributor', 'Publisher', 'Rights']/assign:mid {lead}
Now we know that we have an iterable of str

## RendererSVG._write_metadata#assign:keywords {lead}
Multiple values.

## RendererSVG._write_metadata#if:keywords is not None/assign:mid {lead}
Now we know that we have an iterable of str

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

## RendererSVG.draw_gouraud_triangle#call:self._draw_gouraud_triangle {lead}
docstring inherited

## RendererSVG._draw_gouraud_triangle#param:self {post}
This uses a method described here:

  http://www.svgopen.org/2005/papers/Converting3DFaceToSVG/index.html

that uses three overlapping linear gradients to simulate a
Gouraud triangle.  Each gradient goes from fully opaque in
one corner to fully transparent along the opposite edge.
The line between the stop points is perpendicular to the
opposite edge.  Underlying these three gradients is a solid
triangle whose color is the average of all three points.

## RendererSVG._draw_gouraud_triangle#if:not self._has_gouraud/call:writer.start~2 {lead}
feColorMatrix filter to correct opacity

## RendererSVG._draw_gouraud_triangle#if:avg_color[-1] == 0/return {lead}
Skip fully-transparent triangles

## RendererSVG._draw_gouraud_triangle#assign:dpath~1 {lead}
triangle formation using "path"

## RendererSVG.option_scale_image#return {lead}
docstring inherited

## RendererSVG.draw_image#param:self {post}
docstring inherited

## RendererSVG.draw_image#if:clip_attrs~1/call:self.writer.start {lead}
Can't apply clip-path directly to the image because the image has
a transformation, which would also be applied to the clip-path.

## RendererSVG._update_glyph_map_defs {doc}

        Emit definitions for not-yet-defined glyphs, and record them as having
        been defined.
        

## RendererSVG._update_glyph_map_defs#if:glyph_map_new/for:char_id, (vertices, codes) in glyph_map_new.items()/assign:path_data {lead}
x64 to go back to FreeType's internal (integral) units.

## RendererSVG._draw_text_as_path#assign:writer {lead}
docstring inherited

## RendererSVG._draw_text_as_text._expand_family_entry#if:fn in fm.font_family_aliases {lead}
prepend generic font families with all configured font names

## RendererSVG._draw_text_as_text._expand_family_entry#if:fn in fm.font_family_aliases/for:name in fm.FontManager._expand_aliases(fn) {lead}
get all of the font names and fix spelling of sans-serif
(we accept 3 ways CSS only supports 1)

## RendererSVG._draw_text_as_text._expand_family_entry#yield {lead}
whether a generic name or a family name, it must appear at
least once

## RendererSVG._draw_text_as_text._get_all_quoted_names#return {lead}
only quote specific names, not generic names

## RendererSVG._draw_text_as_text#if:not ismath/call:font_parts.extend/arg:[ f'{_short_float_fmt(prop.get_size())}px', ", ".join(dict.fromkeys(_get_all_quoted_names(prop))) ]/item:", ".join(dict.fromkeys(_get_all_quoted_names(prop))) {lead}
ensure expansion, quoting, and dedupe of font names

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

## RendererSVG._draw_text_as_text#if:not ismath/else/for:font, fontsize, thetext, new_x, new_y in glyphs/call:font_parts.extend/arg:[ f'{_short_float_fmt(fontsize)}px', f'{entry.name!r}', ]/item:f'{entry.name!r}' {trail}
ensure quoting

## RendererSVG._draw_text_as_text#if:not ismath/else/for:font, fontsize, thetext, new_x, new_y in glyphs/if:thetext == 32/assign:thetext {trail}
non-breaking space

## RendererSVG._draw_text_as_text#if:not ismath/else/for:style, chars in spans.items()/if:len({y for x, y, t in chars}) == 1 {trail}
Are all y's the same?

## RendererSVG.draw_text#param:self {post}
docstring inherited

## RendererSVG.draw_text#if:clip_attrs~1/call:self.writer.start {lead}
Cannot apply clip-path directly to the text, because
it has a transformation

## RendererSVG.flipy#return {lead}
docstring inherited

## RendererSVG.get_canvas_width_height#return {lead}
docstring inherited

## RendererSVG.get_text_width_height_descent#return {lead}
docstring inherited

## FigureCanvasSVG.print_svg {doc}

        Parameters
        ----------
        filename : str or path-like or file-like
            Output target; if a string, a file will be opened for writing.

        metadata : dict[str, Any], optional
            Metadata in the SVG file defined as key-value pairs of strings,
            datetimes, or lists of strings, e.g., ``{'Creator': 'My software',
            'Contributor': ['Me', 'My Friend'], 'Title': 'Awesome'}``.

            The standard keys and their value types are:

            * *str*: ``'Coverage'``, ``'Description'``, ``'Format'``,
              ``'Identifier'``, ``'Language'``, ``'Relation'``, ``'Source'``,
              ``'Title'``, and ``'Type'``.
            * *str* or *list of str*: ``'Contributor'``, ``'Creator'``,
              ``'Keywords'``, ``'Publisher'``, and ``'Rights'``.
            * *str*, *date*, *datetime*, or *tuple* of same: ``'Date'``. If a
              non-*str*, then it will be formatted as ISO 8601.

            Values have been predefined for ``'Creator'``, ``'Date'``,
            ``'Format'``, and ``'Type'``. They can be removed by setting them
            to `None`.

            Information is encoded as `Dublin Core Metadata`__.

            .. _DC: https://www.dublincore.org/specifications/dublin-core/

            __ DC_
        
