---
style: numpy
---

## <module> {doc}

Container classes for `.Artist`\s.

`OffsetBox`
    The base of all container artists defined in this module.

`AnchoredOffsetbox`, `AnchoredText`
    Anchor and align an arbitrary `.Artist` or a text relative to the parent
    axes or a specific anchor point.

`DrawingArea`
    A container with fixed width and height. Children have a fixed position
    inside the container and may be clipped.

`HPacker`, `VPacker`
    Containers for layouting their children vertically or horizontally.

`PaddedBox`
    A container to add a padding around an `.Artist`.

`TextArea`
    Contains a single `.Text` instance.


## _compat_get_offset {doc}

    Decorator for the get_offset method of OffsetBox and subclasses, that
    allows supporting both the new signature (self, bbox, renderer) and the old
    signature (self, width, height, xdescent, ydescent, renderer).
    

## _bbox_artist {lead}
for debugging use

## _get_packed_offsets {doc}

    Pack boxes specified by their *widths*.

    For simplicity of the description, the terminology used here assumes a
    horizontal layout, but the function works equally for a vertical layout.

    There are three packing *mode*\s:

    - 'fixed': The elements are packed tight to the left with a spacing of
      *sep* in between. If *total* is *None* the returned total will be the
      right edge of the last box. A non-*None* total will be passed unchecked
      to the output. In particular this means that right edge of the last
      box may be further to the right than the returned total.

    - 'expand': Distribute the boxes with equal spacing so that the left edge
      of the first box is at 0, and the right edge of the last box is at
      *total*. The parameter *sep* is ignored in this mode. A total of *None*
      is accepted and considered equal to 1. The total is returned unchanged
      (except for the conversion *None* to 1). If the total is smaller than
      the sum of the widths, the laid out boxes will overlap.

    - 'equal': If *total* is given, the total space is divided in N equal
      ranges and each box is left-aligned within its subspace.
      Otherwise (*total* is *None*), *sep* must be provided and each box is
      left-aligned in its subspace of width ``(max(widths) + sep)``. The
      total width is then calculated to be ``N * (max(widths) + sep)``.

    Parameters
    ----------
    widths : list of float
        Widths of boxes to be packed.
    total : float or None
        Intended total length. *None* if not used.
    sep : float
        Spacing between boxes.
    mode : {'fixed', 'expand', 'equal'}
        The packing mode.

    Returns
    -------
    total : float
        The total width needed to accommodate the laid out boxes.
    offsets : array of float
        The left offsets of the boxes.
    

## _get_packed_offsets#if:mode == "fixed"/elif:mode == "expand"/if:total is None {lead}
This is a bit of a hack to avoid a TypeError when *total*
is None and used in conjugation with tight layout.

## _get_aligned_offsets {doc}

    Align boxes each specified by their ``(y0, y1)`` spans.

    For simplicity of the description, the terminology used here assumes a
    horizontal layout (i.e., vertical alignment), but the function works
    equally for a vertical layout.

    Parameters
    ----------
    yspans
        List of (y0, y1) spans of boxes to be aligned.
    height : float or None
        Intended total height. If None, the maximum of the heights
        (``y1 - y0``) in *yspans* is used.
    align : {'baseline', 'left', 'top', 'right', 'bottom', 'center'}
        The alignment anchor of the boxes.

    Returns
    -------
    (y0, y1)
        y range spanned by the packing.  If a *height* was originally passed
        in, then for all alignments other than "baseline", a span of ``(0,
        height)`` is used without checking that it is actually large enough).
    descent
        The descent of the packing.
    offsets
        The bottom offsets of the boxes.
    

## OffsetBox {doc}

    The OffsetBox is a simple container artist.

    The child artists are meant to be drawn at a relative position to its
    parent.

    Being an artist itself, all parameters are passed on to `.Artist`.
    

## OffsetBox.__init__#call:self.set_clip_on {lead}
Clipping has not been implemented in the OffsetBox family, so
disable the clip flag for consistency. It can always be turned back
on to zero effect.

## OffsetBox.set_figure {doc}

        Set the `.Figure` for the `.OffsetBox` and all its children.

        Parameters
        ----------
        fig : `~matplotlib.figure.Figure`
        

## OffsetBox.axes#call:martist.Artist.axes.fset {lead}
TODO deal with this better

## OffsetBox.contains {doc}

        Delegate the mouse event contains-check to the children.

        As a container, the `.OffsetBox` does not respond itself to
        mouseevents.

        Parameters
        ----------
        mouseevent : `matplotlib.backend_bases.MouseEvent`

        Returns
        -------
        contains : bool
            Whether any values are within the radius.
        details : dict
            An artist-specific dictionary of details of the event context,
            such as which points are contained in the pick radius. See the
            individual Artist subclasses for details.

        See Also
        --------
        .Artist.contains
        

## OffsetBox.set_offset {doc}

        Set the offset.

        Parameters
        ----------
        xy : (float, float) or callable
            The (x, y) coordinates of the offset in display units. These can
            either be given explicitly as a tuple (x, y), or by providing a
            function that converts the extent into the offset. This function
            must have the signature::

                def offset(width, height, xdescent, ydescent, renderer) \
-> (float, float)
        

## OffsetBox.get_offset {doc}

        Return the offset as a tuple (x, y).

        The extent parameters have to be provided to handle the case where the
        offset is dynamically determined by a callable (see
        `~.OffsetBox.set_offset`).

        Parameters
        ----------
        bbox : `.Bbox`
        renderer : `.RendererBase` subclass
        

## OffsetBox.set_width {doc}

        Set the width of the box.

        Parameters
        ----------
        width : float
        

## OffsetBox.set_height {doc}

        Set the height of the box.

        Parameters
        ----------
        height : float
        

## OffsetBox.get_visible_children {doc}
Return a list of the visible child `.Artist`\s.

## OffsetBox.get_children {doc}
Return a list of the child `.Artist`\s.

## OffsetBox._get_bbox_and_child_offsets {doc}

        Return the bbox of the offsetbox and the child offsets.

        The bbox should satisfy ``x0 <= x1 and y0 <= y1``.

        Parameters
        ----------
        renderer : `.RendererBase` subclass

        Returns
        -------
        bbox
        list of (xoffset, yoffset) pairs
        

## OffsetBox.get_bbox {doc}
Return the bbox of the offsetbox, ignoring parent offsets.

## OffsetBox.get_extent_offsets {doc}

        Update offset of the children and return the extent of the box.

        Parameters
        ----------
        renderer : `.RendererBase` subclass

        Returns
        -------
        width
        height
        xdescent
        ydescent
        list of (xoffset, yoffset) pairs
        

## OffsetBox.get_extent {doc}
Return a tuple ``width, height, xdescent, ydescent`` of the box.

## OffsetBox.get_window_extent#if:renderer is None {lead}
docstring inherited

## OffsetBox.get_window_extent#try {trail}
Some subclasses redefine get_offset to take no args.

## OffsetBox.draw {doc}

        Update the location of children if necessary and draw them
        to the given *renderer*.
        

## PackerBase.__init__ {doc}

        Parameters
        ----------
        pad : float, default: 0.0
            The boundary padding in points.

        sep : float, default: 0.0
            The spacing between items in points.

        width, height : float, optional
            Width and height of the container box in pixels, calculated if
            *None*.

        align : {'top', 'bottom', 'left', 'right', 'center', 'baseline'}, \
default: 'baseline'
            Alignment of boxes.

        mode : {'fixed', 'expand', 'equal'}, default: 'fixed'
            The packing mode.

            - 'fixed' packs the given `.Artist`\\s tight with *sep* spacing.
            - 'expand' uses the maximal available space to distribute the
              artists with equal spacing in between.
            - 'equal': Each artist an equal fraction of the available space
              and is left-aligned (or top-aligned) therein.

        children : list of `.Artist`
            The artists to pack.

        Notes
        -----
        *pad* and *sep* are in points and will be scaled with the renderer
        dpi, while *width* and *height* are in pixels.
        

## VPacker {doc}

    VPacker packs its children vertically, automatically adjusting their
    relative positions at draw time.
    

## VPacker._get_bbox_and_child_offsets#assign:dpicor {lead}
docstring inherited

## HPacker {doc}

    HPacker packs its children horizontally, automatically adjusting their
    relative positions at draw time.
    

## HPacker._get_bbox_and_child_offsets#assign:dpicor {lead}
docstring inherited

## PaddedBox {doc}

    A container to add a padding around an `.Artist`.

    The `.PaddedBox` contains a `.FancyBboxPatch` that is used to visualize
    it when rendering.
    

## PaddedBox.__init__ {doc}

        Parameters
        ----------
        child : `~matplotlib.artist.Artist`
            The contained `.Artist`.
        pad : float, default: 0.0
            The padding in points. This will be scaled with the renderer dpi.
            In contrast, *width* and *height* are in *pixels* and thus not
            scaled.
        draw_frame : bool
            Whether to draw the contained `.FancyBboxPatch`.
        patch_attrs : dict or None
            Additional parameters passed to the contained `.FancyBboxPatch`.
        

## PaddedBox.patch#arg:mutation_scale {trail}
self.prop.get_size_in_points(),

## PaddedBox._get_bbox_and_child_offsets#assign:pad {lead}
docstring inherited.

## PaddedBox.draw#assign:bbox, offsets {lead}
docstring inherited

## PaddedBox.draw_frame#call:self.update_frame {lead}
update the location and size of the legend

## DrawingArea {doc}

    The DrawingArea can contain any Artist as a child. The DrawingArea
    has a fixed width and height. The position of children relative to
    the parent is fixed. The children can be clipped at the
    boundaries of the parent.
    

## DrawingArea.__init__ {doc}

        Parameters
        ----------
        width, height : float
            Width and height of the container box.
        xdescent, ydescent : float
            Descent of the box in x- and y-direction.
        clip : bool
            Whether to clip the children to the box.
        

## DrawingArea.clip_children~1 {doc}

        If the children of this DrawingArea should be clipped
        by DrawingArea bounding box.
        

## DrawingArea.get_transform {doc}

        Return the `~matplotlib.transforms.Transform` applied to the children.
        

## DrawingArea.set_transform {doc}

        set_transform is ignored.
        

## DrawingArea.set_offset {doc}

        Set the offset of the container.

        Parameters
        ----------
        xy : (float, float)
            The (x, y) coordinates of the offset in display units.
        

## DrawingArea.get_offset {doc}
Return offset of the container.

## DrawingArea.get_bbox#assign:dpi_cor {lead}
docstring inherited

## DrawingArea.add_artist {doc}
Add an `.Artist` to the container box.

## DrawingArea.draw#param:self {post}
docstring inherited

## DrawingArea.draw#assign:tpath {lead}
At this point the DrawingArea has a transform
to the display space so the path created is
good for clipping children

## TextArea {doc}

    The TextArea is a container artist for a single Text instance.

    The text is placed at (0, 0) with baseline+left alignment, by default. The
    width and height of the TextArea instance is the width and height of its
    child text.
    

## TextArea.__init__ {doc}

        Parameters
        ----------
        s : str
            The text to be displayed.
        textprops : dict, default: {}
            Dictionary of keyword parameters to be passed to the `.Text`
            instance in the TextArea.
        multilinebaseline : bool, default: False
            Whether the baseline for multiline text is adjusted so that it
            is (approximately) center-aligned with single-line text.
        

## TextArea.set_text {doc}
Set the text of this area as a string.

## TextArea.get_text {doc}
Return the string representation of this area's text.

## TextArea.set_multilinebaseline {doc}

        Set multilinebaseline.

        If True, the baseline for multiline text is adjusted so that it is
        (approximately) center-aligned with single-line text.  This is used
        e.g. by the legend implementation so that single-line labels are
        baseline-aligned, but multiline labels are "center"-aligned with them.
        

## TextArea.get_multilinebaseline {doc}

        Get multilinebaseline.
        

## TextArea.set_transform {doc}

        set_transform is ignored.
        

## TextArea.set_offset {doc}

        Set the offset of the container.

        Parameters
        ----------
        xy : (float, float)
            The (x, y) coordinates of the offset in display units.
        

## TextArea.get_offset {doc}
Return offset of the container.

## TextArea.get_bbox#if:len(info) > 1 and self._multilinebaseline/else {trail}
single line

## TextArea.draw#call:self._text.draw {lead}
docstring inherited

## AuxTransformBox {doc}

    Offset Box with the aux_transform. Its children will be
    transformed with the aux_transform first then will be
    offsetted. The absolute coordinate of the aux_transform is meaning
    as it will be automatically adjust so that the left-lower corner
    of the bounding box of children will be set to (0, 0) before the
    offset transform.

    It is similar to drawing area, except that the extent of the box
    is not predetermined but calculated from the window extent of its
    children. Furthermore, the extent of the children will be
    calculated in the transformed coordinate.
    

## AuxTransformBox.ref_offset_transform {lead}
ref_offset_transform makes offset_transform always relative to the
lower-left corner of the bbox of its children.

## AuxTransformBox.add_artist {doc}
Add an `.Artist` to the container box.

## AuxTransformBox.get_transform {doc}

        Return the :class:`~matplotlib.transforms.Transform` applied
        to the children
        

## AuxTransformBox.set_transform {doc}

        set_transform is ignored.
        

## AuxTransformBox.set_offset {doc}

        Set the offset of the container.

        Parameters
        ----------
        xy : (float, float)
            The (x, y) coordinates of the offset in display units.
        

## AuxTransformBox.get_offset {doc}
Return offset of the container.

## AuxTransformBox.get_bbox#assign:_off {lead}
clear the offset transforms

## AuxTransformBox.get_bbox#assign:_off {trail}
to be restored later

## AuxTransformBox.get_bbox#assign:bboxes {lead}
calculate the extent

## AuxTransformBox.get_bbox#call:self.ref_offset_transform.translate {lead}
adjust ref_offset_transform

## AuxTransformBox.get_bbox#call:self.offset_transform.set_matrix {lead}
restore offset transform

## AuxTransformBox.draw#for:c in self._children {lead}
docstring inherited

## AnchoredOffsetbox {doc}

    An offset box placed according to location *loc*.

    AnchoredOffsetbox has a single child.  When multiple children are needed,
    use an extra OffsetBox to enclose them.  By default, the offset box is
    anchored against its parent axes. You may explicitly specify the
    *bbox_to_anchor*.
    

## AnchoredOffsetbox.zorder {trail}
zorder of the legend

## AnchoredOffsetbox.codes {lead}
Location codes

## AnchoredOffsetbox.__init__ {doc}

        Parameters
        ----------
        loc : str
            The box location.  Valid locations are
            'upper left', 'upper center', 'upper right',
            'center left', 'center', 'center right',
            'lower left', 'lower center', 'lower right'.
            For backward compatibility, numeric values are accepted as well.
            See the parameter *loc* of `.Legend` for details.
        pad : float, default: 0.4
            Padding around the child as fraction of the fontsize.
        borderpad : float, default: 0.5
            Padding between the offsetbox frame and the *bbox_to_anchor*.
        child : `.OffsetBox`
            The box that will be anchored.
        prop : `.FontProperties`
            This is only used as a reference for paddings. If not given,
            :rc:`legend.fontsize` is used.
        frameon : bool
            Whether to draw a frame around the box.
        bbox_to_anchor : `.BboxBase`, 2-tuple, or 4-tuple of floats
            Box that is used to position the legend in conjunction with *loc*.
        bbox_transform : None or :class:`matplotlib.transforms.Transform`
            The transform for the bounding box (*bbox_to_anchor*).
        **kwargs
            All other parameters are passed on to `.OffsetBox`.

        Notes
        -----
        See `.Legend` for a detailed description of the anchoring mechanism.
        

## AnchoredOffsetbox.set_child {doc}
Set the child to be anchored.

## AnchoredOffsetbox.get_child {doc}
Return the child.

## AnchoredOffsetbox.get_children {doc}
Return the list of children.

## AnchoredOffsetbox.get_bbox#assign:fontsize {lead}
docstring inherited

## AnchoredOffsetbox.get_bbox_to_anchor {doc}
Return the bbox that the box is anchored to.

## AnchoredOffsetbox.set_bbox_to_anchor {doc}

        Set the bbox that the box is anchored to.

        *bbox* can be a Bbox instance, a list of [left, bottom, width,
        height], or a list of [left, bottom] where the width and
        height will be assumed to be zero. The bbox will be
        transformed to display coordinate by the given transform.
        

## AnchoredOffsetbox.get_offset#assign:pad {lead}
docstring inherited

## AnchoredOffsetbox.draw#if:not self.get_visible() {lead}
docstring inherited

## AnchoredOffsetbox.draw#assign:bbox {lead}
update the location and size of the legend

## _get_anchored_bbox {doc}

    Return the (x, y) position of the *bbox* anchored at the *parentbbox* with
    the *loc* code with the *borderpad*.
    

## _get_anchored_bbox#assign:c {lead}
This is only called internally and *loc* should already have been
validated.  If 0 (None), we just let ``bbox.anchored`` raise.

## AnchoredText {doc}

    AnchoredOffsetbox with Text.
    

## AnchoredText.__init__ {doc}

        Parameters
        ----------
        s : str
            Text.

        loc : str
            Location code. See `AnchoredOffsetbox`.

        pad : float, default: 0.4
            Padding around the text as fraction of the fontsize.

        borderpad : float, default: 0.5
            Spacing between the offsetbox frame and the *bbox_to_anchor*.

        prop : dict, optional
            Dictionary of keyword parameters to be passed to the
            `~matplotlib.text.Text` instance contained inside AnchoredText.

        **kwargs
            All other parameters are passed to `AnchoredOffsetbox`.
        

## OffsetImage.get_offset {doc}
Return offset of the container.

## OffsetImage.draw#call:self.image.draw {lead}
docstring inherited

## OffsetImage.draw#assign:self.stale {lead}
bbox_artist(self, renderer, fill=False, props=dict(pad=0.))

## AnnotationBbox {doc}

    Container for an `OffsetBox` referring to a specific position *xy*.

    Optionally an arrow pointing from the offsetbox to *xy* can be drawn.

    This is like `.Annotation`, but with `OffsetBox` instead of `.Text`.
    

## AnnotationBbox.__init__#param:frameon {trail}
FancyBboxPatch boxstyle.

## AnnotationBbox.__init__ {doc}

        Parameters
        ----------
        offsetbox : `OffsetBox`

        xy : (float, float)
            The point *(x, y)* to annotate. The coordinate system is determined
            by *xycoords*.

        xybox : (float, float), default: *xy*
            The position *(x, y)* to place the text at. The coordinate system
            is determined by *boxcoords*.

        xycoords : single or two-tuple of str or `.Artist` or `.Transform` or \
callable, default: 'data'
            The coordinate system that *xy* is given in. See the parameter
            *xycoords* in `.Annotation` for a detailed description.

        boxcoords : single or two-tuple of str or `.Artist` or `.Transform` \
or callable, default: value of *xycoords*
            The coordinate system that *xybox* is given in. See the parameter
            *textcoords* in `.Annotation` for a detailed description.

        frameon : bool, default: True
            By default, the text is surrounded by a white `.FancyBboxPatch`
            (accessible as the ``patch`` attribute of the `.AnnotationBbox`).
            If *frameon* is set to False, this patch is made invisible.

        annotation_clip: bool or None, default: None
            Whether to clip (i.e. not draw) the annotation when the annotation
            point *xy* is outside the axes area.

            - If *True*, the annotation will be clipped when *xy* is outside
              the axes.
            - If *False*, the annotation will always be drawn.
            - If *None*, the annotation will be clipped when *xy* is outside
              the axes and *xycoords* is 'data'.

        pad : float, default: 0.4
            Padding around the offsetbox.

        box_alignment : (float, float)
            A tuple of two floats for a vertical and horizontal alignment of
            the offset box w.r.t. the *boxcoords*.
            The lower-left corner is (0, 0) and upper-right corner is (1, 1).

        bboxprops : dict, optional
            A dictionary of properties to set for the annotation bounding box,
            for example *boxstyle* and *alpha*.  See `.FancyBboxPatch` for
            details.

        arrowprops: dict, optional
            Arrow properties, see `.Annotation` for description.

        fontsize: float or str, optional
            Translated to points and passed as *mutation_scale* into
            `.FancyBboxPatch` to scale attributes of the box style (e.g. pad
            or rounding_size).  The name is chosen in analogy to `.Text` where
            *fontsize* defines the mutation scale as well.  If not given,
            :rc:`legend.fontsize` is used.  See `.Text.set_fontsize` for valid
            values.

        **kwargs
            Other `AnnotationBbox` properties.  See `.AnnotationBbox.set` for
            a list.
        

## AnnotationBbox.patch {lead}
frame

## AnnotationBbox.contains#return/arg:mouseevent {post}
self.arrow_patch is currently not checked as this can be a line - JJ

## AnnotationBbox.set_fontsize {doc}

        Set the fontsize in points.

        If *s* is not given, reset to :rc:`legend.fontsize`.
        

## AnnotationBbox.get_fontsize {doc}
Return the fontsize in points.

## AnnotationBbox.get_window_extent#if:renderer is None {lead}
docstring inherited

## AnnotationBbox.get_tightbbox#return {lead}
docstring inherited

## AnnotationBbox.update_positions {doc}

        Update pixel positions for the annotated point, the text and the arrow.
        

## AnnotationBbox.update_positions#if:self.arrowprops/assign:arrow_begin {lead~1}
Use FancyArrowPatch if self.arrowprops has "arrowstyle" key.

## AnnotationBbox.update_positions#if:self.arrowprops/assign:arrow_begin {lead~2}
Adjust the starting point of the arrow relative to the textbox.
TODO: Rotation needs to be accounted.

## AnnotationBbox.update_positions#if:self.arrowprops/call:self.arrow_patch.set_positions {lead}
The arrow (from arrow_begin to arrow_end) will be first clipped
by patchA and patchB, then shrunk by shrinkA and shrinkB (in
points).  If patch A is not set, self.bbox_patch is used.

## AnnotationBbox.update_positions#if:self.arrowprops/if:"mutation_scale" in self.arrowprops/assign:mutation_scale {post}
Else, use fontsize-based mutation_scale defined above.

## AnnotationBbox.draw#if:renderer is not None {lead}
docstring inherited

## DraggableBase {doc}

    Helper base class for a draggable artist (legend, offsetbox).

    Derived classes must override the following methods::

        def save_offset(self):
            '''
            Called when the object is picked for dragging; should save the
            reference position of the artist.
            '''

        def update_offset(self, dx, dy):
            '''
            Called during the dragging; (*dx*, *dy*) is the pixel offset from
            the point where the mouse drag started.
            '''

    Optionally, you may override the following method::

        def finalize_offset(self):
            '''Called when the mouse is released.'''

    In the current implementation of `.DraggableLegend` and
    `DraggableAnnotation`, `update_offset` places the artists in display
    coordinates, and `finalize_offset` recalculates their position in axes
    coordinate and set a relevant attribute.
    

## DraggableBase.disconnect {doc}
Disconnect the callbacks.
