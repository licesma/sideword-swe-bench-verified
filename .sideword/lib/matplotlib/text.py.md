---
style: numpy
---

## <module> {doc}

Classes for including text in a figure.


## <module>#import:.textpath/item:TextPath {trail}
Unused, but imported by others.

## get_rotation {doc}

    Return *rotation* normalized to an angle between 0 and 360 degrees.

    Parameters
    ----------
    rotation : float or {None, 'horizontal', 'vertical'}
        Rotation angle in degrees. *None* and 'horizontal' equal 0,
        'vertical' equals 90.

    Returns
    -------
    float
    

## _get_textbox {doc}

    Calculate the bounding box of the text.

    The bbox position takes text rotation into account, but the width and
    height are those of the unrotated box (unlike `.Text.get_window_extent`).
    

## _get_textbox#param:text {post}
TODO : This function may move into the Text class as a method. As a
matter of fact, the information from the _get_textbox function
should be available during the Text._get_layout() call, which is
called within the _get_textbox. So, it would better to move this
function as a method with some refactoring of _get_layout method.

## _get_text_metrics_with_cache {doc}
Call ``renderer.get_text_width_height_descent``, caching the results.

## _get_text_metrics_with_cache#return {lead}
Cached based on a copy of fontprop so that later in-place mutations of
the passed-in argument do not mess up the cache.

## _get_text_metrics_with_cache_impl#return {lead}
dpi is unused, but participates in cache invalidation (via the renderer).

## Text {doc}
Handle storing and drawing of text in window or data coordinates.

## Text.__init__#param:color {trail}
defaults to rc params

## Text.__init__#param:fontproperties {trail}
defaults to FontProperties()

## Text.__init__#param:usetex {trail}
defaults to rcParams['text.usetex']

## Text.__init__#param:parse_math {trail}
defaults to rcParams['text.parse_math']

## Text.__init__ {doc}

        Create a `.Text` instance at *x*, *y* with string *text*.

        The text is aligned relative to the anchor point (*x*, *y*) according
        to ``horizontalalignment`` (default: 'left') and ``verticalalignment``
        (default: 'bottom'). See also
        :doc:`/gallery/text_labels_and_annotations/text_alignment`.

        While Text accepts the 'label' keyword argument, by default it is not
        added to the handles of a legend.

        Valid keyword arguments are:

        %(Text:kwdoc)s
        

## Text._bbox_patch {trail}
a FancyBboxPatch instance

## Text.__init__#if:linespacing is None/assign:linespacing {trail}
Maybe use rcParam later.

## Text.update#assign:kwargs {lead}
docstring inherited

## Text.update#assign:sentinel {trail}
bbox can be None, so use another sentinel.

## Text.update#assign:fontproperties {lead}
Update fontproperties first, as it has lowest priority.

## Text.update#assign:bbox {lead}
Update bbox last, as it depends on font properties.

## Text.__getstate__#assign:d['_renderer'] {lead}
remove the cached _renderer (if it exists)

## Text.contains {doc}

        Return whether the mouse event occurred inside the axis-aligned
        bounding-box of the text.
        

## Text.contains#assign:bbox {lead}
Explicitly use Text.get_window_extent(self) and not
self.get_window_extent() so that Annotation.contains does not
accidentally cover the entire annotation bounding box.

## Text.contains#if:self._bbox_patch {lead}
if the text has a surrounding patch, also check containment for it,
and merge the results with the results for the text.

## Text._get_xy_display {doc}

        Get the (possibly unit converted) transformed x, y in display coords.
        

## Text.get_rotation {doc}
Return the text angle in degrees between 0 and 360.

## Text.get_transform_rotates_text {doc}

        Return whether rotations of the transform affect the text direction.
        

## Text.set_rotation_mode {doc}

        Set text rotation mode.

        Parameters
        ----------
        m : {None, 'default', 'anchor'}
            If ``None`` or ``"default"``, the text will be first rotated, then
            aligned according to their horizontal and vertical alignments.  If
            ``"anchor"``, then alignment occurs before rotation.
        

## Text.get_rotation_mode {doc}
Return the text rotation mode.

## Text.update_from#call:super().update_from {lead}
docstring inherited

## Text._get_layout {doc}

        Return the extent (bbox) of the text together with
        multiple-alignment information. Note that it returns an extent
        of a rotated text when necessary.
        

## Text._get_layout#assign:lines {trail}
Not empty.

## Text._get_layout#assign:_, lp_h, lp_d {lead}
Full vertical extent of font, including ascenders and descenders:

## Text._get_layout#for:i, line in enumerate(lines)/assign:h {lead}
For multiline text, increase the line spacing when the text
net-height (excluding baseline) is larger than that of a "l"
(e.g., use of superscripts), which seems what TeX does.

## Text._get_layout#for:i, line in enumerate(lines)/assign:baseline {lead}
Metrics of the last line that are needed later:

## Text._get_layout#for:i, line in enumerate(lines)/if:i == 0/assign:thisy {lead}
position at baseline

## Text._get_layout#for:i, line in enumerate(lines)/if:i == 0/else/assign:thisy {lead}
put baseline a good distance from bottom of previous line

## Text._get_layout#for:i, line in enumerate(lines)/call:xs.append/arg:thisx {trail}
== 0.

## Text._get_layout#assign:descent {lead}
Metrics of the last line that are needed later:

## Text._get_layout#assign:width~1 {lead}
Bounding box definition:

## Text._get_layout#assign:ymin~1 {trail}
baseline of last line minus its descent

## Text._get_layout#assign:M {lead}
get the rotation matrix

## Text._get_layout#assign:malign {lead}
now offset the individual text lines within the box

## Text._get_layout#assign:corners_horiz {lead}
the corners of the unrotated bounding box

## Text._get_layout#assign:corners_rotated {lead}
now rotate the bbox

## Text._get_layout#assign:xmin~2 {lead}
compute the bounds of the rotated box

## Text._get_layout#assign:halign {lead}
Now move the box to the target position offset the display
bbox by alignment

## Text._get_layout#if:rotation_mode != "anchor"/if:halign == 'center' {lead}
compute the text location in display coords and the offsets
necessary to align the bbox with that location

## Text._get_layout#assign:xys {lead}
now rotate the positions around the first (x, y) position

## Text.set_bbox {doc}

        Draw a bounding box around self.

        Parameters
        ----------
        rectprops : dict with properties for `.patches.FancyBboxPatch`
             The default boxstyle is 'square'. The mutation
             scale of the `.patches.FancyBboxPatch` is set to the fontsize.

        Examples
        --------
        ::

            t.set_bbox(dict(facecolor='red', alpha=0.5))
        

## Text.set_bbox#if:rectprops is not None/if:boxstyle is None/if:pad is None/assign:pad {trail}
points

## Text.set_bbox#if:rectprops is not None/if:boxstyle is None/assign:pad {trail}
to fraction of font size

## Text.set_bbox#if:rectprops is not None/if:isinstance(boxstyle, str) and "pad" not in boxstyle {lead}
boxstyle could be a callable or a string

## Text.get_bbox_patch {doc}

        Return the bbox Patch, or None if the `.patches.FancyBboxPatch`
        is not made.
        

## Text.update_bbox_position_size {doc}

        Update the location and the size of the bbox.

        This method should be used when the position and size of the bbox needs
        to be updated before actually drawing the bbox.
        

## Text.update_bbox_position_size#if:self._bbox_patch/assign:posx {lead}
don't use self.get_unitless_position here, which refers to text
position in Text:

## Text.set_clip_box#call:super().set_clip_box {lead}
docstring inherited.

## Text.set_clip_path#call:super().set_clip_path {lead}
docstring inherited.

## Text.set_clip_on#call:super().set_clip_on {lead}
docstring inherited.

## Text.get_wrap {doc}
Return whether the text can be wrapped.

## Text.set_wrap {doc}

        Set whether the text can be wrapped.

        Parameters
        ----------
        wrap : bool

        Notes
        -----
        Wrapping does not work together with
        ``savefig(..., bbox_inches='tight')`` (which is also used internally
        by ``%matplotlib inline`` in IPython/Jupyter). The 'tight' setting
        rescales the canvas to accommodate all content and happens before
        wrapping.
        

## Text._get_wrap_line_width {doc}

        Return the maximum line width for wrapping text based on the current
        orientation.
        

## Text._get_wrap_line_width#assign:alignment {lead}
Calculate available width based on text alignment

## Text._get_dist_to_box {doc}

        Return the distance from the given points to the boundaries of a
        rotated box, in pixels.
        

## Text._get_rendered_text_width {doc}

        Return the width of a given text string, in pixels.
        

## Text._get_wrapped_text {doc}

        Return a copy of the text string with new lines added so that the text
        is wrapped relative to the parent figure (if `get_wrap` is True).
        

## Text._get_wrapped_text#if:self.get_usetex() {lead}
Not fit to handle breaking up latex syntax correctly, so
ignore latex for now.

## Text._get_wrapped_text#assign:line_width {lead}
Build the line incrementally, for a more accurate measure of length

## Text._get_wrapped_text#assign:unwrapped_lines {lead}
New lines in the user's text force a split

## Text._get_wrapped_text#for:unwrapped_line in unwrapped_lines {lead}
Now wrap each individual unwrapped line

## Text._get_wrapped_text#for:unwrapped_line in unwrapped_lines/while:len(sub_words) > 0 {lead}
Remove items from sub_words as we go, so stop when empty

## Text._get_wrapped_text#for:unwrapped_line in unwrapped_lines/while:len(sub_words) > 0/if:len(sub_words) == 1/call:wrapped_lines.append {lead}
Only one word, so just add it to the end

## Text._get_wrapped_text#for:unwrapped_line in unwrapped_lines/while:len(sub_words) > 0/for:i in range(2, len(sub_words) + 1)/assign:line {lead}
Get width of all words up to and including here

## Text._get_wrapped_text#for:unwrapped_line in unwrapped_lines/while:len(sub_words) > 0/for:i in range(2, len(sub_words) + 1)/if:current_width > line_width {lead}
If all these words are too wide, append all not including
last word

## Text._get_wrapped_text#for:unwrapped_line in unwrapped_lines/while:len(sub_words) > 0/for:i in range(2, len(sub_words) + 1)/if:current_width > line_width/elif:i == len(sub_words) {lead}
Otherwise if all words fit in the width, append them all

## Text.draw#param:self {post}
docstring inherited

## Text.draw#with:self._cm_set(text=self._get_wrapped_text())/assign:posx {lead}
don't use self.get_position here, which refers to text
position in Text:

## Text.draw#with:self._cm_set(text=self._get_wrapped_text())/if:self._bbox_patch {lead}
Update the location and size of the bbox
(`.patches.FancyBboxPatch`), and draw it.

## Text.get_color {doc}
Return the color of the text.

## Text.get_fontproperties {doc}
Return the `.font_manager.FontProperties`.

## Text.get_fontfamily {doc}

        Return the list of font families used for font lookup.

        See Also
        --------
        .font_manager.FontProperties.get_family
        

## Text.get_fontname {doc}

        Return the font name as a string.

        See Also
        --------
        .font_manager.FontProperties.get_name
        

## Text.get_fontstyle {doc}

        Return the font style as a string.

        See Also
        --------
        .font_manager.FontProperties.get_style
        

## Text.get_fontsize {doc}

        Return the font size as an integer.

        See Also
        --------
        .font_manager.FontProperties.get_size_in_points
        

## Text.get_fontvariant {doc}

        Return the font variant as a string.

        See Also
        --------
        .font_manager.FontProperties.get_variant
        

## Text.get_fontweight {doc}

        Return the font weight as a string or a number.

        See Also
        --------
        .font_manager.FontProperties.get_weight
        

## Text.get_stretch {doc}

        Return the font stretch as a string or a number.

        See Also
        --------
        .font_manager.FontProperties.get_stretch
        

## Text.get_horizontalalignment {doc}

        Return the horizontal alignment as a string.  Will be one of
        'left', 'center' or 'right'.
        

## Text.get_unitless_position {doc}
Return the (x, y) unitless position of the text.

## Text.get_unitless_position#assign:x {lead}
This will get the position with all unit information stripped away.
This is here for convenience since it is done in several locations.

## Text.get_position {doc}
Return the (x, y) position of the text.

## Text.get_position#return {lead}
This should return the same data (possible unitized) as was
specified with 'set_x' and 'set_y'.

## Text.get_prop_tup#decorator:_api.deprecated {lead}
When removing, also remove the hash(color) check in set_color()

## Text.get_prop_tup {doc}

        Return a hashable tuple of properties.

        Not intended to be human readable, but useful for backends who
        want to cache derived information about text (e.g., layouts) and
        need to know if the text has changed.
        

## Text.get_text {doc}
Return the text string.

## Text.get_verticalalignment {doc}

        Return the vertical alignment as a string.  Will be one of
        'top', 'center', 'bottom', 'baseline' or 'center_baseline'.
        

## Text.get_window_extent {doc}

        Return the `.Bbox` bounding the text, in display units.

        In addition to being used internally, this is useful for specifying
        clickable regions in a png file on a web page.

        Parameters
        ----------
        renderer : Renderer, optional
            A renderer is needed to compute the bounding box.  If the artist
            has already been drawn, the renderer is cached; thus, it is only
            necessary to pass this argument when calling `get_window_extent`
            before the first draw.  In practice, it is usually easier to
            trigger a draw first, e.g. by calling
            `~.Figure.draw_without_rendering` or ``plt.show()``.

        dpi : float, optional
            The dpi value for computing the bbox, defaults to
            ``self.figure.dpi`` (*not* the renderer dpi); should be set e.g. if
            to match regions with a figure saved with a custom dpi value.
        

## Text.set_backgroundcolor {doc}

        Set the background color of the text by updating the bbox.

        Parameters
        ----------
        color : color

        See Also
        --------
        .set_bbox : To change the position of the bounding box
        

## Text.set_color {doc}

        Set the foreground color of the text

        Parameters
        ----------
        color : color
        

## Text.set_color#if:not cbook._str_equal(color, "auto") {lead}
"auto" is only supported by axisartist, but we can just let it error
out at draw time for simplicity.

## Text.set_color#try {lead}
Make sure it is hashable, or get_prop_tup will fail (remove this once
get_prop_tup is removed).

## Text.set_horizontalalignment {doc}

        Set the horizontal alignment relative to the anchor point.

        See also :doc:`/gallery/text_labels_and_annotations/text_alignment`.

        Parameters
        ----------
        align : {'left', 'center', 'right'}
        

## Text.set_multialignment {doc}

        Set the text alignment for multiline texts.

        The layout of the bounding box of all the lines is determined by the
        horizontalalignment and verticalalignment properties. This property
        controls the alignment of the text lines within that box.

        Parameters
        ----------
        align : {'left', 'right', 'center'}
        

## Text.set_linespacing {doc}

        Set the line spacing as a multiple of the font size.

        The default line spacing is 1.2.

        Parameters
        ----------
        spacing : float (multiple of font size)
        

## Text.set_fontfamily {doc}

        Set the font family.  May be either a single string, or a list of
        strings in decreasing priority.  Each string may be either a real font
        name or a generic font class name.  If the latter, the specific font
        names will be looked up in the corresponding rcParams.

        If a `Text` instance is constructed with ``fontfamily=None``, then the
        font is set to :rc:`font.family`, and the
        same is done when `set_fontfamily()` is called on an existing
        `Text` instance.

        Parameters
        ----------
        fontname : {FONTNAME, 'serif', 'sans-serif', 'cursive', 'fantasy', \
'monospace'}

        See Also
        --------
        .font_manager.FontProperties.set_family
        

## Text.set_fontvariant {doc}

        Set the font variant.

        Parameters
        ----------
        variant : {'normal', 'small-caps'}

        See Also
        --------
        .font_manager.FontProperties.set_variant
        

## Text.set_fontstyle {doc}

        Set the font style.

        Parameters
        ----------
        fontstyle : {'normal', 'italic', 'oblique'}

        See Also
        --------
        .font_manager.FontProperties.set_style
        

## Text.set_fontsize {doc}

        Set the font size.

        Parameters
        ----------
        fontsize : float or {'xx-small', 'x-small', 'small', 'medium', \
'large', 'x-large', 'xx-large'}
            If float, the fontsize in points. The string values denote sizes
            relative to the default font size.

        See Also
        --------
        .font_manager.FontProperties.set_size
        

## Text.get_math_fontfamily {doc}

        Return the font family name for math text rendered by Matplotlib.

        The default value is :rc:`mathtext.fontset`.

        See Also
        --------
        set_math_fontfamily
        

## Text.set_math_fontfamily {doc}

        Set the font family for math text rendered by Matplotlib.

        This does only affect Matplotlib's own math renderer. It has no effect
        when rendering with TeX (``usetex=True``).

        Parameters
        ----------
        fontfamily : str
            The name of the font family.

            Available font families are defined in the
            :ref:`matplotlibrc.template file
            <customizing-with-matplotlibrc-files>`.

        See Also
        --------
        get_math_fontfamily
        

## Text.set_fontweight {doc}

        Set the font weight.

        Parameters
        ----------
        weight : {a numeric value in range 0-1000, 'ultralight', 'light', \
'normal', 'regular', 'book', 'medium', 'roman', 'semibold', 'demibold', \
'demi', 'bold', 'heavy', 'extra bold', 'black'}

        See Also
        --------
        .font_manager.FontProperties.set_weight
        

## Text.set_fontstretch {doc}

        Set the font stretch (horizontal condensation or expansion).

        Parameters
        ----------
        stretch : {a numeric value in range 0-1000, 'ultra-condensed', \
'extra-condensed', 'condensed', 'semi-condensed', 'normal', 'semi-expanded', \
'expanded', 'extra-expanded', 'ultra-expanded'}

        See Also
        --------
        .font_manager.FontProperties.set_stretch
        

## Text.set_position {doc}

        Set the (*x*, *y*) position of the text.

        Parameters
        ----------
        xy : (float, float)
        

## Text.set_x {doc}

        Set the *x* position of the text.

        Parameters
        ----------
        x : float
        

## Text.set_y {doc}

        Set the *y* position of the text.

        Parameters
        ----------
        y : float
        

## Text.set_rotation {doc}

        Set the rotation of the text.

        Parameters
        ----------
        s : float or {'vertical', 'horizontal'}
            The rotation angle in degrees in mathematically positive direction
            (counterclockwise). 'horizontal' equals 0, 'vertical' equals 90.
        

## Text.set_transform_rotates_text {doc}

        Whether rotations of the transform affect the text direction.

        Parameters
        ----------
        t : bool
        

## Text.set_verticalalignment {doc}

        Set the vertical alignment relative to the anchor point.

        See also :doc:`/gallery/text_labels_and_annotations/text_alignment`.

        Parameters
        ----------
        align : {'bottom', 'baseline', 'center', 'center_baseline', 'top'}
        

## Text.set_text {doc}

        Set the text string *s*.

        It may contain newlines (``\n``) or math in LaTeX syntax.

        Parameters
        ----------
        s : object
            Any object gets converted to its `str` representation, except for
            ``None`` which is converted to an empty string.
        

## Text._preprocess_math {doc}

        Return the string *s* after mathtext preprocessing, and the kind of
        mathtext support needed.

        - If *self* is configured to use TeX, return *s* unchanged except that
          a single space gets escaped, and the flag "TeX".
        - Otherwise, if *s* is mathtext (has an even number of unescaped dollar
          signs) and ``parse_math`` is not set to False, return *s* and the
          flag True.
        - Otherwise, return *s* with dollar signs unescaped, and the flag
          False.
        

## Text.set_fontproperties {doc}

        Set the font properties that control the text.

        Parameters
        ----------
        fp : `.font_manager.FontProperties` or `str` or `pathlib.Path`
            If a `str`, it is interpreted as a fontconfig pattern parsed by
            `.FontProperties`.  If a `pathlib.Path`, it is interpreted as the
            absolute path to a font file.
        

## Text.set_usetex {doc}

        Parameters
        ----------
        usetex : bool or None
            Whether to render using TeX, ``None`` means to use
            :rc:`text.usetex`.
        

## Text.get_usetex {doc}
Return whether this `Text` object uses TeX for rendering.

## Text.set_parse_math {doc}

        Override switch to disable any mathtext parsing for this `Text`.

        Parameters
        ----------
        parse_math : bool
            If False, this `Text` will never use mathtext.  If True, mathtext
            will be used if there is an even number of unescaped dollar signs.
        

## Text.get_parse_math {doc}
Return whether mathtext parsing is considered for this `Text`.

## Text.set_fontname {doc}

        Alias for `set_family`.

        One-way alias only: the getter differs.

        Parameters
        ----------
        fontname : {FONTNAME, 'serif', 'sans-serif', 'cursive', 'fantasy', \
'monospace'}

        See Also
        --------
        .font_manager.FontProperties.set_family

        

## OffsetFrom {doc}
Callable helper class for working with `Annotation`.

## OffsetFrom.__init__ {doc}

        Parameters
        ----------
        artist : `.Artist` or `.BboxBase` or `.Transform`
            The object to compute the offset from.

        ref_coord : (float, float)
            If *artist* is an `.Artist` or `.BboxBase`, this values is
            the location to of the offset origin in fractions of the
            *artist* bounding box.

            If *artist* is a transform, the offset origin is the
            transform applied to this value.

        unit : {'points, 'pixels'}, default: 'points'
            The screen units to use (pixels or points) for the offset input.
        

## OffsetFrom.set_unit {doc}

        Set the unit for input to the transform used by ``__call__``.

        Parameters
        ----------
        unit : {'points', 'pixels'}
        

## OffsetFrom.get_unit {doc}
Return the unit for input to the transform used by ``__call__``.

## OffsetFrom.__call__ {doc}

        Return the offset transform.

        Parameters
        ----------
        renderer : `RendererBase`
            The renderer to use to compute the offset

        Returns
        -------
        `Transform`
            Maps (x, y) in pixel or point units to screen units
            relative to the given artist.
        

## _AnnotationBase._get_xy_transform#if:bbox_name == "figure" {lead}
if unit is offset-like

## _AnnotationBase._get_xy_transform#if:bbox_name == "figure"/elif:bbox_name == "axes" {post}
elif bbox_name == "bbox":
    if bbox is None:
        raise RuntimeError("bbox is specified as a coordinate but "
                           "never set")
    bbox0 = self._get_bbox(renderer, bbox)

## _AnnotationBase._get_xy_transform#if:xy0 is not None/assign:ref_x, ref_y {lead}
reference x, y in display coordinate

## _AnnotationBase._get_xy_transform#if:xy0 is not None/if:unit == "points"/assign:dpp {lead}
dots per points

## _AnnotationBase._get_ref_xy {doc}

        Return x, y (in display coordinates) that is to be used for a reference
        of any offset coordinate.
        

## _AnnotationBase.set_annotation_clip {lead}
def _get_bbox(self, renderer):
    if hasattr(bbox, "bounds"):
        return bbox
    elif hasattr(bbox, "get_window_extent"):
        bbox = bbox.get_window_extent()
        return bbox
    else:
        raise ValueError("A bbox instance is expected but got %s" %
                         str(bbox))

## _AnnotationBase.set_annotation_clip {doc}

        Set the annotation's clipping behavior.

        Parameters
        ----------
        b : bool or None
            - True: The annotation will be clipped when ``self.xy`` is
              outside the axes.
            - False: The annotation will always be drawn.
            - None: The annotation will be clipped when ``self.xy`` is
              outside the axes and ``self.xycoords == "data"``.
        

## _AnnotationBase.get_annotation_clip {doc}

        Return the annotation's clipping behavior.

        See `set_annotation_clip` for the meaning of return values.
        

## _AnnotationBase._get_position_xy {doc}
Return the pixel position of the annotated point.

## _AnnotationBase._check_xy {doc}
Check whether the annotation at *xy_pixel* should be drawn.

## _AnnotationBase._check_xy#if:b or (b is None and self.xycoords == "data")/assign:xy_pixel {lead}
check if self.xy is inside the axes.

## _AnnotationBase.draggable {doc}

        Set whether the annotation is draggable with the mouse.

        Parameters
        ----------
        state : bool or None
            - True or False: set the draggability.
            - None: toggle the draggability.

        Returns
        -------
        DraggableAnnotation or None
            If the annotation is draggable, the corresponding
            `.DraggableAnnotation` helper is returned.
        

## _AnnotationBase.draggable#if:state is None {lead}
if state is None we'll toggle

## Annotation {doc}

    An `.Annotation` is a `.Text` that can refer to a specific position *xy*.
    Optionally an arrow pointing from the text to *xy* can be drawn.

    Attributes
    ----------
    xy
        The annotated position.
    xycoords
        The coordinate system for *xy*.
    arrow_patch
        A `.FancyArrowPatch` to point from *xytext* to *xy*.
    

## Annotation.__init__#if:xytext is None and textcoords is not None and textcoords != xycoords {lead}
warn about wonky input data

## Annotation.__init__#if:textcoords is None {lead}
clean up textcoords and assign default

## Annotation.__init__#if:xytext is None {lead}
cleanup xytext defaults

## Annotation.__init__#if:arrowprops is not None/if:"arrowstyle" in arrowprops/else/for:key in [ 'width', 'headwidth', 'headlength', 'shrink', 'frac'] {lead}
modified YAArrow API to be used with FancyArrowPatch

## Annotation.__init__#call:Text.__init__ {lead}
Must come last, as some kwargs may be propagated to arrow_patch.

## Annotation.xyann~1 {doc}

        The text position.

        See also *xytext* in `.Annotation`.
        

## Annotation.get_anncoords {doc}

        Return the coordinate system to use for `.Annotation.xyann`.

        See also *xycoords* in `.Annotation`.
        

## Annotation.set_anncoords {doc}

        Set the coordinate system to use for `.Annotation.xyann`.

        See also *xycoords* in `.Annotation`.
        

## Annotation.set_figure#if:self.arrow_patch is not None {lead}
docstring inherited

## Annotation.update_positions {doc}

        Update the pixel positions of the annotation text and the arrow patch.
        

## Annotation.update_positions#call:self.set_transform {lead}
generate transformation

## Annotation.update_positions#assign:arrow_end/arg:renderer {trail}
Annotated pos.

## Annotation.update_positions#if:"arrowstyle" not in arrowprops/assign:shrink {lead}
Approximately simulate the YAArrow.

## Annotation.update_positions#if:"arrowstyle" not in arrowprops/assign:stylekw {lead}
NB: ms is in pts

## Annotation.update_positions#if:"arrowstyle" not in arrowprops/assign:xpos {lead}
using YAArrow style:
pick the corner of the text bbox closest to annotated point.

## Annotation.update_positions#assign:arrow_begin {lead}
adjust the starting point of the arrow relative to the textbox.
TODO : Rotation needs to be accounted.

## Annotation.update_positions#call:self.arrow_patch.set_positions {lead}
The arrow is drawn from arrow_begin to arrow_end.  It will be first
clipped by patchA and patchB.  Then it will be shrunk by shrinkA and
shrinkB (in points).  If patchA is not set, self.bbox_patch is used.

## Annotation.draw#if:renderer is not None {lead}
docstring inherited

## Annotation.draw#call:self.update_positions {lead}
Update text positions before `Text.draw` would, so that the
FancyArrowPatch is correctly positioned.

## Annotation.draw#if:self.arrow_patch is not None {trail}
FancyArrowPatch

## Annotation.draw#call:Text.draw {lead}
Draw text, including FancyBboxPatch, after FancyArrowPatch.
Otherwise, a wedge arrowstyle can land partly on top of the Bbox.

## Annotation.get_window_extent#if:not self.get_visible() or not self._check_xy(renderer) {lead}
docstring inherited
This block is the same as in Text.get_window_extent, but we need to
set the renderer before calling update_positions().

## Annotation.get_tightbbox#if:not self._check_xy(renderer) {lead}
docstring inherited
