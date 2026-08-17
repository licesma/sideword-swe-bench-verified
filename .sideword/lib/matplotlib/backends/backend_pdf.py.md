---
style: numpy
---

## <module> {doc}

A PDF matplotlib backend
Author: Jouni K Seppänen <jks@iki.fi>


## fill {lead~1}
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

## fill {lead~2}
Add "pdf.use14corefonts: True" in your configuration file to use only
the 14 PDF core fonts. These fonts do not need to be embedded; every
PDF viewing application is required to have them. This results in very
light PDF files you can use directly in LaTeX or ConTeXt documents
generated with pdfTeX, without any conversion.

## fill {lead~3}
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

## fill {lead~4}
TODOs:

* encoding of fonts, including mathtext fonts and unicode support
* TTF support has lots of small TODOs, e.g., how do you know if a font
  is serif/sans-serif, or symbolic/non-symbolic?
* draw_markers, draw_line_collection, etc.

## fill {doc}
Make one string from sequence of strings, with whitespace
    in between. The whitespace is chosen to form lines of at most
    linelen characters, if possible.

## _string_escape_regex {lead}
PDF strings are supposed to be able to include any eight-bit data,
except that unbalanced parens and backslashes must be escaped by a
backslash. However, sf bug #2708559 shows that the carriage return
character may get read as a newline; these characters correspond to
\gamma and \Omega in TeX's math font encoding. Escaping them fixes
the bug.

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
Unicode strings are encoded in UTF-16BE with byte-order mark.

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:isinstance(obj, str)/try/assign:s {lead}
But maybe it's really ASCII?

## pdfRepr#if:hasattr(obj, 'pdfRepr')/elif:isinstance(obj, bytes) {lead}
Strings are written in parentheses, with backslashes and parens
escaped. Actually balanced parens are allowed, but it is
simpler to escape them all. TODO: cut long strings into lines;
I believe there is some maximum line length in PDF.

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

## Reference {doc}
PDF reference object.
    Use PdfFile.reserveObject() to create References.
    

## Name {doc}
PDF name object.

## Operator {doc}
PDF operator object.

## Verbatim {doc}
Store verbatim PDF command content for later inclusion in the
    stream.

## _pdfops {lead}
PDF operators (not an exhaustive list)

## _paint_path {doc}
Return the PDF operator to paint a path in the following way:
    fill:   fill the path with the fill color
    stroke: stroke the outline of the path with the line color

## Stream {doc}
PDF stream object.

    This has no pdfRepr method. Instead, call begin(), then output the
    contents of the stream by calling write(), and finally call end().
    

## Stream.__init__ {doc}
id: object id of stream; len: an unused Reference object for the
        length of the stream, or None (to use a memory buffer); file:
        a PdfFile; extra: a dictionary of extra key-value pairs to
        include in the stream header; png: if the data is already
        png compressed, the decode parameters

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

## PdfFile {doc}
PDF file object.

## PdfFile.nextObject {trail}
next free object id

## PdfFile.currentstream {trail}
stream object to write to, if any

## PdfFile.__init__#call:fh.write~1/arg:b"%PDF-1.4\n" {trail}
1.4 is the first version to have alpha

## PdfFile.__init__#call:fh.write~2 {lead}
Output some eight-bit chars as a comment so various utilities
recognize the file as binary by looking at the first few
lines (see note in section 3.4.1 of the PDF reference).

## PdfFile.__init__#assign:source_date_epoch {lead}
get source date from SOURCE_DATE_EPOCH, if set
See https://reproducible-builds.org/specs/source-date-epoch/

## PdfFile.fontNames {trail}
maps filenames to internal font names

## PdfFile.nextFont {trail}
next free internal font name

## PdfFile.dviFontInfo {trail}
maps dvi font names to embedding information

## PdfFile.type1Descriptors {lead}
differently encoded Type-1 fonts may share the same descriptor

## PdfFile.alphaStates {trail}
maps alpha values to graphics state objects

## PdfFile.hatchPatterns {lead}
reproducible writeHatches needs an ordered dict:

## PdfFile._images {trail}
reproducible writeImages

## PdfFile.markers {trail}
reproducible writeMarkers

## PdfFile.pageAnnotations {trail}
A list of annotations for the

## PdfFile.pageAnnotations {post}
current page

## PdfFile.__init__#assign:procsets {lead}
The PDF spec recommends to include every procset

## PdfFile.__init__#assign:resources {lead}
Write resource dictionary.
Possibly TODO: more general ExtGState (graphics state dictionaries)
               ColorSpace Pattern Shading Properties

## PdfFile.newPage#call:self.output {lead}
Initialize the pdf graphics state to match the default mpl
graphics context: currently only the join style needs to be set

## PdfFile.newPage#assign:self.pageAnnotations {lead}
Clear the list of annotations for the next page

## PdfFile.newTextnote#assign:theNote {lead}
Create a new annotation of type text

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
        

## PdfFile.texFontMap#return {lead}
lazy-load texFontMap, it takes a while to parse
and usetex is a relatively rare use case

## PdfFile.dviFontName {doc}

        Given a dvi font object, return a name suitable for Op.selectfont.
        This registers the font information in self.dviFontInfo if not yet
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
Convert font coordinates to PDF glyph coordinates

## PdfFile.embedTTF.cvt#if:value < 0 {lead}
Perhaps best to round away from zero for bounding
boxes and the like

## PdfFile.embedTTF.embedTTFType3 {doc}
The Type 3-specific part of embedding a Truetype font

## PdfFile.embedTTF.embedTTFType3#import:encodings {lead}
Make the "Widths" array

## PdfFile.embedTTF.embedTTFType3#if:hasattr(cp1252, 'decoding_map') {lead}
The "decoding_map" was changed
to a "decoding_table" as of Python 2.5.

## PdfFile.embedTTF.embedTTFType3#with:warnings.catch_warnings()/call:warnings.filterwarnings {lead}
Ignore 'Required glyph missing from current font' warning
from ft2font: here we're just building the widths table, but
the missing glyphs may not even be used in the actual string.

## PdfFile.embedTTF.embedTTFType3#assign:glyph_ids {lead}
Make the "Differences" array, sort the ccodes < 255 from
the multi-byte ccodes, and build the whole set of glyph ids
that we need from this font.

## PdfFile.embedTTF.embedTTFType3#try {lead}
Make the charprocs array (using ttconv to generate the
actual outlines)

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

## PdfFile.embedTTF.embedTTFType42#assign:descriptor['FontFile2'] {lead}
Make fontfile stream

## PdfFile.embedTTF.embedTTFType42#assign:cid_to_gid_map~1 {lead}
Make the 'W' (Widths) array, CidToGidMap and ToUnicode CMap
at the same time

## PdfFile.embedTTF.embedTTFType42#assign:cid_to_gid_map~3 {lead}
CIDToGIDMap stream

## PdfFile.embedTTF.embedTTFType42#call:self.beginStream~3 {lead}
ToUnicode CMap

## PdfFile.embedTTF.embedTTFType42#call:self.writeObject~2 {lead}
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

## PdfFile.embedTTF#if:is_opentype_cff_font(filename) {lead}
The font subsetting to a Type 3 font does not work for
OpenType (.otf) that embed a Postscript CFF font, so avoid that --
save as a (non-subsetted) Type 42 font instead.

## PdfFile.alphaState {doc}
Return name of an ExtGState that sets alpha to the given value.

## PdfFile.hatchPattern#if:hatch_style is not None {lead}
The colors may come in as numpy arrays, which aren't hashable

## PdfFile.writeHatches#for:hatch_style, name in self.hatchPatterns.items()/call:self.beginStream/arg:{'Type': Name('Pattern'), 'PatternType': 1, 'PaintType': 1, 'TilingType': 1, 'BBox': [0, 0, sidelen, sidelen], 'XStep': sidelen, 'YStep': sidelen, 'Resources': res, 'Matrix': [1, 0, 0, 1, 0, self.height * 72]}/key:Matrix {lead}
Change origin to match Agg at top-left.

## PdfFile.imageObject {doc}
Return name of an image XObject representing the given image.

## PdfFile._unpack {doc}

        Unpack the image object im into height, width, data, alpha,
        where data and alpha are HxWx3 (RGB) or HxWx1 (grayscale or alpha)
        arrays, except alpha is None if the image is fully opaque.
        

## PdfFile._unpack#if:im.ndim == 2/else/if:im.shape[2] == 4 {lead}
PDF needs a separate alpha image

## PdfFile._writePng {doc}

        Write the image *data* into the pdf file using png
        predictors with Flate compression.
        

## PdfFile._writePng#while:True/call:buffer.seek/arg:4 {trail}
skip CRC

## PdfFile._writeImg {doc}

        Write the image *data* of size *height* x *width*, as grayscale
        if *grayscale* is true and RGB otherwise, as pdf object *id*
        and with the soft mask (alpha channel) *smask*, which should be
        either None or a *height* x *width* x 1 array.
        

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

## RendererPdf.track_characters {doc}
Keeps track of which characters are required from each font.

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

## RendererPdf.draw_mathtext#assign:width, height, descent, glyphs, rects, used_characters {lead}
TODO: fix positioning and encoding

## RendererPdf.draw_mathtext#assign:global_fonttype {lead}
When using Type 3 fonts, we can't use character codes higher
than 255, so we use the "Do" command to render those
instead.

## RendererPdf.draw_mathtext#assign:a {lead}
Set up a global transformation matrix for the whole math expression

## RendererPdf.draw_mathtext#if:global_fonttype == 3 {lead}
If using Type 3 fonts, render all of the multi-byte characters
as XObjects using the 'Do' command.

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

## RendererPdf.draw_text#call:self.check_gc {lead~1}
TODO: combine consecutive texts into one BT/ET delimited section

## RendererPdf.draw_text#call:self.check_gc {lead~2}
This function is rather complex, since there is no way to
access characters of a Type 3 font with codes > 255.  (Type
3 fonts can not have a CIDMap).  Therefore, we break the
string into chunks, where each chunk contains exclusively
1-byte or exclusively 2-byte characters, and output each
chunk a separate command.  1-byte characters use the regular
text show command (Tj), whereas 2-byte characters use the
use XObject command (Do).  If using Type 42 fonts, all of
this complication is avoided, but of course, those fonts can
not be subsetted.

## RendererPdf.draw_text#if:rcParams['pdf.use14corefonts']/else/if:is_opentype_cff_font(font.fname) {lead}
We can't subset all OpenType fonts, so switch to Type 42
in that case.

## RendererPdf.draw_text.check_simple_method {doc}

            Determine if we should use the simple or woven method to output
            this text, and chunks the string into 1-byte and 2-byte sections if
            necessary.
            

## RendererPdf.draw_text.check_simple_method#if:not rcParams['pdf.use14corefonts']/if:fonttype == 3 and not isinstance(s, bytes) and len(s) != 0/assign:s {lead}
Break the string into chunks where each chunk is either
a string of chars <= 255, or a single character > 255.

## RendererPdf.draw_text.draw_text_simple {doc}
Outputs text using the simple method.

## RendererPdf.draw_text.draw_text_woven {doc}

            Outputs text using the woven method, alternating between chunks of
            1-byte and 2-byte characters.  Only used for Type 3 fonts.
            

## RendererPdf.draw_text.draw_text_woven#call:self.file.output~1 {lead}
Do the rotation and global translation as a single matrix
concatenation up front

## RendererPdf.draw_text.draw_text_woven#for:mode in (1, 2) {lead}
Output all the 1-byte characters in a BT/ET group, then
output all the 2-byte characters.

## RendererPdf.draw_text.draw_text_woven#for:mode in (1, 2)/if:mode == 1~1 {lead}
Output a 1-byte character chunk

## RendererPdf.draw_text.draw_text_woven#for:mode in (1, 2)/for:chunk_type, chunk in chunks/for:c in chunk/if:gind is not None/assign:glyph {lead}
Move the pointer based on the character width
and kerning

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
Set clip rectangle. Calls self.pop() and self.push().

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
        needed to transform self into other.
        

## GraphicsContextPdf.delta#for:params, cmd in self.commands/if:params == ('_hatch', '_hatch_color') and fill_performed {lead}
Need to update hatching if we also updated fillcolor

## GraphicsContextPdf.copy_properties {doc}

        Copy properties of other into self.
        

## GraphicsContextPdf.finalize {doc}

        Make sure every pushed graphics state is popped.
        

## PdfPages {lead}
\#######################################################################

The following functions and classes are for pylab and implement
window/figure managers, etc...

\#######################################################################

## PdfPages.__init__ {doc}

        Create a new PdfPages object.

        Parameters
        ----------

        filename : str
            Plots using :meth:`PdfPages.savefig` will be written to a file at
            this location. The file is opened at once and any older file with
            the same name is overwritten.
        keep_empty : bool, optional
            If set to False, then empty pdf files will be deleted automatically
            when closed.
        metadata : dictionary, optional
            Information dictionary object (see PDF reference section 10.2.1
            'Document Information Dictionary'), e.g.:
            `{'Creator': 'My software', 'Author': 'Me',
            'Title': 'Awesome fig'}`

            The standard keys are `'Title'`, `'Author'`, `'Subject'`,
            `'Keywords'`, `'Creator'`, `'Producer'`, `'CreationDate'`,
            `'ModDate'`, and `'Trapped'`. Values have been predefined
            for `'Creator'`, `'Producer'` and `'CreationDate'`. They
            can be removed by setting them to `None`.

        

## PdfPages.close {doc}

        Finalize this object, making the underlying file a complete
        PDF file.
        

## PdfPages.infodict {doc}

        Return a modifiable information dictionary object
        (see PDF reference section 10.2.1 'Document Information
        Dictionary').
        

## PdfPages.savefig {doc}

        Saves a :class:`~matplotlib.figure.Figure` to this file as a new page.

        Any other keyword arguments are passed to
        :meth:`~matplotlib.figure.Figure.savefig`.

        Parameters
        ----------

        figure : :class:`~matplotlib.figure.Figure` or int, optional
            Specifies what figure is saved to file. If not specified, the
            active figure is saved. If a :class:`~matplotlib.figure.Figure`
            instance is provided, this figure is saved. If an int is specified,
            the figure instance to save is looked up by number.
        

## PdfPages.savefig#try {lead}
Force use of pdf backend, as PdfPages is tightly coupled with it.

## PdfPages.get_pagecount {doc}

        Returns the current number of pages in the multipage pdf file.
        

## PdfPages.attach_note {doc}

        Add a new text note to the page to be saved next. The optional
        positionRect specifies the position of the new note on the
        page. It is outside the page per default to make sure it is
        invisible on printouts.
        

## FigureCanvasPdf {doc}

    The canvas the figure renders into.  Calls the draw and print fig
    methods, creates the renderers, etc...

    Attributes
    ----------
    figure : `matplotlib.figure.Figure`
        A high-level Figure instance

    

## FigureCanvasPdf.print_pdf#param:dpi {trail}
dpi to use for images

## FigureCanvasPdf.print_pdf#call:self.figure.set_dpi/arg:72 {trail}
there are 72 pdf points to an inch

## FigureCanvasPdf.print_pdf#try/finally/if:isinstance(filename, PdfPages) {trail}
finish off this page

## FigureCanvasPdf.print_pdf#try/finally/if:isinstance(filename, PdfPages)/else {trail}
we opened the file above; now finish it off
