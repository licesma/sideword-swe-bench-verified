---
style: numpy
---

## <module> {doc}

2D lines with support for a variety of line styles, markers, colors, etc.


## <module>#import:.~2 {lead}
Imported here for backward compatibility, even though they don't
really belong.

## _get_dash_pattern {doc}
Convert linestyle to dash pattern.

## _get_dash_pattern#if:isinstance(style, str) {lead}
go from short hand -> full strings

## _get_dash_pattern#if:style in ['solid', 'None'] {lead}
un-dashed styles

## _get_dash_pattern#if:style in ['solid', 'None']/elif:style in ['dashed', 'dashdot', 'dotted'] {lead}
dashed styles

## _get_dash_pattern#if:style in ['solid', 'None']/elif:isinstance(style, tuple) {lead}


## _get_dash_pattern#if:dashes is not None {lead}
normalize offset to be positive and shorter than the dash cycle

## _get_inverse_dash_pattern {doc}
Return the inverse of the given dash pattern, for filling the gaps.

## _get_inverse_dash_pattern#assign:gaps {lead}
Define the inverse pattern by moving the last gap to the start of the
sequence.

## _get_inverse_dash_pattern#assign:offset_gaps {lead}
Set the offset so that this new first segment is skipped
(see backend_bases.GraphicsContextBase.set_dashes for offset definition).

## segment_hits {doc}

    Return the indices of the segments in the polyline with coordinates (*cx*,
    *cy*) that are within a distance *radius* of the point (*x*, *y*).
    

## segment_hits#if:len(x) <= 1 {lead}
Process single points specially

## segment_hits#assign:xr, yr {lead}
We need to lop the last element off a lot.

## segment_hits#assign:dx, dy {lead}
Only look at line segments whose nearest point to C on the line
lies within the segment.

## segment_hits#assign:Lnorm_sq {trail}
Possibly want to eliminate Lnorm==0

## segment_hits#assign:point_hits {lead}
Note that there is a little area near one side of each point
which will be near neither segment, and another which will
be near both, depending on the angle of the lines.  The
following radius test eliminates these ambiguities.

## segment_hits#assign:px, py {lead}
For those candidates which remain, determine how far they lie away
from the line.

## _mark_every_path {doc}

    Helper function that sorts out how to deal the input
    `markevery` and returns the points where markers should be drawn.

    Takes in the `markevery` value and the line path and returns the
    sub-sampled path.
    

## _mark_every_path#assign:codes, verts {lead}
pull out the two bits of data we want from the path

## _mark_every_path._slice_or_none {doc}
Helper function to cope with `codes` being an ndarray or `None`.

## _mark_every_path#if:isinstance(markevery, Integral) {lead}
if just an int, assume starting at 0 and make a tuple

## _mark_every_path#if:isinstance(markevery, Integral)/elif:isinstance(markevery, Real) {lead}
if just a float, assume starting at 0.0 and make a tuple

## _mark_every_path#if:isinstance(markevery, tuple)/if:isinstance(step, Integral) {lead}
if step is an int, old behavior

## _mark_every_path#if:isinstance(markevery, tuple)/if:isinstance(step, Integral)/if:not isinstance(start, Integral) {lead}
tuple of 2 int is for backwards compatibility,

## _mark_every_path#if:isinstance(markevery, tuple)/if:isinstance(step, Integral)/if:not isinstance(start, Integral) {post}
just return, we are done here

## _mark_every_path#if:isinstance(markevery, tuple)/if:isinstance(step, Integral)/elif:isinstance(step, Real)/assign:fin {lead}
calc cumulative distance along path (in display coords):

## _mark_every_path#if:isinstance(markevery, tuple)/if:isinstance(step, Integral)/elif:isinstance(step, Real)/assign:(x0, y0), (x1, y1) {lead}
calc distance between markers along path based on the axes
bounding box diagonal being a distance of unity:

## _mark_every_path#if:isinstance(markevery, tuple)/if:isinstance(step, Integral)/elif:isinstance(step, Real)/assign:inds~1 {lead}
find closest actual data point that is closest to
the theoretical distance along the path:

## _mark_every_path#if:isinstance(markevery, tuple)/if:isinstance(step, Integral)/elif:isinstance(step, Real)/return {lead}
return, we are done here

## _mark_every_path#if:isinstance(markevery, tuple)/elif:isinstance(markevery, slice)/return {lead}
mazol tov, it's already a slice, just return

## _mark_every_path#if:isinstance(markevery, tuple)/elif:np.iterable(markevery)/try {lead}
fancy indexing

## Line2D {doc}

    A line - the line can have both a solid linestyle connecting all
    the vertices, and a marker at each vertex.  Additionally, the
    drawing of the solid line is influenced by the drawstyle, e.g., one
    can create "stepped" lines in various styles.
    

## Line2D#assign:lineStyles {lead}
hidden names deprecated

## Line2D.drawStyles {lead}
drawStyles should now be deprecated.

## Line2D.drawStyleKeys {lead}
Need a list ordered with long names first:

## Line2D.markers {lead}
Referenced here to maintain API.  These are defined in
MarkerStyle

## Line2D.__init__#param:linewidth {trail}
all Nones default to rc

## Line2D.__init__ {doc}

        Create a `.Line2D` instance with *x* and *y* data in sequences of
        *xdata*, *ydata*.

        Additional keyword arguments are `.Line2D` properties:

        %(Line2D:kwdoc)s

        See :meth:`set_linestyle` for a description of the line styles,
        :meth:`set_marker` for a description of the markers, and
        :meth:`set_drawstyle` for a description of the draw styles.

        

## Line2D.__init__#if:not np.iterable(xdata) {lead}
Convert sequences to NumPy arrays.

## Line2D._unscaled_dash_pattern#item:0 {trail}
offset, dash

## Line2D._dash_pattern#item:0 {trail}
offset, dash (scaled by linewidth)

## Line2D.__init__#if:marker is None~2/assign:marker {trail}
Default.

## Line2D.__init__#call:self.set_markerfacecolor/arg:markerfacecolor {trail}
Normalizes None to rc.

## Line2D.__init__#call:self.set_markeredgecolor/arg:markeredgecolor {trail}
Normalizes None to rc.

## Line2D.__init__#call:self._internal_update {lead}
update kwargs before updating data to give the caller a
chance to init axes (and hence unit support)

## Line2D._x_filled {trail}
used in subslicing; only x is needed

## Line2D.contains {doc}

        Test whether *mouseevent* occurred on the line.

        An event is deemed to have occurred "on" the line if it is less
        than ``self.pickradius`` (default: 5 points) away from it.  Use
        `~.Line2D.get_pickradius` or `~.Line2D.set_pickradius` to get or set
        the pick radius.

        Parameters
        ----------
        mouseevent : `matplotlib.backend_bases.MouseEvent`

        Returns
        -------
        contains : bool
            Whether any values are within the radius.
        details : dict
            A dictionary ``{'ind': pointlist}``, where *pointlist* is a
            list of points of the line that are within the pickradius around
            the event position.

            TODO: sort returned indices by distance
        

## Line2D.contains#if:self._invalidy or self._invalidx {lead}
Make sure we have data to plot

## Line2D.contains#assign:transformed_path {lead}
Convert points to pixels

## Line2D.contains#if:self.figure is None {lead}
Convert pick radius from points to pixels

## Line2D.contains#with:np.errstate(all='ignore') {lead}
The math involved in checking for containment (here and inside of
segment_hits) assumes that it is OK to overflow, so temporarily set
the error flags accordingly.

## Line2D.contains#with:np.errstate(all='ignore')/if:self._linestyle in ['None', None] {lead}
Check for collision

## Line2D.contains#with:np.errstate(all='ignore')/if:self._linestyle in ['None', None]/assign:ind, {lead}
If no line, return the nearby point(s)

## Line2D.contains#with:np.errstate(all='ignore')/if:self._linestyle in ['None', None]/else/assign:ind {lead}
If line, return the nearby segment(s)

## Line2D.contains#return {lead}
Return the point(s) within radius

## Line2D.get_pickradius {doc}

        Return the pick radius used for containment tests.

        See `.contains` for more details.
        

## Line2D.set_pickradius {doc}

        Set the pick radius used for containment tests.

        See `.contains` for more details.

        Parameters
        ----------
        pickradius : float
            Pick radius, in points.
        

## Line2D.get_fillstyle {doc}

        Return the marker fill style.

        See also `~.Line2D.set_fillstyle`.
        

## Line2D.set_fillstyle {doc}

        Set the marker fill style.

        Parameters
        ----------
        fs : {'full', 'left', 'right', 'bottom', 'top', 'none'}
            Possible values:

            - 'full': Fill the whole marker with the *markerfacecolor*.
            - 'left', 'right', 'bottom', 'top': Fill the marker half at
              the given side with the *markerfacecolor*. The other
              half of the marker is filled with *markerfacecoloralt*.
            - 'none': No filling.

            For examples see :ref:`marker_fill_styles`.
        

## Line2D.set_markevery {doc}

        Set the markevery property to subsample the plot when using markers.

        e.g., if ``every=5``, every 5-th marker will be plotted.

        Parameters
        ----------
        every : None or int or (int, int) or slice or list[int] or float or \
(float, float) or list[bool]
            Which markers to plot.

            - ``every=None``: every point will be plotted.
            - ``every=N``: every N-th marker will be plotted starting with
              marker 0.
            - ``every=(start, N)``: every N-th marker, starting at index
              *start*, will be plotted.
            - ``every=slice(start, end, N)``: every N-th marker, starting at
              index *start*, up to but not including index *end*, will be
              plotted.
            - ``every=[i, j, m, ...]``: only markers at the given indices
              will be plotted.
            - ``every=[True, False, True, ...]``: only positions that are True
              will be plotted. The list must have the same length as the data
              points.
            - ``every=0.1``, (i.e. a float): markers will be spaced at
              approximately equal visual distances along the line; the distance
              along the line between markers is determined by multiplying the
              display-coordinate distance of the axes bounding-box diagonal
              by the value of *every*.
            - ``every=(0.5, 0.1)`` (i.e. a length-2 tuple of float): similar
              to ``every=0.1`` but the first marker will be offset along the
              line by 0.5 multiplied by the
              display-coordinate-diagonal-distance along the line.

            For examples see
            :doc:`/gallery/lines_bars_and_markers/markevery_demo`.

        Notes
        -----
        Setting *markevery* will still only draw markers at actual data points.
        While the float argument form aims for uniform visual spacing, it has
        to coerce from the ideal spacing to the nearest available data point.
        Depending on the number and distribution of data points, the result
        may still not look evenly spaced.

        When using a start offset to specify the first marker, the offset will
        be from the first data point which may be different from the first
        the visible data point if the plot is zoomed in.

        If zooming in on a plot when using float arguments then the actual
        data points that have markers will change because the distance between
        markers is always determined from the display-coordinates
        axes-bounding-box-diagonal regardless of the actual axes data limits.

        

## Line2D.get_markevery {doc}

        Return the markevery setting for marker subsampling.

        See also `~.Line2D.set_markevery`.
        

## Line2D.set_picker {doc}

        Set the event picker details for the line.

        Parameters
        ----------
        p : float or callable[[Artist, Event], tuple[bool, dict]]
            If a float, it is used as the pick radius in points.
        

## Line2D.get_bbox {doc}
Get the bounding box of this line.

## Line2D.get_window_extent#if:self._marker {lead}
correct for marker size, if any

## Line2D.set_data {doc}

        Set the x and y data.

        Parameters
        ----------
        *args : (2, N) array or two 1D arrays
        

## Line2D.recache#assign:self._x, self._y {trail}
views

## Line2D._transform_path {doc}

        Put a TransformedPath instance at self._transformed_path;
        all invalidation of the transform is then handled by the
        TransformedPath instance.
        

## Line2D._transform_path#if:subslice is not None {lead}
Masked arrays are now handled by the Path class itself

## Line2D._get_transformed_path {doc}
Return this line's `~matplotlib.transforms.TransformedPath`.

## Line2D.set_transform#assign:self._invalidx {lead}
docstring inherited

## Line2D._is_sorted {doc}
Return whether x is sorted in ascending order.

## Line2D._is_sorted#return {lead}
We don't handle the monotonically decreasing case.

## Line2D.draw#param:self {post}
docstring inherited

## Line2D.draw#assign:self.ind_offset {trail}
Needed for contains() method.

## Line2D.draw#if:self._lineStyles[self._linestyle] != '_draw_nothing'/if:len(tpath.vertices)/if:self.is_dashed() and self._gapcolor is not None {lead}
We first draw a path within the gaps if needed.

## Line2D.draw#if:self._marker and self._markersize > 0/if:cbook._str_equal(self._markeredgecolor, "auto") and not cbook._str_lower_equal( self.get_markerfacecolor(), "none") {lead}
If the edgecolor is "auto", it is set according to the *line*
color but inherits the alpha value of the *face* color, if any.

## Line2D.draw#if:self._marker and self._markersize > 0/if:self.get_drawstyle() != "default" {lead}
Markers *must* be drawn ignoring the drawstyle (but don't pay the
recaching if drawstyle is already "default").

## Line2D.draw#if:self._marker and self._markersize > 0/if:len(tpath.vertices)/assign:markevery {lead}
subsample the markers if markevery is not None

## Line2D.draw#if:self._marker and self._markersize > 0/if:len(tpath.vertices)/if:cbook._str_equal(marker.get_marker(), ",")/else/assign:marker_trans {lead}
Don't scale for pixels, and don't stroke them

## Line2D.get_antialiased {doc}
Return whether antialiased rendering is used.

## Line2D.get_color {doc}

        Return the line color.

        See also `~.Line2D.set_color`.
        

## Line2D.get_drawstyle {doc}

        Return the drawstyle.

        See also `~.Line2D.set_drawstyle`.
        

## Line2D.get_gapcolor {doc}

        Return the line gapcolor.

        See also `~.Line2D.set_gapcolor`.
        

## Line2D.get_linestyle {doc}

        Return the linestyle.

        See also `~.Line2D.set_linestyle`.
        

## Line2D.get_linewidth {doc}

        Return the linewidth in points.

        See also `~.Line2D.set_linewidth`.
        

## Line2D.get_marker {doc}

        Return the line marker.

        See also `~.Line2D.set_marker`.
        

## Line2D.get_markeredgecolor {doc}

        Return the marker edge color.

        See also `~.Line2D.set_markeredgecolor`.
        

## Line2D.get_markeredgecolor#if:cbook._str_equal(mec, 'auto')/if:mpl.rcParams['_internal.classic_mode']/if:self._marker.is_filled() and self._marker.get_fillstyle() != 'none'/return {trail}
Bad hard-wired default...

## Line2D.get_markeredgewidth {doc}

        Return the marker edge width in points.

        See also `~.Line2D.set_markeredgewidth`.
        

## Line2D.get_markerfacecolor {doc}

        Return the marker face color.

        See also `~.Line2D.set_markerfacecolor`.
        

## Line2D.get_markerfacecoloralt {doc}

        Return the alternate marker face color.

        See also `~.Line2D.set_markerfacecoloralt`.
        

## Line2D.get_markersize {doc}

        Return the marker size in points.

        See also `~.Line2D.set_markersize`.
        

## Line2D.get_data {doc}

        Return the line data as an ``(xdata, ydata)`` pair.

        If *orig* is *True*, return the original data.
        

## Line2D.get_xdata {doc}

        Return the xdata.

        If *orig* is *True*, return the original data, else the
        processed data.
        

## Line2D.get_ydata {doc}

        Return the ydata.

        If *orig* is *True*, return the original data, else the
        processed data.
        

## Line2D.get_path {doc}
Return the `~matplotlib.path.Path` associated with this line.

## Line2D.get_xydata {doc}
Return the *xy* data as a (N, 2) array.

## Line2D.set_antialiased {doc}

        Set whether to use antialiased rendering.

        Parameters
        ----------
        b : bool
        

## Line2D.set_color {doc}

        Set the color of the line.

        Parameters
        ----------
        color : color
        

## Line2D.set_drawstyle {doc}

        Set the drawstyle of the plot.

        The drawstyle determines how the points are connected.

        Parameters
        ----------
        drawstyle : {'default', 'steps', 'steps-pre', 'steps-mid', \
'steps-post'}, default: 'default'
            For 'default', the points are connected with straight lines.

            The steps variants connect the points with step-like lines,
            i.e. horizontal lines with vertical steps. They differ in the
            location of the step:

            - 'steps-pre': The step is at the beginning of the line segment,
              i.e. the line will be at the y-value of point to the right.
            - 'steps-mid': The step is halfway between the points.
            - 'steps-post: The step is at the end of the line segment,
              i.e. the line will be at the y-value of the point to the left.
            - 'steps' is equal to 'steps-pre' and is maintained for
              backward-compatibility.

            For examples see :doc:`/gallery/lines_bars_and_markers/step_demo`.
        

## Line2D.set_drawstyle#if:self._drawstyle != drawstyle/assign:self._invalidx {lead}
invalidate to trigger a recache of the path

## Line2D.set_gapcolor {doc}

        Set a color to fill the gaps in the dashed line style.

        .. note::

            Striped lines are created by drawing two interleaved dashed lines.
            There can be overlaps between those two, which may result in
            artifacts when using transparency.

            This functionality is experimental and may change.

        Parameters
        ----------
        gapcolor : color or None
            The color with which to fill the gaps. If None, the gaps are
            unfilled.
        

## Line2D.set_linewidth {doc}

        Set the line width in points.

        Parameters
        ----------
        w : float
            Line width, in points.
        

## Line2D.set_linestyle {doc}

        Set the linestyle of the line.

        Parameters
        ----------
        ls : {'-', '--', '-.', ':', '', (offset, on-off-seq), ...}
            Possible values:

            - A string:

              ==========================================  =================
              linestyle                                   description
              ==========================================  =================
              ``'-'`` or ``'solid'``                      solid line
              ``'--'`` or  ``'dashed'``                   dashed line
              ``'-.'`` or  ``'dashdot'``                  dash-dotted line
              ``':'`` or ``'dotted'``                     dotted line
              ``'none'``, ``'None'``, ``' '``, or ``''``  draw nothing
              ==========================================  =================

            - Alternatively a dash tuple of the following form can be
              provided::

                  (offset, onoffseq)

              where ``onoffseq`` is an even length tuple of on and off ink
              in points. See also :meth:`set_dashes`.

            For examples see :doc:`/gallery/lines_bars_and_markers/linestyles`.
        

## Line2D.set_marker {doc}

        Set the line marker.

        Parameters
        ----------
        marker : marker style string, `~.path.Path` or `~.markers.MarkerStyle`
            See `~matplotlib.markers` for full description of possible
            arguments.
        

## Line2D._set_markercolor#if:current is None/else/if:neq.any() if isinstance(neq, np.ndarray) else neq {lead}
Much faster than `np.any(current != val)` if no arrays are used.

## Line2D.set_markeredgecolor {doc}

        Set the marker edge color.

        Parameters
        ----------
        ec : color
        

## Line2D.set_markerfacecolor {doc}

        Set the marker face color.

        Parameters
        ----------
        fc : color
        

## Line2D.set_markerfacecoloralt {doc}

        Set the alternate marker face color.

        Parameters
        ----------
        fc : color
        

## Line2D.set_markeredgewidth {doc}

        Set the marker edge width in points.

        Parameters
        ----------
        ew : float
             Marker edge width, in points.
        

## Line2D.set_markersize {doc}

        Set the marker size in points.

        Parameters
        ----------
        sz : float
             Marker size, in points.
        

## Line2D.set_xdata {doc}

        Set the data array for x.

        Parameters
        ----------
        x : 1D array
        

## Line2D.set_xdata#if:not np.iterable(x)/call:_api.warn_deprecated {lead}
When deprecation cycle is completed
raise RuntimeError('x must be a sequence')

## Line2D.set_ydata {doc}

        Set the data array for y.

        Parameters
        ----------
        y : 1D array
        

## Line2D.set_ydata#if:not np.iterable(y)/call:_api.warn_deprecated {lead}
When deprecation cycle is completed
raise RuntimeError('y must be a sequence')

## Line2D.set_dashes {doc}

        Set the dash sequence.

        The dash sequence is a sequence of floats of even length describing
        the length of dashes and spaces in points.

        For example, (5, 2, 1, 2) describes a sequence of 5 point and 1 point
        dashes separated by 2 point spaces.

        See also `~.Line2D.set_gapcolor`, which allows those spaces to be
        filled with a color.

        Parameters
        ----------
        seq : sequence of floats (on/off ink in points) or (None, None)
            If *seq* is empty or ``(None, None)``, the linestyle will be set
            to solid.
        

## Line2D.update_from {doc}
Copy properties from *other* to self.

## Line2D.set_dash_joinstyle {doc}

        How to join segments of the line if it `~Line2D.is_dashed`.

        The default joinstyle is :rc:`lines.dash_joinstyle`.

        Parameters
        ----------
        s : `.JoinStyle` or %(JoinStyle)s
        

## Line2D.set_solid_joinstyle {doc}

        How to join segments if the line is solid (not `~Line2D.is_dashed`).

        The default joinstyle is :rc:`lines.solid_joinstyle`.

        Parameters
        ----------
        s : `.JoinStyle` or %(JoinStyle)s
        

## Line2D.get_dash_joinstyle {doc}

        Return the `.JoinStyle` for dashed lines.

        See also `~.Line2D.set_dash_joinstyle`.
        

## Line2D.get_solid_joinstyle {doc}

        Return the `.JoinStyle` for solid lines.

        See also `~.Line2D.set_solid_joinstyle`.
        

## Line2D.set_dash_capstyle {doc}

        How to draw the end caps if the line is `~Line2D.is_dashed`.

        The default capstyle is :rc:`lines.dash_capstyle`.

        Parameters
        ----------
        s : `.CapStyle` or %(CapStyle)s
        

## Line2D.set_solid_capstyle {doc}

        How to draw the end caps if the line is solid (not `~Line2D.is_dashed`)

        The default capstyle is :rc:`lines.solid_capstyle`.

        Parameters
        ----------
        s : `.CapStyle` or %(CapStyle)s
        

## Line2D.get_dash_capstyle {doc}

        Return the `.CapStyle` for dashed lines.

        See also `~.Line2D.set_dash_capstyle`.
        

## Line2D.get_solid_capstyle {doc}

        Return the `.CapStyle` for solid lines.

        See also `~.Line2D.set_solid_capstyle`.
        

## Line2D.is_dashed {doc}

        Return whether line has a dashed linestyle.

        A custom linestyle is assumed to be dashed, we do not inspect the
        ``onoffseq`` directly.

        See also `~.Line2D.set_linestyle`.
        

## _AxLine {doc}

    A helper class that implements `~.Axes.axline`, by recomputing the artist
    transform at draw time.
    

## _AxLine.get_transform#if:self._xy2 is not None/assign:(x1, y1), (x2, y2) {lead}
two points were given

## _AxLine.get_transform#if:self._xy2 is not None/else/assign:x1, y1 {lead}
one point and a slope were given

## _AxLine.get_transform#if:np.isclose(slope, 0) {lead}
General case: find intersections with view limits in either
direction, and draw between the middle two points.

## _AxLine._transformed_path {trail}
Force regen.

## VertexSelector {doc}

    Manage the callbacks to maintain a list of selected vertices for `.Line2D`.
    Derived classes should override the `process_selected` method to do
    something with the picks.

    Here is an example which highlights the selected verts with red circles::

        import numpy as np
        import matplotlib.pyplot as plt
        import matplotlib.lines as lines

        class HighlightSelected(lines.VertexSelector):
            def __init__(self, line, fmt='ro', **kwargs):
                super().__init__(line)
                self.markers, = self.axes.plot([], [], fmt, **kwargs)

            def process_selected(self, ind, xs, ys):
                self.markers.set_data(xs, ys)
                self.canvas.draw()

        fig, ax = plt.subplots()
        x, y = np.random.rand(2, 30)
        line, = ax.plot(x, y, 'bs-', picker=5)

        selector = HighlightSelected(line)
        plt.show()
    

## VertexSelector.__init__ {doc}

        Parameters
        ----------
        line : `.Line2D`
            The line must already have been added to an `~.axes.Axes` and must
            have its picker property set.
        

## VertexSelector.process_selected {doc}

        Default "do nothing" implementation of the `process_selected` method.

        Parameters
        ----------
        ind : list of int
            The indices of the selected vertices.
        xs, ys : array-like
            The coordinates of the selected vertices.
        

## VertexSelector.onpick {doc}
When the line is picked, update the set of selected indices.
