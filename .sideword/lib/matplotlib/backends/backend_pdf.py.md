---
style: numpy
---

## <module> {doc}

A PDF Matplotlib backend.

Author: Jouni K Seppänen <jks@iki.fi> and others.


## fill#decorator:_api.deprecated {lead~1}
Overview

The low-level knowledge about pdf syntax lies mainly in the pdfRepr
function and the classes Reference, Name, Operator, and Stream.  The
PdfFile class knows about the overall structure of pdf documents.
It provides a "write" method for writing arbitrary strings in the
file, and an "output" method that passes objects through the pdfRepr
function before writing them in the file.  The output method is
called by the RendererPdf class, which contains the various draw_foo
methods.  RendererPdf contains a GraphicsContextPdf instance, and
each draw_foo calls self.check_gc before outputting commands.  This
method checks whether the pdf graphics state needs to be modified
and outputs the necessary commands.  GraphicsContextPdf represents
the graphics state, and its "delta" method returns the commands that
modify the state.

## fill#decorator:_api.deprecated {lead~2}
Add "pdf.use14corefonts: True" in your configuration file to use only
the 14 PDF core fonts. These fonts do not need to be embedded; every
PDF viewing application is required to have them. This results in very
light PDF files you can use directly in LaTeX or ConTeXt documents
generated with pdfTeX, without any conversion.

## fill#decorator:_api.deprecated {lead~3}
These fonts are: Helvetica, Helvetica-Bold, Helvetica-Oblique,
Helvetica-BoldOblique, Courier, Courier-Bold, Courier-Oblique,
Courier-BoldOblique, Times-Roman, Times-Bold, Times-Italic,
Times-BoldItalic, Symbol, ZapfDingbats.

Some tricky points:

1. The clip path can only be widened by popping from the state
stack.  Thus the state must be pushed onto the stack before narrowing
the clip path.  This is taken care of by GraphicsContextPdf.

2. Sometimes it is necessary to refer to something (e.g., font,
image, or extended graphics state, which contains the alpha value)
in the page stream by a name that needs to be defined outside the
stream.  PdfFile provides the methods fontName, imageObject, and
alphaState for this purpose.  The implementations of these methods
should perhaps be generalized.

## fill#decorator:_api.deprecated {lead~4}
TODOs:

* encoding of fonts, including mathtext fonts and Unicode support
* TTF support has lots of small TODOs, e.g., how do you know if a font
  is serif/sans-serif, or symbolic/non-symbolic?
* draw_quad_mesh

## _fill {doc}

    Make one string from sequence of strings, with whitespace in between.

    The whitespace is chosen to form lines of at most *linelen* characters,
    if possible.
    

## _create_pdf_info_dict {doc}

    Create a PDF infoDict based on user-supplied metadata.

    A default ``Creator``, ``Producer``, and ``CreationDate`` are added, though
    the user metadata may override it. The date may be the current time, or a
    time set by the ``SOURCE_DATE_EPOCH`` environment variable.

    Metadata is verified to have the correct keys and their expected types. Any
    unknown keys/types will raise a warning.

    Parameters
    ----------
    backend : str
        The name of the backend to use in the Producer value.

    metadata : dict[str, Union[str, datetime, Name]]
        A dictionary of metadata supplied by the user with information
        following the PDF specification, also defined in
        `~.backend_pdf.PdfPages` below.

        If any value is *None*, then the key will be removed. This can be used
        to remove any pre-defined values.

    Returns
    -------
    dict[str, Union[str, datetime, Name]]
        A validated dictionary of metadata.
    

## _create_pdf_info_dict#assign:source_date_epoch {lead}
get source date from SOURCE_DATE_EPOCH, if set
See https://reproducible-builds.org/specs/source-date-epoch/

## _datetime_to_pdf {doc}

    Convert a datetime to a PDF string representing it.

    Used for PDF and PGF.
    

## _calculate_quad_point_coordinates {doc}

    Calculate the coordinates of rectangle when rotated by angle around x, y
    

## _get_coordinates_of_block {doc}

    Get the coordinates of rotated rectangle and rectangle that covers the
    rotated rectangle.
    

## _get_coordinates_of_block#assign:pad {lead}
Find min and max values for rectangle
adjust so that QuadPoints is inside Rect
PDF docs says that QuadPoints should be ignored if any point lies
outside Rect, but for Acrobat it is enough that QuadPoints is on the
border of Rect.

## _get_link_annotation {doc}

    Create a link annotation object for embedding URLs.
    

## _get_link_annotation#if:angle % 90/assign:link_annotation['QuadPoints'] {lead}
Add QuadPoints

## _str_escapes {lead}
PDF strings are supposed to be able to include any eight-bit data, except
that unbalanced parens and backslashes must be escaped by a backslash.
However, sf bug #2708559 shows that the carriage return character may get
read as a newline; these characters correspond to \gamma and \Omega in TeX's
math font encoding. Escaping them fixes the bug.

## pdfRepr {doc}
Map Python objects to PDF syntax.

## pdfRepr#if:hasattr(obj, 'pdfRepr') {lead}
Some objects defined later have their own pdfRepr method.

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:isinstance(obj, (float, np.floating)) {lead}
Floats. PDF does not have exponential notation (1.0e-10) so we
need to use %f with some precision.  Perhaps the precision
should adapt to the magnitude of the number?

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:isinstance(obj, bool) {lead}
Booleans. Needs to be tested before integers since
isinstance(True, int) is true.

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:isinstance(obj, (int, np.integer)) {lead}
Integers are written as such.

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:isinstance(obj, str) {lead}
Non-ASCII Unicode strings are encoded in UTF-16BE with byte-order mark.

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:isinstance(obj, bytes) {lead}
Strings are written in parentheses, with backslashes and parens
escaped. Actually balanced parens are allowed, but it is
simpler to escape them all. TODO: cut long strings into lines;
I believe there is some maximum line length in PDF.
Despite the extra decode/encode, translate is faster than regex.

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:isinstance(obj, dict) {lead}
Dictionaries. The keys must be PDF names, so if we find strings
there, we make Name objects from them. The values may be
anything, so the caller must ensure that PDF names are
represented as Name objects.

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:isinstance(obj, (list, tuple)) {lead}
Lists.

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:obj is None {lead}
The null keyword.

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:isinstance(obj, datetime) {lead}
A date.

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:isinstance(obj, BboxBase) {lead}
A bounding box

## _font_supports_glyph {doc}

    Returns True if the font is able to provide codepoint *glyph* in a PDF.

    For a Type 3 font, this method returns True only for single-byte
    characters. For Type 42 fonts this method return True if the character is
    from the Basic Multilingual Plane.
    

## Reference {doc}

    PDF reference object.

    Use PdfFile.reserveObject() to create References.
    

## Name {doc}
PDF name object.

## Verbatim {doc}
Store verbatim PDF command content for later inclusion in the stream.

## Op {doc}
PDF operators (not an exhaustive list).

## Op.paint_path {doc}

        Return the PDF operator to paint a path.

        Parameters
        ----------
        fill : bool
            Fill the path with the fill color.
        stroke : bool
            Stroke the outline of the path with the line color.
        

## Stream {doc}

    PDF stream object.

    This has no pdfRepr method. Instead, call begin(), then output the
    contents of the stream by calling write(), and finally call end().
    

## Stream.__init__ {doc}

        Parameters
        ----------
        id : int
            Object id of the stream.
        len : Reference or None
            An unused Reference object for the length of the stream;
            None means to use a memory buffer so the length can be inlined.
        file : PdfFile
            The underlying object to write the stream to.
        extra : dict from Name to anything, or None
            Extra key-value pairs to include in the stream header.
        png : dict or None
            If the data is already png encoded, the decode parameters.
        

## Stream.id {trail}
object id

## Stream.len {trail}
id of length object

## Stream.file {trail}
file to which the stream is written

## Stream.compressobj {trail}
compression object

## Stream.end {doc}
Finalize stream.

## Stream.write {doc}
Write some data on the stream.

## Stream._flush {doc}
Flush the compression object.

## _get_pdf_charprocs#assign:conv {trail}
Conversion to PS units (1/1000's).

## _get_pdf_charprocs#for:glyph_id in glyph_ids/assign:d1 {lead}
NOTE: We should be using round(), but instead use
"(x+.5).astype(int)" to keep backcompat with the old ttconv code
(this is different for negative x's).

## _get_pdf_charprocs#for:glyph_id in glyph_ids/assign:v~1/arg:int {trail}
Back to TrueType's internal units (1/64's).

## _get_pdf_charprocs#for:glyph_id in glyph_ids/assign:quads, {lead}
Backcompat with old ttconv code: control points between two quads are
omitted if they are exactly at the midpoint between the control of
the quad before and the quad after, but ttconv used to interpolate
*after* conversion to PS units, causing floating point errors.  Here
we reproduce ttconv's logic, detecting these "implicit" points and
re-interpolating them.  Note that occasionally (e.g. with DejaVu Sans
glyph "0") a point detected as "implicit" is actually explicit, and
will thus be shifted by 1.

## _get_pdf_charprocs#for:glyph_id in glyph_ids/assign:implicit {lead}
As above, use astype(int), not // division

## _get_pdf_charprocs#for:glyph_id in glyph_ids/if:(font.postscript_name, glyph_id) in [ ("DejaVuSerif-Italic", 77), ("DejaVuSerif-Italic", 135), ] {lead~1}
j

## _get_pdf_charprocs#for:glyph_id in glyph_ids/if:(font.postscript_name, glyph_id) in [ ("DejaVuSerif-Italic", 77), ("DejaVuSerif-Italic", 135), ] {lead~2}
\AA

## _get_pdf_charprocs#for:glyph_id in glyph_ids/if:(font.postscript_name, glyph_id) in [ ("DejaVuSerif-Italic", 77), ("DejaVuSerif-Italic", 135), ]/assign:v[:, 0] {trail}
Hard-coded backcompat (FreeType shifts glyph by 1).

## _get_pdf_charprocs#for:glyph_id in glyph_ids/assign:v~2/arg:int {trail}
As above re: truncation vs rounding.

## _get_pdf_charprocs#for:glyph_id in glyph_ids/assign:v[implicit] {lead}
Fix implicit points; again, truncate.

## _get_pdf_charprocs#for:glyph_id in glyph_ids/assign:procs[font.get_glyph_name(glyph_id)] {lead}
no code for quad Beziers triggers auto-conversion to cubics.

## PdfFile {doc}
PDF file object.

## PdfFile.__init__ {doc}

        Parameters
        ----------
        filename : str or path-like or file-like
            Output target; if a string, a file will be opened for writing.

        metadata : dict from strings to strings and dates
            Information dictionary object (see PDF reference section 10.2.1
            'Document Information Dictionary'), e.g.:
            ``{'Creator': 'My software', 'Author': 'Me', 'Title': 'Awesome'}``.

            The standard keys are 'Title', 'Author', 'Subject', 'Keywords',
            'Creator', 'Producer', 'CreationDate', 'ModDate', and
            'Trapped'. Values have been predefined for 'Creator', 'Producer'
            and 'CreationDate'. They can be removed by setting them to `None`.
        

## PdfFile._object_seq#arg:1 {trail}
consumed by reserveObject

## PdfFile.currentstream {trail}
stream object to write to, if any

## PdfFile.__init__#call:fh.write~1/arg:b"%PDF-1.4\n" {trail}
1.4 is the first version to have alpha

## PdfFile.__init__#call:fh.write~2 {lead}
Output some eight-bit chars as a comment so various utilities
recognize the file as binary by looking at the first few
lines (see note in section 3.4.1 of the PDF reference).

## PdfFile.fontNames {trail}
maps filenames to internal font names

## PdfFile.dviFontInfo {trail}
maps dvi font names to embedding information

## PdfFile.type1Descriptors {lead}
differently encoded Type-1 fonts may share the same descriptor

## PdfFile.alphaStates {trail}
maps alpha values to graphics state objects

## PdfFile._annotations {lead}
A list of annotations for each page. Each entry is a tuple of the
overall Annots object reference that's inserted into the page object,
followed by a list of the actual annotations.

## PdfFile.pageAnnotations {lead}
For annotations added before a page is created; mostly for the
purpose of newTextnote.

## PdfFile.__init__#assign:procsets {lead}
The PDF spec recommends to include every procset

## PdfFile.__init__#assign:resources {lead}
Write resource dictionary.
Possibly TODO: more general ExtGState (graphics state dictionaries)
               ColorSpace Pattern Shading Properties

## PdfFile.newPage#call:self.output~1 {lead}
Initialize the pdf graphics state to match the default Matplotlib
graphics context (colorspace and joinstyle).

## PdfFile.newPage#assign:self.pageAnnotations {lead}
Clear the list of annotations for the next page

## PdfFile.newTextnote#assign:theNote {lead}
Create a new annotation of type text

## PdfFile._get_subsetted_psname#assign:hashed {lead}
encode to string using base 26

## PdfFile._get_subsetted_psname#return {lead}
get first 6 characters from prefix

## PdfFile.finalize {doc}
Write out the various deferred objects and the pdf end matter.

## PdfFile.finalize#call:self.writeXref {lead}
Finalize the file

## PdfFile.close {doc}
Flush all buffers and free all resources.

## PdfFile.fontName {doc}

        Select a font based on fontprop and return a name suitable for
        Op.selectfont. If fontprop is a string, it will be interpreted
        as the filename of the font.
        

## PdfFile.fontName#return {lead}
find_fontsprop's first value always adheres to
findfont's value, so technically no behaviour change

## PdfFile.dviFontName {doc}

        Given a dvi font object, return a name suitable for Op.selectfont.
        This registers the font information in ``self.dviFontInfo`` if not yet
        registered.
        

## PdfFile.writeFonts#for:filename in sorted(self.fontNames)/if:filename.endswith('.afm')/call:_log.debug {lead}
from pdf.use14corefonts

## PdfFile.writeFonts#for:filename in sorted(self.fontNames)/if:filename.endswith('.afm')/else/call:_log.debug {lead}
a normal TrueType font

## PdfFile._embedTeXFont#assign:widthsObject {lead}
Widths

## PdfFile._embedTeXFont#assign:fontdictObject {lead}
Font dictionary

## PdfFile._embedTeXFont#if:fontinfo.encodingfile is not None {lead}
Encoding (if needed)

## PdfFile._embedTeXFont#if:fontinfo.fontfile is None {lead}
If no file is specified, stop short

## PdfFile._embedTeXFont#assign:t1font {lead}
We have a font file to embed - read it in and apply any effects

## PdfFile._embedTeXFont#assign:effects {lead}
Font descriptors may be shared between differently encoded
Type-1 fonts, so only create a new descriptor if there is no
existing descriptor for this font.

## PdfFile.createType1Descriptor#assign:fontdescObject {lead}
Create and write the font descriptor and the font file
of a Type-1 font

## PdfFile.createType1Descriptor#if:fixed_pitch {lead}
fixed width

## PdfFile.createType1Descriptor#if:0~1 {lead}
TODO: serif

## PdfFile.createType1Descriptor#if:1 {lead}
TODO: symbolic (most TeX fonts are)

## PdfFile.createType1Descriptor#if:1/else {lead}
non-symbolic

## PdfFile.createType1Descriptor#if:italic_angle {lead}
italic

## PdfFile.createType1Descriptor#if:0~2 {lead}
TODO: all caps

## PdfFile.createType1Descriptor#if:0~3 {lead}
TODO: small caps

## PdfFile.createType1Descriptor#if:0~4 {lead}
TODO: force bold

## PdfFile.createType1Descriptor#assign:descriptor/key:CapHeight {trail}
TODO: find this out

## PdfFile.createType1Descriptor#assign:descriptor/key:XHeight {trail}
TODO: this one too

## PdfFile.createType1Descriptor#assign:descriptor/key:StemV {trail}
TODO

## PdfFile.createType1Descriptor#assign:descriptor {lead}
(see also revision 3874; but not all TeX distros have AFM files!)
'FontWeight': a number where 400 = Regular, 700 = Bold

## PdfFile.embedTTF {doc}
Embed the TTF font from the named file into the document.

## PdfFile.embedTTF.cvt {doc}
Convert font coordinates to PDF glyph coordinates.

## PdfFile.embedTTF.cvt#if:value < 0 {lead}
Best(?) to round away from zero for bounding boxes and the like.

## PdfFile.embedTTF.embedTTFType3 {doc}
The Type 3-specific part of embedding a Truetype font

## PdfFile.embedTTF.embedTTFType3.get_char_width {lead}
Make the "Widths" array

## PdfFile.embedTTF.embedTTFType3#with:warnings.catch_warnings()/call:warnings.filterwarnings {lead}
Ignore 'Required glyph missing from current font' warning
from ft2font: here we're just building the widths table, but
the missing glyphs may not even be used in the actual string.

## PdfFile.embedTTF.embedTTFType3#assign:glyph_ids {lead}
Make the "Differences" array, sort the ccodes < 255 from
the multi-byte ccodes, and build the whole set of glyph ids
that we need from this font.

## PdfFile.embedTTF.embedTTFType3#assign:rawcharprocs {lead}
Make the charprocs array.

## PdfFile.embedTTF.embedTTFType3#for:charname in sorted(rawcharprocs)/if:charname in multi_byte_chars~1 {lead}
The 2-byte characters are used as XObjects, so they
need extra info in their dictionary

## PdfFile.embedTTF.embedTTFType3#for:charname in sorted(rawcharprocs)/if:charname in multi_byte_chars~1/assign:stream {lead}
Each glyph includes bounding box information,
but xpdf and ghostscript can't handle it in a
Form XObject (they segfault!!!), so we remove it
from the stream here.  It's not needed anyway,
since the Form XObject includes it in its BBox
value.

## PdfFile.embedTTF.embedTTFType3#for:charname in sorted(rawcharprocs)/if:charname in multi_byte_chars~2 {lead}
Send the glyphs with ccode > 255 to the XObject dictionary,
and the others to the font itself

## PdfFile.embedTTF.embedTTFType3#call:self.writeObject~1 {lead}
Write everything out

## PdfFile.embedTTF.embedTTFType42 {doc}
The Type 42-specific part of embedding a Truetype font

## PdfFile.embedTTF.embedTTFType42#assign:full_font {lead}
We need this ref for XObjects

## PdfFile.embedTTF.embedTTFType42#assign:font {lead}
reload the font object from the subset
(all the necessary data could probably be obtained directly
using fontLib.ttLib)

## PdfFile.embedTTF.embedTTFType42#assign:descriptor['FontFile2'] {lead}
Make fontfile stream

## PdfFile.embedTTF.embedTTFType42#assign:cid_to_gid_map~1 {lead}
Make the 'W' (Widths) array, CidToGidMap and ToUnicode CMap
at the same time

## PdfFile.embedTTF.embedTTFType42#for:start, end in unicode_groups/if:start > 65535 {lead}
Ensure the CID map contains only chars from BMP

## PdfFile.embedTTF.embedTTFType42#assign:glyph_ids {lead}
Add XObjects for unsupported chars

## PdfFile.embedTTF.embedTTFType42#for:charname in sorted(rawcharprocs)/assign:stream~2 {lead}
Each glyph includes bounding box information,
but xpdf and ghostscript can't handle it in a
Form XObject (they segfault!!!), so we remove it
from the stream here.  It's not needed anyway,
since the Form XObject includes it in its BBox
value.

## PdfFile.embedTTF.embedTTFType42#assign:cid_to_gid_map~3 {lead}
CIDToGIDMap stream

## PdfFile.embedTTF.embedTTFType42#call:self.outputStream~3 {lead}
ToUnicode CMap

## PdfFile.embedTTF.embedTTFType42#call:self.writeObject~1 {lead}
Write everything out

## PdfFile.embedTTF#assign:ps_name~1 {lead}
Beginning of main embedTTF function...

## PdfFile.embedTTF#assign:symbolic {trail}
ps_name.name in ('Cmsy10', 'Cmmi10', 'Cmex10')

## PdfFile.embedTTF#if:0~1 {trail}
TODO: serif

## PdfFile.embedTTF#if:0~2 {trail}
TODO: all caps

## PdfFile.embedTTF#if:0~3 {trail}
TODO: small caps

## PdfFile.embedTTF#if:0~4 {trail}
TODO: force bold

## PdfFile.embedTTF#assign:descriptor/key:ItalicAngle {trail}
???

## PdfFile.embedTTF#assign:descriptor/key:StemV {trail}
???

## PdfFile.alphaState {doc}
Return name of an ExtGState that sets alpha to the given value.

## PdfFile._soft_mask_state {doc}

        Return an ExtGState that sets the soft mask to the given shading.

        Parameters
        ----------
        smask : Reference
            Reference to a shading in DeviceGray color space, whose luminosity
            is to be used as the alpha channel.

        Returns
        -------
        Name
        

## PdfFile.hatchPattern#if:hatch_style is not None {lead}
The colors may come in as numpy arrays, which aren't hashable

## PdfFile.writeHatches#for:hatch_style, name in self.hatchPatterns.items()/call:self.beginStream/arg:{'Type': Name('Pattern'), 'PatternType': 1, 'PaintType': 1, 'TilingType': 1, 'BBox': [0, 0, sidelen, sidelen], 'XStep': sidelen, 'YStep': sidelen, 'Resources': res, 'Matrix': [1, 0, 0, 1, 0, self.height * 72]}/key:Matrix {lead}
Change origin to match Agg at top-left.

## PdfFile.addGouraudTriangles {doc}

        Add a Gouraud triangle shading.

        Parameters
        ----------
        points : np.ndarray
            Triangle vertices, shape (n, 3, 2)
            where n = number of triangles, 3 = vertices, 2 = x, y.
        colors : np.ndarray
            Vertex colors, shape (n, 3, 1) or (n, 3, 4)
            as with points, but last dimension is either (gray,)
            or (r, g, b, alpha).

        Returns
        -------
        Name, Reference
        

## PdfFile.writeGouraudTriangles#for:name, ob, points, colors in self.gouraudTriangles/if:colordim == 4/assign:colordim {lead}
strip the alpha channel

## PdfFile.imageObject {doc}
Return name of an image XObject representing the given image.

## PdfFile._unpack {doc}

        Unpack image array *im* into ``(data, alpha)``, which have shape
        ``(height, width, 3)`` (RGB) or ``(height, width, 1)`` (grayscale or
        alpha), except that alpha is None if the image is fully opaque.
        

## PdfFile._unpack#if:im.ndim == 2/else/if:im.shape[2] == 4 {lead}
PDF needs a separate alpha image

## PdfFile._writePng {doc}

        Write the image *img* into the pdf file using png
        predictors with Flate compression.
        

## PdfFile._writePng#while:True/call:buffer.seek/arg:4 {trail}
skip CRC

## PdfFile._writeImg {doc}

        Write the image *data*, of shape ``(height, width, 1)`` (grayscale) or
        ``(height, width, 3)`` (RGB), as pdf object *id* and with the soft mask
        (alpha channel) *smask*, which should be either None or a ``(height,
        width, 1)`` array.
        

## PdfFile._writeImg#if:mpl.rcParams['pdf.compression']/if:color_channels == 3 and img_colors is not None/assign:num_colors {lead}
Convert to indexed color if there are 256 colors or fewer
This can significantly reduce the file size

## PdfFile._writeImg#if:mpl.rcParams['pdf.compression']/if:color_channels == 3 and img_colors is not None/assign:dither {lead}
These constants were converted to IntEnums and deprecated in
Pillow 9.2

## PdfFile._writeImg#if:mpl.rcParams['pdf.compression']/if:color_channels == 3 and img_colors is not None/assign:palette {trail}
Trim padding

## PdfFile.markerObject {doc}
Return name of a marker XObject representing the given path.

## PdfFile.markerObject#assign:pathops {lead}
self.markers used by markerObject, writeMarkers, close:
mapping from (path operations, fill?, stroke?) to
  [name, object reference, bounding box, linewidth]
This enables different draw_markers calls to share the XObject
if the gc is sufficiently similar: colors etc can vary, but
the choices of whether to fill and whether to stroke cannot.
We need a bounding box enclosing all of the XObject path,
but since line width may vary, we store the maximum of all
occurring line widths in self.markers.
close() is somewhat tightly coupled in that it expects the
first two components of each value in self.markers to be the
name and object reference.

## PdfFile.writeMarkers#for:((pathops, fill, stroke, joinstyle, capstyle), (name, ob, bbox, lw)) in self.markers.items()/assign:bbox {lead}
bbox wraps the exact limits of the control points, so half a line
will appear outside it. If the join style is miter and the line
is not parallel to the edge, then the line will extend even
further. From the PDF specification, Section 8.4.3.5, the miter
limit is miterLength / lineWidth and from Table 52, the default
is 10. With half the miter length outside, that works out to the
following padding:

## PdfFile.reserveObject {doc}

        Reserve an ID for an indirect object.

        The name is used for debugging in case we forget to print out
        the object with writeObject.
        

## PdfFile.writeXref {doc}
Write out the xref table.

## PdfFile.writeInfoDict {doc}
Write out the info dictionary, checking it for good form

## PdfFile.writeTrailer {doc}
Write out the PDF trailer.

## PdfFile.writeTrailer#call:self.write~3 {lead}
Could add 'ID'

## RendererPdf.check_gc#if:gc.get_rgb() is None/call:gc.set_foreground {lead}
It should not matter what color here since linewidth should be
0 unless affected by global settings in rcParams, hence setting
zero alpha just in case.

## RendererPdf.check_gc#assign:gc._fillcolor~2 {lead}
Restore gc to avoid unwanted side effects

## RendererPdf.draw_image#param:self {post}
docstring inherited

## RendererPdf.draw_image#if:transform is None~1/call:gc.set_alpha {lead}
If there's no transform, alpha has already been applied

## RendererPdf.draw_path#call:self.check_gc {lead}
docstring inherited

## RendererPdf.draw_path_collection#assign:can_do_optimization {lead}
We can only reuse the objects if the presence of fill and
stroke (and the amount of alpha for each) is the same for
all of them

## RendererPdf.draw_path_collection#assign:len_path {lead}
Is the optimization worth it? Rough calculation:
cost of emitting a path in-line is len_path * uses_per_path
cost of XObject is len_path + 5 for the definition,
   uses_per_path for the uses

## RendererPdf.draw_markers#param:rgbFace {post}
docstring inherited

## RendererPdf.draw_markers#assign:len_marker_path {lead}
Same logic as in draw_path_collection

## RendererPdf.draw_gouraud_triangles#if:colors.shape[2] == 1/call:gc.set_alpha {lead}
grayscale

## RendererPdf.draw_gouraud_triangles#if:np.allclose(alpha, colors[:, :, 3])/call:gc.set_alpha {lead}
single alpha value

## RendererPdf.draw_gouraud_triangles#if:np.allclose(alpha, colors[:, :, 3])/else/assign:alpha {lead}
varying alpha: use a soft mask

## RendererPdf.draw_mathtext#assign:width, height, descent, glyphs, rects {lead}
TODO: fix positioning and encoding

## RendererPdf.draw_mathtext#assign:a {lead}
Set up a global transformation matrix for the whole math expression

## RendererPdf.draw_mathtext#for:font, fontsize, num, ox, oy in glyphs/if:not _font_supports_glyph(fonttype, num)/call:unsupported_chars.append {lead}
Unsupported chars (i.e. multibyte in Type 3 or beyond BMP in
Type 42) must be emitted separately (below).

## RendererPdf.draw_mathtext#for:ox, oy, width, height in rects {lead}
Draw any horizontal lines in the math layout

## RendererPdf.draw_mathtext#call:self.file.output~5 {lead}
Pop off the global transformation

## RendererPdf.draw_tex#assign:texmanager {lead}
docstring inherited

## RendererPdf.draw_tex#assign:oldfont, seq {lead}
Gather font information and do some setup for combining
characters into strings. The variable seq will contain a
sequence of font and text entries. A font entry is a list
['font', name, size] where name is a Name object for the
font. A text entry is ['text', x, y, glyphs, x+w] where x
and y are the starting coordinates, w is the width, and
glyphs is a list; in this phase it will always contain just
one one-character string, but later it may have longer
strings interspersed with kern amounts.

## RendererPdf.draw_tex#assign:i, curx, fontsize {lead}
Find consecutive text strings with constant y coordinate and
combine into a sequence of strings and kerns, or just one
string (if any kerns would be less than 0.1 points).

## RendererPdf.draw_tex#assign:mytrans {lead}
Create a transform to map the dvi contents to the canvas.

## RendererPdf.draw_tex#call:self.check_gc {lead}
Output the text.

## RendererPdf.draw_tex#assign:boxgc {lead}
Then output the boxes (e.g., variable-length lines of square
roots).

## RendererPdf.draw_text#param:self {post}
docstring inherited

## RendererPdf.draw_text#call:self.check_gc {lead}
TODO: combine consecutive texts into one BT/ET delimited section

## RendererPdf.draw_text#if:fonttype not in [3, 42] {lead}
If fonttype is neither 3 nor 42, emit the whole string at once
without manual kerning.

## RendererPdf.draw_text#if:fonttype not in [3, 42]/else {lead}
A sequence of characters is broken into multiple chunks. The chunking
serves two purposes:
  - For Type 3 fonts, there is no way to access multibyte characters,
    as they cannot have a CIDMap.  Therefore, in this case we break
    the string into chunks, where each chunk contains either a string
    of consecutive 1-byte characters or a single multibyte character.
  - A sequence of 1-byte characters is split into chunks to allow for
    kerning adjustments between consecutive chunks.

Each chunk is emitted with a separate command: 1-byte characters use
the regular text show command (TJ) with appropriate kerning between
chunks, whereas multibyte characters use the XObject command (Do).

## RendererPdf.draw_text#if:fonttype not in [3, 42]/else/assign:singlebyte_chunks {lead}
List of (ft_object, start_x, [prev_kern, char, char, ...]),
w/o zero kerns.

## RendererPdf.draw_text#if:fonttype not in [3, 42]/else/assign:multibyte_glyphs {lead}
List of (ft_object, start_x, glyph_index).

## RendererPdf.draw_text#if:fonttype not in [3, 42]/else/call:self.file.output~1 {lead}
Do the rotation and global translation as a single matrix
concatenation up front

## RendererPdf.draw_text#if:fonttype not in [3, 42]/else/call:self.file.output~2 {post}
Emit all the 1-byte characters in a BT/ET group.

## RendererPdf.draw_text#if:fonttype not in [3, 42]/else/for:ft_object, start_x, kerns_or_chars in singlebyte_chunks/call:self.file.output~2/arg:[-1000 * next(group) / fontsize if tp == float else self.encode_string("".join(group), fonttype) for tp, group in itertools.groupby(kerns_or_chars, type)] {lead~1}
See pdf spec "Text space details" for the 1000/fontsize
(aka. 1000/T_fs) factor.

## RendererPdf.draw_text#if:fonttype not in [3, 42]/else/for:ft_object, start_x, kerns_or_chars in singlebyte_chunks/call:self.file.output~2/arg:[-1000 * next(group) / fontsize if tp == float else self.encode_string("".join(group), fonttype) for tp, group in itertools.groupby(kerns_or_chars, type)] {lead~2}
a kern

## RendererPdf.draw_text#if:fonttype not in [3, 42]/else/for:ft_object, start_x, glyph_idx in multibyte_glyphs {lead}
Then emit all the multibyte characters, one at a time.

## RendererPdf._draw_xobject_glyph {doc}
Draw a multibyte character from a Type 3 font as an XObject.

## RendererPdf.new_gc#return {lead}
docstring inherited

## GraphicsContextPdf.stroke {doc}

        Predicate: does the path need to be stroked (its outline drawn)?
        This tests for the various conditions that disable stroking
        the path, in which case it would presumably be filled.
        

## GraphicsContextPdf.stroke#return {lead}
_linewidth > 0: in pdf a line of width 0 is drawn at minimum
  possible device width, but e.g., agg doesn't draw at all

## GraphicsContextPdf.fill {doc}

        Predicate: does the path need to be filled?

        An optional argument can be used to specify an alternative
        _fillcolor, as needed by RendererPdf.draw_markers.
        

## GraphicsContextPdf.paint {doc}

        Return the appropriate pdf operator to cause the path to be
        stroked, filled, or both.
        

## GraphicsContextPdf.clip_cmd {doc}
Set clip rectangle. Calls `.pop()` and `.push()`.

## GraphicsContextPdf.clip_cmd#while:(self._cliprect, self._clippath) != (cliprect, clippath) and self.parent is not None {lead}
Pop graphics state until we hit the right one or the stack is empty

## GraphicsContextPdf.clip_cmd#if:(self._cliprect, self._clippath) != (cliprect, clippath) or self.parent is None {lead}
Unless we hit the right one, set the clip polygon

## GraphicsContextPdf.commands#item:(('_cliprect', '_clippath'), clip_cmd) {lead}
must come first since may pop

## GraphicsContextPdf.commands#item:(('_hatch', '_hatch_color'), hatch_cmd) {lead}
must come after fillcolor and rgb

## GraphicsContextPdf.delta {doc}

        Copy properties of other into self and return PDF commands
        needed to transform *self* into *other*.
        

## GraphicsContextPdf.delta#for:params, cmd in self.commands/if:params == ('_hatch', '_hatch_color') and fill_performed {lead}
Need to update hatching if we also updated fillcolor

## GraphicsContextPdf.copy_properties {doc}

        Copy properties of other into self.
        

## GraphicsContextPdf.finalize {doc}

        Make sure every pushed graphics state is popped.
        

## PdfPages.__init__ {doc}

        Create a new PdfPages object.

        Parameters
        ----------
        filename : str or path-like or file-like
            Plots using `PdfPages.savefig` will be written to a file at this
            location. The file is opened at once and any older file with the
            same name is overwritten.

        keep_empty : bool, optional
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
        

## PdfPages.close {doc}

        Finalize this object, making the underlying file a complete
        PDF file.
        

## PdfPages.infodict {doc}

        Return a modifiable information dictionary object
        (see PDF reference section 10.2.1 'Document Information
        Dictionary').
        

## PdfPages.savefig {doc}

        Save a `.Figure` to this file as a new page.

        Any other keyword arguments are passed to `~.Figure.savefig`.

        Parameters
        ----------
        figure : `.Figure` or int, default: the active figure
            The figure, or index of the figure, that is saved to the file.
        

## PdfPages.savefig#with:cbook._setattr_cm(figure, canvas=FigureCanvasPdf(figure)) {lead}
Force use of pdf backend, as PdfPages is tightly coupled with it.

## PdfPages.get_pagecount {doc}
Return the current number of pages in the multipage pdf file.

## PdfPages.attach_note {doc}

        Add a new text note to the page to be saved next. The optional
        positionRect specifies the position of the new note on the
        page. It is outside the page per default to make sure it is
        invisible on printouts.
        

## FigureCanvasPdf.fixed_dpi {lead}
docstring inherited

## FigureCanvasPdf.print_pdf#assign:self.figure.dpi {trail}
there are 72 pdf points to an inch

## FigureCanvasPdf.print_pdf#try/finally/if:isinstance(filename, PdfPages) {trail}
finish off this page

## FigureCanvasPdf.print_pdf#try/finally/if:isinstance(filename, PdfPages)/else {trail}
we opened the file above; now finish it off
