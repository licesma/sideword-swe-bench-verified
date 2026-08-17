---
style: numpy
---

## <module> {doc}

The OffsetBox is a simple container artist. The child artist are meant
to be drawn at a relative position to its parent.  The [VH]Packer,
DrawingArea and TextArea are derived from the OffsetBox.

The [VH]Packer automatically adjust the relative positions of their
children, which should be instances of the OffsetBox. This is used to
align similar artists together, e.g., in legend.

The DrawingArea can contain any Artist as a child. The
DrawingArea has a fixed width and height. The position of children
relative to the parent is fixed.  The TextArea is contains a single
Text instance. The width and height of the TextArea instance is the
width and height of the its child text.


## bbox_artist {lead}
for debugging use

## _get_packed_offsets {lead}
_get_packed_offsets() and _get_aligned_offsets() are coded assuming
that we are packing boxes horizontally. But same function will be
used with vertical packing.

## _get_packed_offsets {doc}

    Given a list of (width, xdescent) of each boxes, calculate the
    total width and the x-offset positions of each items according to
    *mode*. xdescent is analogous to the usual descent, but along the
    x-direction. xdescent values are currently ignored.

    *wd_list* : list of (width, xdescent) of boxes to be packed.
    *sep* : spacing between boxes
    *total* : Intended total length. None if not used.
    *mode* : packing mode. 'fixed', 'expand', or 'equal'.
    

## _get_packed_offsets#assign:w_list, d_list/arg:*wd_list {post}
d_list is currently not used.

## _get_packed_offsets#if:mode == "fixed"/elif:mode == "expand"/if:total is None {lead}
This is a bit of a hack to avoid a TypeError when *total*
is None and used in conjugation with tight layout.

## _get_aligned_offsets {doc}

    Given a list of (height, descent) of each boxes, align the boxes
    with *align* and calculate the y-offsets of each boxes.
    total width and the offset positions of each items according to
    *mode*. xdescent is analogous to the usual descent, but along the
    x-direction. xdescent values are currently ignored.

    *hd_list* : list of (width, xdescent) of boxes to be aligned.
    *sep* : spacing between boxes
    *height* : Intended total length. None if not used.
    *align* : align mode. 'baseline', 'top', 'bottom', or 'center'.
    

## OffsetBox {doc}

    The OffsetBox is a simple container artist. The child artist are meant
    to be drawn at a relative position to its parent.
    

## OffsetBox.__init__#call:self.set_clip_on {lead}
Clipping has not been implemented in the OffesetBox family, so
disable the clip flag for consistency. It can always be turned back
on to zero effect.

## OffsetBox.set_figure {doc}

        Set the figure

        accepts a class:`~matplotlib.figure.Figure` instance
        

## OffsetBox.axes#call:martist.Artist.axes.fset {lead}
TODO deal with this better

## OffsetBox.set_offset {doc}

        Set the offset.

        Parameters
        ----------
        xy : (float, float) or callable
            The (x,y) coordinates of the offset in display units.
            A callable must have the signature::

                def offset(width, height, xdescent, ydescent, renderer) \
-> (float, float)
        

## OffsetBox.get_offset {doc}

        Get the offset

        accepts extent of the box
        

## OffsetBox.set_width {doc}

        Set the width

        accepts float
        

## OffsetBox.set_height {doc}

        Set the height

        accepts float
        

## OffsetBox.get_visible_children {doc}

        Return a list of visible artists it contains.
        

## OffsetBox.get_children {doc}

        Return a list of artists it contains.
        

## OffsetBox.get_extent {doc}

        Return with, height, xdescent, ydescent of box
        

## OffsetBox.get_window_extent {doc}

        get the bounding box in display space.
        

## OffsetBox.draw {doc}

        Update the location of children if necessary and draw them
        to the given *renderer*.
        

## PackerBase.__init__ {doc}

        Parameters
        ----------
        pad : float, optional
            Boundary pad.

        sep : float, optional
            Spacing between items.

        width : float, optional

        height : float, optional
           Width and height of the container box, calculated if
           `None`.

        align : str, optional
            Alignment of boxes. Can be one of ``top``, ``bottom``,
            ``left``, ``right``, ``center`` and ``baseline``

        mode : str, optional
            Packing mode.

        Notes
        -----
        *pad* and *sep* need to given in points and will be scale with
        the renderer dpi, while *width* and *height* need to be in
        pixels.
        

## VPacker {doc}

    The VPacker has its children packed vertically. It automatically
    adjust the relative positions of children in the drawing time.
    

## VPacker.__init__ {doc}

        Parameters
        ----------
        pad : float, optional
            Boundary pad.

        sep : float, optional
            Spacing between items.

        width : float, optional

        height : float, optional

            width and height of the container box, calculated if
            `None`.

        align : str, optional
            Alignment of boxes.

        mode : str, optional
            Packing mode.

        Notes
        -----
        *pad* and *sep* need to given in points and will be scale with
        the renderer dpi, while *width* and *height* need to be in
        pixels.
        

## VPacker.get_extent_offsets {doc}

        update offset of childrens and return the extents of the box
        

## HPacker {doc}

    The HPacker has its children packed horizontally. It automatically
    adjusts the relative positions of children at draw time.
    

## HPacker.__init__ {doc}

        Parameters
        ----------
        pad : float, optional
            Boundary pad.

        sep : float, optional
            Spacing between items.

        width : float, optional

        height : float, optional
           Width and height of the container box, calculated if
           `None`.

        align : str
           Alignment of boxes.

        mode : str
           Packing mode.

        Notes
        -----
        *pad* and *sep* need to given in points and will be scale with
        the renderer dpi, while *width* and *height* need to be in
        pixels.
        

## HPacker.get_extent_offsets {doc}

        update offset of children and return the extents of the box
        

## HPacker.get_extent_offsets#if:self.height is None/else/assign:height {trail}
width w/o pad

## PaddedBox.__init__ {doc}

        *pad* : boundary pad

        .. note::
          *pad* need to given in points and will be
          scale with the renderer dpi, while *width* and *height*
          need to be in pixels.
        

## PaddedBox.patch#arg:mutation_scale {trail}
self.prop.get_size_in_points(),

## PaddedBox.get_extent_offsets {doc}

        update offset of childrens and return the extents of the box
        

## PaddedBox.draw {doc}

        Update the location of children if necessary and draw them
        to the given *renderer*.
        

## PaddedBox.stale {lead}
bbox_artist(self, renderer, fill=False, props=dict(pad=0.))

## PaddedBox.draw_frame#assign:bbox {lead}
update the location and size of the legend

## DrawingArea {doc}

    The DrawingArea can contain any Artist as a child. The DrawingArea
    has a fixed width and height. The position of children relative to
    the parent is fixed. The children can be clipped at the
    boundaries of the parent.
    

## DrawingArea.__init__ {doc}

        *width*, *height* : width and height of the container box.
        *xdescent*, *ydescent* : descent of the box in x- and y-direction.
        *clip* : Whether to clip the children
        

## DrawingArea.clip_children~1 {doc}

        If the children of this DrawingArea should be clipped
        by DrawingArea bounding box.
        

## DrawingArea.get_transform {doc}

        Return the :class:`~matplotlib.transforms.Transform` applied
        to the children
        

## DrawingArea.set_transform {doc}

        set_transform is ignored.
        

## DrawingArea.set_offset {doc}

        Set the offset of the container.

        Parameters
        ----------
        xy : (float, float)
            The (x,y) coordinates of the offset in display units.
        

## DrawingArea.get_offset {doc}

        return offset of the container.
        

## DrawingArea.get_window_extent {doc}

        get the bounding box in display space.
        

## DrawingArea.get_window_extent#assign:ox, oy {trail}
w, h, xd, yd)

## DrawingArea.get_extent {doc}

        Return with, height, xdescent, ydescent of box
        

## DrawingArea.add_artist {doc}
Add any :class:`~matplotlib.artist.Artist` to the container box

## DrawingArea.draw {doc}

        Draw the children
        

## DrawingArea.draw#assign:tpath {lead}
At this point the DrawingArea has a transform
to the display space so the path created is
good for clipping children

## TextArea {doc}

    The TextArea is contains a single Text instance. The text is
    placed at (0,0) with baseline+left alignment. The width and height
    of the TextArea instance is the width and height of the its child
    text.
    

## TextArea.__init__ {doc}

        Parameters
        ----------
        s : str
            a string to be displayed.

        textprops : dictionary, optional, default: None
            Dictionary of keyword parameters to be passed to the
            `~matplotlib.text.Text` instance contained inside TextArea.

        multilinebaseline : bool, optional
            If `True`, baseline for multiline text is adjusted so that it is
            (approximately) center-aligned with singleline text.

        minimumdescent : bool, optional
            If `True`, the box has a minimum descent of "p".
        

## TextArea.set_text {doc}
Set the text of this area as a string.

## TextArea.get_text {doc}
Returns the string representation of this area's text

## TextArea.set_multilinebaseline {doc}

        Set multilinebaseline .

        If True, baseline for multiline text is adjusted so that it is
        (approximately) center-aligned with single-line text.
        

## TextArea.get_multilinebaseline {doc}

        get multilinebaseline .
        

## TextArea.set_minimumdescent {doc}

        Set minimumdescent .

        If True, extent of the single line text is adjusted so that
        it has minimum descent of "p"
        

## TextArea.get_minimumdescent {doc}

        get minimumdescent.
        

## TextArea.set_transform {doc}

        set_transform is ignored.
        

## TextArea.set_offset {doc}

        Set the offset of the container.

        Parameters
        ----------
        xy : (float, float)
            The (x,y) coordinates of the offset in display units.
        

## TextArea.get_offset {doc}

        return offset of the container.
        

## TextArea.get_window_extent {doc}

        get the bounding box in display space.
        

## TextArea.get_window_extent#assign:ox, oy {trail}
w, h, xd, yd)

## TextArea.get_extent#if:len(info) > 1 and self._multilinebaseline/else {trail}
single line

## TextArea.get_extent#if:len(info) > 1 and self._multilinebaseline/else/if:self.get_minimumdescent()/assign:d {lead}
\# to have a minimum descent, #i.e., "l" and "p" have same
\# descents.

## TextArea.get_extent#if:len(info) > 1 and self._multilinebaseline/else/if:self.get_minimumdescent() {post}
else:
   d = d

## TextArea.draw {doc}

        Draw the children
        

## AuxTransformBox {doc}

    Offset Box with the aux_transform. Its children will be
    transformed with the aux_transform first then will be
    offseted. The absolute coordinate of the aux_transform is meaning
    as it will be automatically adjust so that the left-lower corner
    of the bounding box of children will be set to (0,0) before the
    offset transform.

    It is similar to drawing area, except that the extent of the box
    is not predetermined but calculated from the window extent of its
    children. Furthermore, the extent of the children will be
    calculated in the transformed coordinate.
    

## AuxTransformBox.ref_offset_transform {lead}
ref_offset_transform is used to make the offset_transform is
always reference to the lower-left corner of the bbox of its
children.

## AuxTransformBox.add_artist {doc}
Add any :class:`~matplotlib.artist.Artist` to the container box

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
            The (x,y) coordinates of the offset in display units.
        

## AuxTransformBox.get_offset {doc}

        return offset of the container.
        

## AuxTransformBox.get_window_extent {doc}

        get the bounding box in display space.
        

## AuxTransformBox.get_window_extent#assign:ox, oy {trail}
w, h, xd, yd)

## AuxTransformBox.get_extent#assign:_off {lead}
clear the offset transforms

## AuxTransformBox.get_extent#assign:_off {trail}
to be restored later

## AuxTransformBox.get_extent#assign:bboxes {lead}
calculate the extent

## AuxTransformBox.get_extent#call:self.ref_offset_transform.translate {lead}
adjust ref_offset_transform

## AuxTransformBox.get_extent#assign:mtx {lead}
restor offset transform

## AuxTransformBox.draw {doc}

        Draw the children
        

## AnchoredOffsetbox {doc}

    An offset box placed according to the legend location
    loc. AnchoredOffsetbox has a single child. When multiple children
    is needed, use other OffsetBox class to enclose them.  By default,
    the offset box is anchored against its parent axes. You may
    explicitly specify the bbox_to_anchor.
    

## AnchoredOffsetbox.zorder {trail}
zorder of the legend

## AnchoredOffsetbox.codes {lead}
Location codes

## AnchoredOffsetbox.__init__ {doc}

        loc is a string or an integer specifying the legend location.
        The valid location codes are::

        'upper right'  : 1,
        'upper left'   : 2,
        'lower left'   : 3,
        'lower right'  : 4,
        'right'        : 5, (same as 'center right', for back-compatibility)
        'center left'  : 6,
        'center right' : 7,
        'lower center' : 8,
        'upper center' : 9,
        'center'       : 10,

        pad : pad around the child for drawing a frame. given in
          fraction of fontsize.

        borderpad : pad between offsetbox frame and the bbox_to_anchor,

        child : OffsetBox instance that will be anchored.

        prop : font property. This is only used as a reference for paddings.

        frameon : draw a frame box if True.

        bbox_to_anchor : bbox to anchor. Use self.axes.bbox if None.

        bbox_transform : with which the bbox_to_anchor will be transformed.

        

## AnchoredOffsetbox.set_child {doc}
set the child to be anchored

## AnchoredOffsetbox.get_child {doc}
return the child

## AnchoredOffsetbox.get_children {doc}
return the list of children

## AnchoredOffsetbox.get_extent {doc}

        return the extent of the artist. The extent of the child
        added with the pad is returned
        

## AnchoredOffsetbox.get_bbox_to_anchor {doc}

        return the bbox that the legend will be anchored
        

## AnchoredOffsetbox.set_bbox_to_anchor {doc}

        set the bbox that the child will be anchored.

        *bbox* can be a Bbox instance, a list of [left, bottom, width,
        height], or a list of [left, bottom] where the width and
        height will be assumed to be zero. The bbox will be
        transformed to display coordinate by the given transform.
        

## AnchoredOffsetbox.get_window_extent {doc}

        get the bounding box in display space.
        

## AnchoredOffsetbox._update_offset_func {doc}

        Update the offset func which depends on the dpi of the
        renderer (because of the padding).
        

## AnchoredOffsetbox.draw {doc}
draw the artist

## AnchoredOffsetbox.draw#if:self._drawFrame/assign:bbox {lead}
update the location and size of the legend

## AnchoredOffsetbox._get_anchored_bbox {doc}

        return the position of the bbox anchored at the parentbbox
        with the loc code, with the borderpad.
        

## AnchoredOffsetbox._get_anchored_bbox#assert:loc in range(1, 11) {trail}
called only internally

## AnchoredText {doc}

    AnchoredOffsetbox with Text.
    

## AnchoredText.__init__ {doc}

        Parameters
        ----------
        s : string
            Text.

        loc : str
            Location code.

        pad : float, optional
            Pad between the text and the frame as fraction of the font
            size.

        borderpad : float, optional
            Pad between the frame and the axes (or *bbox_to_anchor*).

        prop : dictionary, optional, default: None
            Dictionary of keyword parameters to be passed to the
            `~matplotlib.text.Text` instance contained inside AnchoredText.

        Notes
        -----
        Other keyword parameters of `AnchoredOffsetbox` are also
        allowed.
        

## OffsetImage.get_offset {lead~1}
    def set_axes(self, axes):
        self.image.set_axes(axes)
        martist.Artist.set_axes(self, axes)

## OffsetImage.get_offset {lead~2}
    def set_offset(self, xy):
        """
        Set the offset of the container.

        Parameters
        ----------
        xy : (float, float)
            The (x,y) coordinates of the offset in display units.
        """
        self._offset = xy

## OffsetImage.get_offset {lead~3}
        self.offset_transform.clear()
        self.offset_transform.translate(xy[0], xy[1])

## OffsetImage.get_offset {doc}

        return offset of the container.
        

## OffsetImage.get_window_extent {doc}

        get the bounding box in display space.
        

## OffsetImage.get_extent#if:self._dpi_cor {trail}
True, do correction

## OffsetImage.draw {doc}

        Draw the children
        

## OffsetImage.draw#assign:self.stale {lead}
bbox_artist(self, renderer, fill=False, props=dict(pad=0.))

## AnnotationBbox {doc}

    Annotation-like class, but with offsetbox instead of Text.
    

## AnnotationBbox.__init__#param:frameon {trail}
BboxPatch

## AnnotationBbox.__init__ {doc}

        *offsetbox* : OffsetBox instance

        *xycoords* : same as Annotation but can be a tuple of two
           strings which are interpreted as x and y coordinates.

        *boxcoords* : similar to textcoords as Annotation but can be a
           tuple of two strings which are interpreted as x and y
           coordinates.

        *box_alignment* : a tuple of two floats for a vertical and
           horizontal alignment of the offset box w.r.t. the *boxcoords*.
           The lower-left corner is (0.0) and upper-right corner is (1.1).

        other parameters are identical to that of Annotation.
        

## AnnotationBbox.patch {lead}
frame

## AnnotationBbox.contains#assign:t, tinfo/arg:event {post}
if self.arrow_patch is not None:
   a,ainfo=self.arrow_patch.contains(event)
   t = t or a

## AnnotationBbox.contains#return {lead}
self.arrow_patch is currently not checked as this can be a line - JJ

## AnnotationBbox.set_fontsize {doc}

        set fontsize in points
        

## AnnotationBbox.get_fontsize {doc}

        return fontsize in points
        

## AnnotationBbox.update_positions {doc}

        Update the pixel positions of the annotated point and the text.
        

## AnnotationBbox._update_position_xybox {doc}

        Update the pixel positions of the annotation text and the arrow
        patch.
        

## AnnotationBbox._update_position_xybox#assign:bbox {lead}
update patch position

## AnnotationBbox._update_position_xybox#call:self.patch.set_bounds {lead}
self.offsetbox.set_offset((ox0-_fw*w, oy0-_fh*h))

## AnnotationBbox._update_position_xybox#if:self.arrowprops/assign:relpos {lead~1}
Use FancyArrowPatch if self.arrowprops has "arrowstyle" key.

## AnnotationBbox._update_position_xybox#if:self.arrowprops/assign:relpos {lead~2}
adjust the starting point of the arrow relative to
the textbox.
TODO : Rotation needs to be accounted.

## AnnotationBbox._update_position_xybox#if:self.arrowprops/call:self.arrow_patch.set_positions {lead}
The arrow will be drawn from (ox0, oy0) to (ox1,
oy1). It will be first clipped by patchA and patchB.
Then it will be shrunk by shrinkA and shrinkB
(in points). If patch A is not set, self.bbox_patch
is used.

## AnnotationBbox.draw {doc}

        Draw the :class:`Annotation` object to the given *renderer*.
        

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

    Optionally, you may override the following methods::

        def artist_picker(self, artist, evt):
            '''The picker method that will be used.'''
            return self.ref_artist.contains(evt)

        def finalize_offset(self):
            '''Called when the mouse is released.'''

    In the current implementation of `DraggableLegend` and
    `DraggableAnnotation`, `update_offset` places the artists in display
    coordinates, and `finalize_offset` recalculates their position in axes
    coordinate and set a relevant attribute.
    

## DraggableBase.disconnect {doc}
Disconnect the callbacks.
