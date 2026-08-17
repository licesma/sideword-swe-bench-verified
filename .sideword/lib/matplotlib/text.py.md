---
style: numpy
---

## <module> {doc}

Classes for including text in a figure.


## <module>#import:.textpath/item:TextPath {trail}
Unused, but imported by others.

## _wrap_text {doc}
Temporarily inserts newlines to the text if the wrap option is enabled.
    

## get_rotation {lead}
Extracted from Text's method to serve as a function

## get_rotation {doc}

    Return the text angle as float between 0 and 360 degrees.

    *rotation* may be 'horizontal', 'vertical', or a numeric value in degrees.
    

## _get_textbox {doc}

    Calculate the bounding box of the text. Unlike
    :meth:`matplotlib.text.Text.get_extents` method, The bbox size of
    the text before the rotation is calculated.
    

## _get_textbox#param:text {post}
TODO : This function may move into the Text class as a method. As a
matter of fact, The information from the _get_textbox function
should be available during the Text._get_layout() call, which is
called within the _get_textbox. So, it would better to move this
function as a method with some refactoring of _get_layout method.

## Text {doc}
Handle storing and drawing of text in window or data coordinates.

## Text.__init__#param:color {trail}
defaults to rc params

## Text.__init__#param:fontproperties {trail}
defaults to FontProperties()

## Text.__init__#param:usetex {trail}
defaults to rcParams['text.usetex']

## Text.__init__ {doc}

        Create a `.Text` instance at *x*, *y* with string *text*.

        Valid kwargs are
        %(Text)s
        

## Text._bbox_patch {trail}
a FancyBboxPatch instance

## Text.__init__#if:linespacing is None/assign:linespacing {trail}
Maybe use rcParam later.

## Text.update {doc}

        Update properties from a dictionary.
        

## Text.update#assign:sentinel {lead}
Update bbox last, as it depends on font properties.

## Text.update#assign:sentinel {trail}
bbox can be None, so use another sentinel.

## Text.__getstate__#assign:d['_renderer'] {lead}
remove the cached _renderer (if it exists)

## Text.contains {doc}
Test whether the mouse event occurred in the patch.

        In the case of text, a hit is true anywhere in the
        axis-aligned bounding-box containing the text.

        Returns
        -------
        bool : bool
        

## Text.contains#if:self._bbox_patch {lead}
if the text has a surrounding patch, also check containment for it,
and merge the results with the results for the text.

## Text._get_xy_display {doc}

        Get the (possibly unit converted) transformed x, y in display coords.
        

## Text.get_rotation {doc}
Return the text angle as float in degrees.

## Text.get_rotation#return/arg:self._rotation {trail}
string_or_number -> number

## Text.set_rotation_mode {doc}

        Set text rotation mode.

        Parameters
        ----------
        m : {None, 'default', 'anchor'}
            If ``None`` or ``"default"``, the text will be first rotated, then
            aligned according to their horizontal and vertical alignments.  If
            ``"anchor"``, then alignment occurs before rotation.
        

## Text.get_rotation_mode {doc}
Get the text rotation mode.

## Text.update_from {doc}
Copy properties from other to self.

## Text._get_layout {doc}

        return the extent (bbox) of the text together with
        multiple-alignment information. Note that it returns an extent
        of a rotated text when necessary.
        

## Text._get_layout#assign:lines/arg:"\n" {trail}
Ensures lines is not empty.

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
now rotate the positions around the first x,y position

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
position in Text, and dash position in TextWithDash:

## Text._draw_bbox {doc}

        Update the location and size of the bbox (`.patches.FancyBboxPatch`),
        and draw.
        

## Text.set_clip_box#call:super().set_clip_box {lead}
docstring inherited.

## Text.set_clip_path#call:super().set_clip_path {lead}
docstring inherited.

## Text.set_clip_on#call:super().set_clip_on {lead}
docstring inherited.

## Text.get_wrap {doc}
Return the wrapping state for the text.

## Text.set_wrap {doc}
Set the wrapping state for the text.

        Parameters
        ----------
        wrap : bool
        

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

        Return a copy of the text with new lines added, so that
        the text is wrapped relative to the parent figure.
        

## Text._get_wrapped_text#if:self.get_usetex() {lead}
Not fit to handle breaking up latex syntax correctly, so
ignore latex for now.

## Text._get_wrapped_text#assign:line_width {lead}
Build the line incrementally, for a more accurate measure of length

## Text._get_wrapped_text#for:word in self.get_text().split(' ')/assign:sub_words {lead}
New lines in the user's test need to force a split, so that it's
not using the longest current line width in the line being built

## Text._get_wrapped_text#for:word in self.get_text().split(' ')/for:i in range(len(sub_words))/if:current_width > line_width or i > 0 {lead}
Split long lines, and each newline found in the current word

## Text.draw {doc}

        Draws the `.Text` object to the given *renderer*.
        

## Text.draw#with:_wrap_text(self)/assign:posx {lead}
don't use textobj.get_position here, which refers to text
position in Text, and dash position in TextWithDash:

## Text.draw#with:_wrap_text(self)/if:textobj._bbox_patch {lead}
draw the FancyBboxPatch

## Text.get_color {doc}
Return the color of the text

## Text.get_fontproperties {doc}
Return the `.font_manager.FontProperties` object

## Text.get_fontfamily {doc}

        Return the list of font families used for font lookup

        See Also
        --------
        .font_manager.FontProperties.get_family
        

## Text.get_fontname {doc}

        Return the font name as string

        See Also
        --------
        .font_manager.FontProperties.get_name
        

## Text.get_fontstyle {doc}

        Return the font style as string

        See Also
        --------
        .font_manager.FontProperties.get_style
        

## Text.get_fontsize {doc}

        Return the font size as integer

        See Also
        --------
        .font_manager.FontProperties.get_size_in_points
        

## Text.get_fontvariant {doc}

        Return the font variant as a string

        See Also
        --------
        .font_manager.FontProperties.get_variant
        

## Text.get_fontweight {doc}

        Get the font weight as string or number

        See Also
        --------
        .font_manager.FontProperties.get_weight
        

## Text.get_stretch {doc}

        Get the font stretch as a string or number

        See Also
        --------
        .font_manager.FontProperties.get_stretch
        

## Text.get_horizontalalignment {doc}

        Return the horizontal alignment as string.  Will be one of
        'left', 'center' or 'right'.
        

## Text.get_unitless_position {doc}
Return the unitless position of the text as a tuple (*x*, *y*)

## Text.get_unitless_position#assign:x {lead}
This will get the position with all unit information stripped away.
This is here for convenience since it is done in several locations.

## Text.get_position {doc}
Return the position of the text as a tuple (*x*, *y*)

## Text.get_position#return {lead}
This should return the same data (possible unitized) as was
specified with 'set_x' and 'set_y'.

## Text.get_prop_tup {doc}

        Return a hashable tuple of properties.

        Not intended to be human readable, but useful for backends who
        want to cache derived information about text (e.g., layouts) and
        need to know if the text has changed.
        

## Text.get_text {doc}
Get the text as string

## Text.get_verticalalignment {doc}

        Return the vertical alignment as string.  Will be one of
        'top', 'center', 'bottom' or 'baseline'.
        

## Text.get_window_extent {doc}

        Return the `Bbox` bounding the text, in display units.

        In addition to being used internally, this is useful for specifying
        clickable regions in a png file on a web page.

        Parameters
        ----------
        renderer : Renderer, optional
            A renderer is needed to compute the bounding box.  If the artist
            has already been drawn, the renderer is cached; thus, it is only
            necessary to pass this argument when calling `get_window_extent`
            before the first `draw`.  In practice, it is usually easier to
            trigger a draw first (e.g. by saving the figure).

        dpi : float, optional
            The dpi value for computing the bbox, defaults to
            ``self.figure.dpi`` (*not* the renderer dpi); should be set e.g. if
            to match regions with a figure saved with a custom dpi value.
        

## Text.get_window_extent#if:not self.get_visible() {lead}
return _unit_box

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
        

## Text.set_color#try {lead}
Make sure it is hashable, or get_prop_tup will fail.

## Text.set_horizontalalignment {doc}

        Set the horizontal alignment to one of

        Parameters
        ----------
        align : {'center', 'right', 'left'}
        

## Text.set_multialignment {doc}

        Set the alignment for multiple lines layout.  The layout of the
        bounding box of all the lines is determined by the horizontalalignment
        and verticalalignment properties, but the multiline text within that
        box can be

        Parameters
        ----------
        align : {'left', 'right', 'center'}
        

## Text.set_linespacing {doc}

        Set the line spacing as a multiple of the font size.
        Default is 1.2.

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

        Set the font variant, either 'normal' or 'small-caps'.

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

        Set the font size.  May be either a size string, relative to
        the default font size, or an absolute font size in points.

        Parameters
        ----------
        fontsize : {size in points, 'xx-small', 'x-small', 'small', 'medium', \
'large', 'x-large', 'xx-large'}

        See Also
        --------
        .font_manager.FontProperties.set_size
        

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
        s : {angle in degrees, 'vertical', 'horizontal'}
        

## Text.set_verticalalignment {doc}

        Set the vertical alignment

        Parameters
        ----------
        align : {'center', 'top', 'bottom', 'baseline', 'center_baseline'}
        

## Text.set_text {doc}

        Set the text string *s*.

        It may contain newlines (``\\n``) or math in LaTeX syntax.

        Parameters
        ----------
        s : object
            Any object gets converted to its `str`, except ``None`` which
            becomes ``''``.
        

## Text.is_math_text {doc}

        Returns a cleaned string and a boolean flag.
        The flag indicates if the given string *s* contains any mathtext,
        determined by counting unescaped dollar signs. If no mathtext
        is present, the cleaned string has its dollar signs unescaped.
        If usetex is on, the flag always has the value "TeX".
        

## Text.is_math_text#if:usetex is None {lead}
Did we find an even number of non-escaped dollar signs?
If so, treat is as math text.

## Text._preprocess_math {doc}

        Return the string *s* after mathtext preprocessing, and the kind of
        mathtext support needed.

        - If *self* is configured to use TeX, return *s* unchanged except that
          a single space gets escaped, and the flag "TeX".
        - Otherwise, if *s* is mathtext (has an even number of unescaped dollar
          signs), return *s* and the flag True.
        - Otherwise, return *s* with dollar signs unescaped, and the flag
          False.
        

## Text.set_fontproperties {doc}

        Set the font properties that control the text.

        Parameters
        ----------
        fp : `.font_manager.FontProperties`
        

## Text.set_usetex {doc}

        Parameters
        ----------
        usetex : bool or None
            Whether to render using TeX, ``None`` means to use
            :rc:`text.usetex`.
        

## Text.get_usetex {doc}
Return whether this `Text` object uses TeX for rendering.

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

        

## TextWithDash {doc}

    This is basically a :class:`~matplotlib.text.Text` with a dash
    (drawn with a :class:`~matplotlib.lines.Line2D`) before/after
    it. It is intended to be a drop-in replacement for
    :class:`~matplotlib.text.Text`, and should behave identically to
    it when *dashlength* = 0.0.

    The dash always comes between the point specified by
    :meth:`~matplotlib.text.Text.set_position` and the text. When a
    dash exists, the text alignment arguments (*horizontalalignment*,
    *verticalalignment*) are ignored.

    *dashlength* is the length of the dash in canvas units.
    (default = 0.0).

    *dashdirection* is one of 0 or 1, where 0 draws the dash after the
    text and 1 before.  (default = 0).

    *dashrotation* specifies the rotation of the dash, and should
    generally stay *None*. In this case
    :meth:`~matplotlib.text.TextWithDash.get_dashrotation` returns
    :meth:`~matplotlib.text.Text.get_rotation`.  (i.e., the dash takes
    its rotation from the text's rotation). Because the text center is
    projected onto the dash, major deviations in the rotation cause
    what may be considered visually unappealing results.
    (default = *None*)

    *dashpad* is a padding length to add (or subtract) space
    between the text and the dash, in canvas units.
    (default = 3)

    *dashpush* "pushes" the dash and text away from the point
    specified by :meth:`~matplotlib.text.Text.set_position` by the
    amount in canvas units.  (default = 0)

    .. note::

        The alignment of the two objects is based on the bounding box
        of the :class:`~matplotlib.text.Text`, as obtained by
        :meth:`~matplotlib.artist.Artist.get_window_extent`.  This, in
        turn, appears to depend on the font metrics as given by the
        rendering backend. Hence the quality of the "centering" of the
        label text with respect to the dash varies depending on the
        backend used.

    .. note::

        I'm not sure that I got the
        :meth:`~matplotlib.text.TextWithDash.get_window_extent` right,
        or whether that's sufficient for providing the object bounding
        box.

    

## TextWithDash.__init__#param:color {trail}
defaults to rc params

## TextWithDash.__init__#param:fontproperties {trail}
defaults to FontProperties()

## TextWithDash.dashline {lead}
The position (x,y) values for text and dashline
are bogus as given in the instantiation; they will
be set correctly by update_coords() in draw()

## TextWithDash._dashpush {post}
self.set_bbox(dict(pad=0))

## TextWithDash.get_unitless_position {doc}
Return the unitless position of the text as a tuple (*x*, *y*)

## TextWithDash.get_unitless_position#assign:x {lead}
This will get the position with all unit information stripped away.
This is here for convenience since it is done in several locations.

## TextWithDash.get_position {doc}
Return the position of the text as a tuple (*x*, *y*)

## TextWithDash.get_position#return {lead}
This should return the same data (possibly unitized) as was
specified with set_x and set_y

## TextWithDash.get_prop_tup {doc}

        Return a hashable tuple of properties.

        Not intended to be human readable, but useful for backends who
        want to cache derived information about text (e.g., layouts) and
        need to know if the text has changed.
        

## TextWithDash.draw {doc}

        Draw the :class:`TextWithDash` object to the given *renderer*.
        

## TextWithDash.update_coords {doc}

        Computes the actual *x*, *y* coordinates for text based on the
        input *x*, *y* and the *dashlength*. Since the rotation is
        with respect to the actual canvas's coordinates we need to map
        back and forth.
        

## TextWithDash.update_coords#if:dashlength == 0.0 {lead}
Shortcircuit this process if we don't have a dash

## TextWithDash.update_coords#assign:cxy {lead}
Compute the dash end points
The 'c' prefix is for canvas coordinates

## TextWithDash.update_coords#assign:we~1 {lead}
We now need to extend this vector out to
the center of the text area.
The basic problem here is that we're "rotating"
two separate objects but want it to appear as
if they're rotated together.
This is made non-trivial because of the
interaction between text rotation and alignment -
text alignment is based on the bbox after rotation.
We reset/force both alignments to 'center'
so we can do something relatively reasonable.
There's probably a better way to do this by
embedding all this in the object's transformations,
but I don't grok the transformation stuff
well enough yet.

## TextWithDash.update_coords#if:sin_theta == 0.0 {lead}
Watch for zeros

## TextWithDash.update_coords#assign:we~2 {lead}
Now set the window extent
I'm not at all sure this is the right way to do this.

## TextWithDash.update_coords#call:Text.set_horizontalalignment {lead}
Finally, make text align center

## TextWithDash.get_window_extent {doc}

        Return a :class:`~matplotlib.transforms.Bbox` object bounding
        the text, in display units.

        In addition to being used internally, this is useful for
        specifying clickable regions in a png file on a web page.

        *renderer* defaults to the _renderer attribute of the text
        object.  This is not assigned until the first execution of
        :meth:`draw`, so you must use this kwarg if you want
        to call :meth:`get_window_extent` prior to the first
        :meth:`draw`.  For getting web page regions, it is
        simpler to call the method after saving the figure.
        

## TextWithDash.get_dashlength {doc}

        Get the length of the dash.
        

## TextWithDash.set_dashlength {doc}

        Set the length of the dash, in canvas units.

        Parameters
        ----------
        dl : float
        

## TextWithDash.get_dashdirection {doc}

        Get the direction dash.  1 is before the text and 0 is after.
        

## TextWithDash.set_dashdirection {doc}

        Set the direction of the dash following the text.  1 is before the text
        and 0 is after. The default is 0, which is what you'd want for the
        typical case of ticks below and on the left of the figure.

        Parameters
        ----------
        dd : int (1 is before, 0 is after)
        

## TextWithDash.get_dashrotation {doc}

        Get the rotation of the dash in degrees.
        

## TextWithDash.set_dashrotation {doc}

        Set the rotation of the dash, in degrees.

        Parameters
        ----------
        dr : float
        

## TextWithDash.get_dashpad {doc}

        Get the extra spacing between the dash and the text, in canvas units.
        

## TextWithDash.set_dashpad {doc}

        Set the "pad" of the TextWithDash, which is the extra spacing
        between the dash and the text, in canvas units.

        Parameters
        ----------
        dp : float
        

## TextWithDash.get_dashpush {doc}

        Get the extra spacing between the dash and the specified text
        position, in canvas units.
        

## TextWithDash.set_dashpush {doc}

        Set the "push" of the TextWithDash, which is the extra spacing between
        the beginning of the dash and the specified position.

        Parameters
        ----------
        dp : float
        

## TextWithDash.set_position {doc}

        Set the (*x*, *y*) position of the :class:`TextWithDash`.

        Parameters
        ----------
        xy : (float, float)
        

## TextWithDash.set_x {doc}

        Set the *x* position of the :class:`TextWithDash`.

        Parameters
        ----------
        x : float
        

## TextWithDash.set_y {doc}

        Set the *y* position of the :class:`TextWithDash`.

        Parameters
        ----------
        y : float
        

## TextWithDash.set_transform {doc}

        Set the :class:`matplotlib.transforms.Transform` instance used
        by this artist.

        Parameters
        ----------
        t : matplotlib.transforms.Transform
        

## TextWithDash.get_figure {doc}
return the figure instance the artist belongs to

## TextWithDash.set_figure {doc}

        Set the figure instance the artist belongs to.

        Parameters
        ----------
        fig : matplotlib.figure.Figure
        

## OffsetFrom {doc}
Callable helper class for working with `Annotation`

## OffsetFrom.__init__ {doc}

        Parameters
        ----------
        artist : `Artist`, `BboxBase`, or `Transform`
            The object to compute the offset from.

        ref_coord : length 2 sequence
            If `artist` is an `Artist` or `BboxBase`, this values is
            the location to of the offset origin in fractions of the
            `artist` bounding box.

            If `artist` is a transform, the offset origin is the
            transform applied to this value.

        unit : {'points, 'pixels'}
            The screen units to use (pixels or points) for the offset
            input.

        

## OffsetFrom.set_unit {doc}

        The unit for input to the transform used by ``__call__``

        Parameters
        ----------
        unit : {'points', 'pixels'}
        

## OffsetFrom.get_unit {doc}
The unit for input to the transform used by ``__call__``

## OffsetFrom.__call__ {doc}

        Return the offset transform.

        Parameters
        ----------
        renderer : `RendererBase`
            The renderer to use to compute the offset

        Returns
        -------
        transform : `Transform`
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

        return x, y (in display coordinate) that is to be used for a reference
        of any offset coordinate
        

## _AnnotationBase._get_ref_xy#if:isinstance(self.xycoords, tuple)/else {post}
raise RuntimeError("must be defined by the derived class")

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

        set *annotation_clip* attribute.

          * True: the annotation will only be drawn when self.xy is inside
                  the axes.
          * False: the annotation will always be drawn regardless of its
                   position.
          * None: the self.xy will be checked only if *xycoords* is "data"
        

## _AnnotationBase.get_annotation_clip {doc}

        Return *annotation_clip* attribute.
        See :meth:`set_annotation_clip` for the meaning of return values.
        

## _AnnotationBase._get_position_xy {doc}
Return the pixel position of the annotated point.

## _AnnotationBase._check_xy {doc}

        given the xy pixel coordinate, check if the annotation need to
        be drawn.
        

## _AnnotationBase._check_xy#if:b or (b is None and self.xycoords == "data")/if:not self.axes.contains_point(xy_pixel) {lead}
check if self.xy is inside the axes.

## _AnnotationBase.draggable {doc}

        Set the draggable state -- if state is

          * None : toggle the current state

          * True : turn draggable on

          * False : turn draggable off

        If draggable is on, you can drag the annotation on the canvas with
        the mouse.  The DraggableAnnotation helper instance is returned if
        draggable is on.
        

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

## Annotation.__init__#if:arrowprops is not None/if:"arrowstyle" in arrowprops/else/assign:shapekeys {lead}
modified YAArrow API to be used with FancyArrowPatch

## Annotation.__init__#if:arrowprops is not None/if:"arrowstyle" in arrowprops/else/for:key, val in self.arrowprops.items()/if:key not in shapekeys/assign:arrowprops[key] {trail}
basic Patch properties

## Annotation.xyann~1 {doc}

        The the text position.

        See also *xytext* in `.Annotation`.
        

## Annotation.anncoords~1 {doc}
The coordinate system to use for `.Annotation.xyann`.

## Annotation.update_positions {doc}
Update the pixel positions of the annotated point and the text.

## Annotation._update_position_xytext {doc}

        Update the pixel positions of the annotation text and the arrow patch.
        

## Annotation._update_position_xytext#call:self.set_transform {lead}
generate transformation,

## Annotation._update_position_xytext#if:self.arrowprops is not None/if:"arrowstyle" not in d/assign:shrink {lead}
Approximately simulate the YAArrow.
Pop its kwargs:

## Annotation._update_position_xytext#if:self.arrowprops is not None/if:"arrowstyle" not in d/assign:frac {lead}
Ignore frac--it is useless.

## Annotation._update_position_xytext#if:self.arrowprops is not None/if:"arrowstyle" not in d/assign:stylekw {lead}
NB: ms is in pts

## Annotation._update_position_xytext#if:self.arrowprops is not None/if:"arrowstyle" not in d/assign:xpos {lead}
using YAArrow style:
pick the x,y corner of the text bbox closest to point
annotated

## Annotation._update_position_xytext#if:self.arrowprops is not None/assign:relpos {lead}
adjust the starting point of the arrow relative to
the textbox.
TODO : Rotation needs to be accounted.

## Annotation._update_position_xytext#if:self.arrowprops is not None/call:self.arrow_patch.set_positions {lead}
The arrow will be drawn from (ox0, oy0) to (ox1,
oy1). It will be first clipped by patchA and patchB.
Then it will be shrunk by shrinkA and shrinkB
(in points). If patch A is not set, self.bbox_patch
is used.

## Annotation.draw {doc}

        Draw the :class:`Annotation` object to the given *renderer*.
        

## Annotation.draw#if:self.arrow_patch is not None {trail}
FancyArrowPatch

## Annotation.draw#call:Text.draw {lead}
Draw text, including FancyBboxPatch, after FancyArrowPatch.
Otherwise, a wedge arrowstyle can land partly on top of the Bbox.

## Annotation.get_window_extent {doc}

        Return the `Bbox` bounding the text and arrow, in display units.

        Parameters
        ----------
        renderer : Renderer, optional
            A renderer is needed to compute the bounding box.  If the artist
            has already been drawn, the renderer is cached; thus, it is only
            necessary to pass this argument when calling `get_window_extent`
            before the first `draw`.  In practice, it is usually easier to
            trigger a draw first (e.g. by saving the figure).
        

## Annotation.get_window_extent#if:not self.get_visible() {lead}
This block is the same as in Text.get_window_extent, but we need to
set the renderer before calling update_positions().
