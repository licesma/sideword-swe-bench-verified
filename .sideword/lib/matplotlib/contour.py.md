---
style: numpy
---

## <module> {doc}

These are classes to support contour plotting and labelling for the Axes class.


## <module>#import:matplotlib.blocking_input {lead}
Import needed for adding manual selection capability to clabel

## ClabelText {lead}
We can't use a single line collection for contour because a line
collection can have only a single line style, and we want to be able to have
dashed negative contours, for example, and solid positive contours.
We could use a single polygon collection for filled contours, but it
seems better to keep line and filled contours similar, with one collection
per level.

## ClabelText {doc}

    Unlike the ordinary text, the get_rotation returns an updated
    angle in the pixel coordinate assuming that the input rotation is
    an angle in data coordinate (or whatever transform set).
    

## ContourLabeler {doc}
Mixin to provide labelling capability to `.ContourSet`.

## ContourLabeler.clabel {doc~1}

        Label a contour plot.

        Call signature::

          clabel(cs, [levels,] **kwargs)

        Adds labels to line contours in *cs*, where *cs* is a
        :class:`~matplotlib.contour.ContourSet` object returned by
        ``contour()``.

        Parameters
        ----------
        cs : `.ContourSet`
            The ContourSet to label.

        levels : array-like, optional
            A list of level values, that should be labeled. The list must be
            a subset of ``cs.levels``. If not given, all levels are labeled.

        fontsize : string or float, optional
            Size in points or relative size e.g., 'smaller', 'x-large'.
            See `.Text.set_size` for accepted string values.

        colors : color-spec, optional
            The label colors:

            - If *None*, the color of each label matches the color of
              the corresponding contour.

            - If one string color, e.g., *colors* = 'r' or *colors* =
              'red', all labels will be plotted in this color.

            - If a tuple of matplotlib color args (string, float, rgb, etc),
              different labels will be plotted in different colors in the order
              specified.

        inline : bool, optional
            If ``True`` the underlying contour is removed where the label is
            placed. Default is ``True``.

        inline_spacing : float, optional
            Space in pixels to leave on each side of label when
            placing inline. Defaults to 5.

            This spacing will be exact for labels at locations where the
            contour is straight, less so for labels on curved contours.

        fmt : string or dict, optional
            A format string for the label. Default is '%1.3f'

            Alternatively, this can be a dictionary matching contour
            levels with arbitrary strings to use for each contour level
            (i.e., fmt[level]=string), or it can be any callable, such
            as a :class:`~matplotlib.ticker.Formatter` instance, that
            returns a string when called with a numeric contour level.

        manual : bool or iterable, optional
            If ``True``, contour labels will be placed manually using
            mouse clicks. Click the first button near a contour to
            add a label, click the second button (or potentially both
            mouse buttons at once) to finish adding labels. The third
            button can be used to remove the last label added, but
            only if labels are not inline. Alternatively, the keyboard
            can be used to select label locations (enter to end label
            placement, delete or backspace act like the third mouse button,
            and any other key will select a label location).

            *manual* can also be an iterable object of x,y tuples.
            Contour labels will be created as if mouse is clicked at each
            x,y positions.

        rightside_up : bool, optional
            If ``True``, label rotations will always be plus
            or minus 90 degrees from level. Default is ``True``.

        use_clabeltext : bool, optional
            If ``True``, `.ClabelText` class (instead of `.Text`) is used to
            create labels. `ClabelText` recalculates rotation angles
            of texts during the drawing time, therefore this can be used if
            aspect of the axes changes. Default is ``False``.

        Returns
        -------
        labels
            A list of `.Text` instances for the labels.
        

## ContourLabeler.clabel {doc~2}

        NOTES on how this all works:

        clabel basically takes the input arguments and uses them to
        add a list of "label specific" attributes to the ContourSet
        object.  These attributes are all of the form label* and names
        should be fairly self explanatory.

        Once these attributes are set, clabel passes control to the
        labels method (case of automatic label placement) or
        `BlockingContourLabeler` (case of manual label placement).
        

## ContourLabeler.labelManual {lead}
Detect if manual selection is desired and remove from argument list.

## ContourLabeler.print_label {doc}
Return *False* if contours are too short for a label.

## ContourLabeler.too_close {doc}
Return *True* if a label is already near this location.

## ContourLabeler.get_label_coords {doc}

        Return x, y, and the index of a label location.

        Labels are plotted at a location with the smallest
        deviation of the contour from a straight line
        unless there is another label nearby, in which case
        the next best place on the contour is picked up.
        If all such candidates are rejected, the beginning
        of the contour is chosen.
        

## ContourLabeler.get_label_width {doc}

        Return the width of the label in points.
        

## ContourLabeler.get_label_width#if:ismath == 'TeX'/elif:ismath/assign:lw {trail}
at dpi=72, the units are PostScript points

## ContourLabeler.get_label_width#if:ismath == 'TeX'/else/assign:lw {lead}
width is much less than "font size"

## ContourLabeler.set_label_props {doc}
Set the label properties - color, fontsize, text.

## ContourLabeler.get_text {doc}
Get the text of the label.

## ContourLabeler.locate_label {doc}

        Find good place to draw a label (relatively flat part of the contour).
        

## ContourLabeler.locate_label#assign:nsize {lead}
Number of contour points

## ContourLabeler.locate_label#assign:yfirst {lead}
I might have fouled up the following:

## ContourLabeler.locate_label#with:np.errstate(divide='ignore', invalid='ignore') {lead}
Ignore warning that divide by zero throws, as this is a valid option

## ContourLabeler.locate_label#assign:lc {lead}
There must be a more efficient way...

## ContourLabeler.calc_label_rot_and_inline {doc}

        This function calculates the appropriate label rotation given
        the linecontour coordinates in screen units, the index of the
        label location and the label width.

        It will also break contour and calculate inlining if *lc* is
        not empty (lc defaults to the empty list if None).  *spacing*
        is the space around the label in pixels to leave empty.

        Do both of these tasks at once to avoid calculating path lengths
        multiple times, which is relatively costly.

        The method used here involves calculating the path length
        along the contour in pixel coordinates and then looking
        approximately label width / 2 away from central point to
        determine rotation and then to break contour if desired.
        

## ContourLabeler.calc_label_rot_and_inline#assign:hlw {lead}
Half the label width

## ContourLabeler.calc_label_rot_and_inline#assign:closed {lead}
Check if closed and, if so, rotate contour so label is at edge

## ContourLabeler.calc_label_rot_and_inline#if:closed~1/if:len(lc) {trail}
Rotate lc also if not empty

## ContourLabeler.calc_label_rot_and_inline#assign:pl~1 {lead}
Calculate path lengths

## ContourLabeler.calc_label_rot_and_inline#assign:xi {lead}
Use linear interpolation to get points around label

## ContourLabeler.calc_label_rot_and_inline#if:closed~2 {trail}
Look at end also for closed contours

## ContourLabeler.calc_label_rot_and_inline#assign:(dx,), (dy,) {lead}
Get angle of vector between the two ends of the label - must be
calculated in pixel space for text rotation to work correctly.

## ContourLabeler.calc_label_rot_and_inline#if:self.rightside_up/assign:rotation {lead}
Fix angle so text is never upside-down

## ContourLabeler.calc_label_rot_and_inline#assign:nlc {lead}
Break contour if desired

## ContourLabeler.calc_label_rot_and_inline#if:len(lc)/assign:xi {lead}
Expand range by spacing

## ContourLabeler.calc_label_rot_and_inline#if:len(lc)/assign:I~1 {lead}
Get (integer) indices near points of interest; use -1 as marker
for out of bounds.

## ContourLabeler.calc_label_rot_and_inline#if:len(lc)/if:closed {lead}
Actually break contours

## ContourLabeler.calc_label_rot_and_inline#if:len(lc)/if:closed/if:all(i != -1 for i in I) {lead}
This will remove contour if shorter than label

## ContourLabeler.calc_label_rot_and_inline#if:len(lc)/if:closed/else/if:I[0] != -1 {lead}
These will remove pieces of contour if they have length zero

## ContourLabeler.calc_label_rot_and_inline#if:len(lc)/if:closed/else {post}
The current implementation removes contours completely
covered by labels.  Uncomment line below to keep
original contour if this is the preferred behavior.
if not len(nlc): nlc = [ lc ]

## ContourLabeler._get_label_clabeltext#assign:transDataInv {lead}
x, y, rotation is given in pixel coordinate. Convert them to
the data coordinate and create a label using ClabelText
class. This way, the rotation of the clabel is along the
contour line always.

## ContourLabeler._add_label#call:self.ax.add_artist {lead}
Add label to plot here - useful for manual mode label selection

## ContourLabeler.add_label {doc}

        Add contour label using :class:`~matplotlib.text.Text` class.
        

## ContourLabeler.add_label_clabeltext {doc}

        Add contour label using :class:`ClabelText` class.
        

## ContourLabeler.add_label_clabeltext#param:self {post}
x, y, rotation is given in pixel coordinate. Convert them to
the data coordinate and create a label using ClabelText
class. This way, the rotation of the clabel is along the
contour line always.

## ContourLabeler.add_label_near {doc}

        Add a label near the point (x, y). If transform is None
        (default), (x, y) is in data coordinates; if transform is
        False, (x, y) is in display coordinates; otherwise, the
        specified transform will be used to translate (x, y) into
        display coordinates.

        Parameters
        ----------
        x, y : float
            The approximate location of the label.

        inline : bool, optional, default: True
            If *True* remove the segment of the contour beneath the label.

        inline_spacing : int, optional, default: 5
            Space in pixels to leave on each side of label when placing
            inline. This spacing will be exact for labels at locations where
            the contour is straight, less so for labels on curved contours.
        

## ContourLabeler.add_label_near#assign:conmin, segmin, imin, xmin, ymin {lead}
find the nearest contour _in screen units_

## ContourLabeler.add_label_near#assign:paths~1 {lead~1}
The calc_label_rot_and_inline routine requires that (xmin,ymin)
be a vertex in the path. So, if it isn't, add a vertex here

## ContourLabeler.add_label_near#assign:paths~1 {lead~2}
grab the paths from the collections

## ContourLabeler.add_label_near#assign:active_path {lead}
grab the correct segment

## ContourLabeler.add_label_near#assign:lc~1 {lead}
grab its vertices

## ContourLabeler.add_label_near#assign:xcmin {lead}
sort out where the new vertex should be added data-units

## ContourLabeler.add_label_near#if:not np.allclose(xcmin, lc[imin]) {lead}
if there isn't a vertex close enough

## ContourLabeler.add_label_near#if:not np.allclose(xcmin, lc[imin])/assign:lc {lead}
insert new data into the vertex list

## ContourLabeler.add_label_near#if:not np.allclose(xcmin, lc[imin])/assign:paths[segmin] {lead}
replace the path with the new one

## ContourLabeler.add_label_near#assign:lmin {lead}
Get index of nearest level in subset of levels used for labeling

## ContourLabeler.add_label_near#assign:paths~2 {lead}
Coordinates of contour

## ContourLabeler.add_label_near#assign:slc {lead}
In pixel/screen space

## ContourLabeler.add_label_near#assign:lw~1 {lead}
Get label width for rotating labels and breaking contours

## ContourLabeler.add_label_near#assign:lw~2 {lead}
lw is in points.

## ContourLabeler.add_label_near#assign:lw~2 {trail}
scale to screen coordinates

## ContourLabeler.add_label_near#assign:lw~2 {post}
now lw in pixels

## ContourLabeler.add_label_near#if:inline~1 {lead}
Figure out label rotation.

## ContourLabeler.add_label_near#if:inline~2/call:paths.pop {lead}
Remove old, not looping over paths so we can do this up front

## ContourLabeler.add_label_near#if:inline~2/for:n in nlc {lead}
Add paths if not empty or single point

## ContourLabeler.pop_label {doc}
Defaults to removing last label, but any index can be supplied

## ContourLabeler.labels#for:icon, lev, fsize, cvalue in zip( self.labelIndiceList, self.labelLevelList, self.labelFontSizeList, self.labelCValueList)/assign:lw~2 {trail}
scale to screen coordinates

## ContourLabeler.labels#for:icon, lev, fsize, cvalue in zip( self.labelIndiceList, self.labelLevelList, self.labelFontSizeList, self.labelCValueList)/for:segNum, linepath in enumerate(paths)/assign:lc {trail}
Line contour

## ContourLabeler.labels#for:icon, lev, fsize, cvalue in zip( self.labelIndiceList, self.labelLevelList, self.labelFontSizeList, self.labelCValueList)/for:segNum, linepath in enumerate(paths)/assign:slc0/arg:lc {trail}
Line contour in screen coords

## ContourLabeler.labels#for:icon, lev, fsize, cvalue in zip( self.labelIndiceList, self.labelLevelList, self.labelFontSizeList, self.labelCValueList)/for:segNum, linepath in enumerate(paths)/if:_is_closed_polygon(lc) {lead}
For closed polygons, add extra point to avoid division by
zero in print_label and locate_label.  Other than these
functions, this is not necessary and should probably be
eventually removed.

## ContourLabeler.labels#for:icon, lev, fsize, cvalue in zip( self.labelIndiceList, self.labelLevelList, self.labelFontSizeList, self.labelCValueList)/for:segNum, linepath in enumerate(paths)/if:self.print_label(slc, lw) {lead}
Check if long enough for a label

## ContourLabeler.labels#for:icon, lev, fsize, cvalue in zip( self.labelIndiceList, self.labelLevelList, self.labelFontSizeList, self.labelCValueList)/for:segNum, linepath in enumerate(paths)/if:self.print_label(slc, lw)/call:add_label {lead}
Actually add the label

## ContourLabeler.labels#for:icon, lev, fsize, cvalue in zip( self.labelIndiceList, self.labelLevelList, self.labelFontSizeList, self.labelCValueList)/for:segNum, linepath in enumerate(paths)/if:self.print_label(slc, lw)/if:inline~2 {lead}
If inline, add new contours

## ContourLabeler.labels#for:icon, lev, fsize, cvalue in zip( self.labelIndiceList, self.labelLevelList, self.labelFontSizeList, self.labelCValueList)/for:segNum, linepath in enumerate(paths)/if:self.print_label(slc, lw)/if:inline~2/for:n in new/if:len(n) > 1 {lead}
Add path if not empty or single point

## ContourLabeler.labels#for:icon, lev, fsize, cvalue in zip( self.labelIndiceList, self.labelLevelList, self.labelFontSizeList, self.labelCValueList)/for:segNum, linepath in enumerate(paths)/if:self.print_label(slc, lw)/else {trail}
If not adding label, keep old path

## ContourLabeler.labels#for:icon, lev, fsize, cvalue in zip( self.labelIndiceList, self.labelLevelList, self.labelFontSizeList, self.labelCValueList)/if:inline {lead}
After looping over all segments on a contour, remove old
paths and add new ones if inlining

## _find_closest_point_on_leg {doc}
Find the closest point to p0 on line segment connecting p1 and p2.

## _find_closest_point_on_leg#if:np.all(p2 == p1) {lead}
handle degenerate case

## _find_closest_point_on_leg#assign:proj {lead}
project on to line segment to find closest point

## _find_closest_point_on_leg#assign:d {lead}
find squared distance

## _is_closed_polygon {doc}

    Return whether first and last object in a sequence are the same. These are
    presumably coordinates on a polygonal curve, in which case this function
    tests if that curve is closed.
    

## _find_closest_point_on_path {doc}

    Parameters
    ----------
    lc : coordinates of vertices
    point : coordinates of test point
    

## _find_closest_point_on_path#assign:ds {lead}
find index of closest vertex for this segment

## _find_closest_point_on_path#assign:legs {lead}
build list of legs before and after this vertex

## ContourSet {doc}

    Store a set of contour lines or filled regions.

    User-callable method: `~.axes.Axes.clabel`

    Parameters
    ----------
    ax : `~.axes.Axes`

    levels : [level0, level1, ..., leveln]
        A list of floating point numbers indicating the contour
        levels.

    allsegs : [level0segs, level1segs, ...]
        List of all the polygon segments for all the *levels*.
        For contour lines ``len(allsegs) == len(levels)``, and for
        filled contour regions ``len(allsegs) = len(levels)-1``. The lists
        should look like::

            level0segs = [polygon0, polygon1, ...]
            polygon0 = array_like [[x0,y0], [x1,y1], ...]

    allkinds : ``None`` or [level0kinds, level1kinds, ...]
        Optional list of all the polygon vertex kinds (code types), as
        described and used in Path. This is used to allow multiply-
        connected paths such as holes within filled polygons.
        If not ``None``, ``len(allkinds) == len(allsegs)``. The lists
        should look like::

            level0kinds = [polygon0kinds, ...]
            polygon0kinds = [vertexcode0, vertexcode1, ...]

        If *allkinds* is not ``None``, usually all polygons for a
        particular contour level are grouped together so that
        ``level0segs = [polygon0]`` and ``level0kinds = [polygon0kinds]``.

    **kwargs
        Keyword arguments are as described in the docstring of
        `~.axes.Axes.contour`.

    Attributes
    ----------
    ax
        The axes object in which the contours are drawn.

    collections
        A silent_list of LineCollections or PolyCollections.

    levels
        Contour levels.

    layers
        Same as levels for line contours; half-way between
        levels for filled contours.  See :meth:`_process_colors`.
    

## ContourSet.__init__ {doc}

        Draw contour lines or filled regions, depending on
        whether keyword arg *filled* is ``False`` (default) or ``True``.

        Call signature::

            ContourSet(ax, levels, allsegs, [allkinds], **kwargs)

        Parameters
        ----------
        ax : `~.axes.Axes`
            The `~.axes.Axes` object to draw on.

        levels : [level0, level1, ..., leveln]
            A list of floating point numbers indicating the contour
            levels.

        allsegs : [level0segs, level1segs, ...]
            List of all the polygon segments for all the *levels*.
            For contour lines ``len(allsegs) == len(levels)``, and for
            filled contour regions ``len(allsegs) = len(levels)-1``. The lists
            should look like::

                level0segs = [polygon0, polygon1, ...]
                polygon0 = array_like [[x0,y0], [x1,y1], ...]

        allkinds : [level0kinds, level1kinds, ...], optional
            Optional list of all the polygon vertex kinds (code types), as
            described and used in Path. This is used to allow multiply-
            connected paths such as holes within filled polygons.
            If not ``None``, ``len(allkinds) == len(allsegs)``. The lists
            should look like::

                level0kinds = [polygon0kinds, ...]
                polygon0kinds = [vertexcode0, vertexcode1, ...]

            If *allkinds* is not ``None``, usually all polygons for a
            particular contour level are grouped together so that
            ``level0segs = [polygon0]`` and ``level0kinds = [polygon0kinds]``.

        **kwargs
            Keyword arguments are as described in the docstring of
            `~axes.Axes.contour`.
        

## ContourSet.__init__#if:self.antialiased is None and self.filled/assign:self.antialiased {trail}
eliminate artifacts; we are not

## ContourSet.__init__#if:self.antialiased is None and self.filled/assign:self.antialiased {post~1}
stroking the boundaries.

## ContourSet.__init__#if:self.antialiased is None and self.filled/assign:self.antialiased {post~2}
The default for line contours will be taken from the
LineCollection default, which uses :rc:`lines.antialiased`.

## ContourSet.__init__#if:self.colors is not None/assign:extend_min {lead}
Handle the case where colors are given for the extended
parts of the contour.

## ContourSet.__init__#if:self.colors is not None/assign:total_levels {lead}
if we are extending the lower end, and we've been given enough
colors then skip the first color in the resulting cmap. For the
extend_max case we don't need to worry about passing more colors
than ncolors as ListedColormap will clip.

## ContourSet.labelTexts {lead}
label lists must be initialized here

## ContourSet.__init__#call:cm.ScalarMappable.__init__ {lead}
sets self.cmap, norm if needed;

## ContourSet.__init__#if:self.filled~2/assign:lowers, uppers {lead}
Lower and upper contour levels.

## ContourSet.__init__#if:self.filled~2/if:self.allkinds is None {lead}
Ensure allkinds can be zipped below.

## ContourSet.__init__#if:self.filled~2/assign:zorder {lead}
Default zorder taken from Collection

## ContourSet.__init__#if:self.filled~2/else/assign:zorder {lead}
Default zorder taken from LineCollection

## ContourSet.__init__#call:self.changed {trail}
set the colors

## ContourSet.get_transform {doc}

        Return the :class:`~matplotlib.transforms.Transform`
        instance used by this ContourSet.
        

## ContourSet.__getstate__#assign:state['_contour_generator'] {lead}
the C object _contour_generator cannot currently be pickled. This
isn't a big issue as it is not actually used once the contour has
been calculated.

## ContourSet.legend_elements {doc}

        Return a list of artists and labels suitable for passing through
        to :func:`plt.legend` which represent this ContourSet.

        The labels have the form "0 < x <= 1" stating the data ranges which
        the artists represent.

        Parameters
        ----------
        variable_name : str
            The string used inside the inequality used on the labels.

        str_format : function: float -> str
            Function used to format the numbers in the labels.

        Returns
        -------
        artists : List[`.Artist`]
            A list of the artists.

        labels : List[str]
            A list of the labels.

        

## ContourSet.legend_elements#if:self.filled/else/for:collection, level in zip(self.collections, self.levels)/assign:level {lead}
format the level for insertion into the labels

## ContourSet._process_args {doc}

        Process *args* and *kwargs*; override in derived classes.

        Must set self.levels, self.zmin and self.zmax, and update axes
        limits.
        

## ContourSet._process_args#if:self.filled {lead}
Check lengths of levels and allsegs.

## ContourSet._process_args#if:self.allkinds is not None and len(self.allkinds) != len(self.allsegs) {lead}
Check length of allkinds.

## ContourSet._process_args#assign:flatseglist {lead}
Determine x,y bounds and update axes data limits.

## ContourSet._get_allsegs_and_allkinds {doc}

        Override in derived classes to create and return allsegs and allkinds.
        allkinds can be None.
        

## ContourSet._get_lowers_and_uppers {doc}

        Return (lowers,uppers) for filled contours.
        

## ContourSet._get_lowers_and_uppers#if:self.zmin == lowers[0]/assign:lowers {lead}
Include minimum values in lowest interval

## ContourSet._get_lowers_and_uppers#if:self.zmin == lowers[0]/assign:lowers {trail}
so we don't change self._levels

## ContourSet.changed#for:color, hatch, collection in zip(tcolors, hatches, self.collections)/if:self.filled/call:collection.set_hatch {lead}
update the collection's hatch (may be None)

## ContourSet.changed#call:cm.ScalarMappable.changed {lead}
add label colors

## ContourSet._autolev {doc}

        Select contour levels to span the data.

        The target number of levels, *N*, is used only when the
        scale is not log and default locator is used.

        We need two more levels for filled contours than for
        line contours, because for the latter we need to specify
        the lower and upper boundary of each range. For example,
        a single contour boundary, say at z = 0, requires only
        one contour line, but two filled regions, and therefore
        three levels to provide boundaries for both regions.
        

## ContourSet._autolev#assign:under {lead}
Trim excess levels the locator may have supplied.

## ContourSet._contour_level_args {doc}

        Determine the contour levels and store in self.levels.
        

## ContourSet._contour_level_args#if:self.levels is None/if:len(args) == 0/assign:levels_arg {trail}
Default, hard-wired.

## ContourSet._process_levels {doc}

        Assign values to :attr:`layers` based on :attr:`levels`,
        adding extended layers as needed if contours are filled.

        For line contours, layers simply coincide with levels;
        a line is a thin layer.  No extended levels are needed
        with line contours.
        

## ContourSet._levels {lead}
Make a private _levels to include extended regions; we
want to leave the original levels attribute unchanged.
(Colorbar needs this even for line contours.)

## ContourSet._process_levels#if:self.logscale~2 {lead}
Layer values are mid-way between levels in screen space.

## ContourSet._process_levels#if:self.logscale~2/assign:self.layers {lead}
Avoid overflow by taking sqrt before multiplying.

## ContourSet._process_colors {doc}

        Color argument processing for contouring.

        Note that we base the color mapping on the contour levels
        and layers, not on the actual range of the Z values.  This
        means we don't have to worry about bad values in Z, and we
        always have the full dynamic range available for the selected
        levels.

        The color is based on the midpoint of the layer, except for
        extended end layers.  By default, the norm vmin and vmax
        are the extreme values of the non-extended levels.  Hence,
        the layer color extremes are not the extreme values of
        the colormap itself, but approach those values as the number
        of levels increases.  An advantage of this scheme is that
        line contours, when added to filled contours, take on
        colors that are consistent with those of the filled regions;
        for example, a contour line on the boundary between two
        regions will have a color intermediate between those
        of the regions.

        

## ContourSet._process_colors#if:self.colors is not None/assign:i0, i1 {lead}
Generate integers for direct indexing.

## ContourSet._process_colors#if:self.colors is not None/if:self.filled/if:self.extend in ('both', 'min') {lead}
Out of range indices for over and under:

## ContourSet._process_colors#if:self.extend in ('both', 'max', 'min') {post}
self.tcolors are set by the "changed" method

## ContourSet.get_alpha {doc}
returns alpha to be applied to all ContourSet artists

## ContourSet.set_alpha {doc}

        Set the alpha blending value for all ContourSet artists.
        *alpha* must be between 0 (transparent) and 1 (opaque).
        

## ContourSet.find_nearest_contour {doc}

        Finds contour that is closest to a point.  Defaults to
        measuring distance in pixels (screen space - useful for manual
        contour labeling), but this can be controlled via a keyword
        argument.

        Returns a tuple containing the contour, segment, index of
        segment, x & y of segment point and distance to minimum point.

        Optional keyword arguments:

          *indices*:
            Indexes of contour levels to consider when looking for
            nearest point.  Defaults to using all levels.

          *pixel*:
            If *True*, measure distance in pixel space, if not, measure
            distance in axes space.  Defaults to *True*.

        

## ContourSet.find_nearest_contour#if:indices is None {lead}
This function uses a method that is probably quite
inefficient based on converting each contour segment to
pixel coordinates and then comparing the given point to
those coordinates for each contour.  This will probably be
quite slow for complex contours, but for normal use it works
sufficiently well that the time is not noticeable.
Nonetheless, improvements could probably be made.

## ContourSet.find_nearest_contour#for:icon in indices/for:segNum, linepath in enumerate(paths)/if:pixel {lead}
transfer all data points to screen coordinates if desired

## QuadContourSet {doc}

    Create and store a set of contour lines or filled regions.

    User-callable method: `~axes.Axes.clabel`

    Attributes
    ----------
    ax
        The axes object in which the contours are drawn.

    collections
        A silent_list of LineCollections or PolyCollections.

    levels
        Contour levels.

    layers
        Same as levels for line contours; half-way between
        levels for filled contours. See :meth:`_process_colors` method.
    

## QuadContourSet._process_args {doc}

        Process args and kwargs.
        

## QuadContourSet._process_args#if:isinstance(args[0], QuadContourSet)/else/if:t != self.ax.transData and any(t.contains_branch_seperately(self.ax.transData)) {lead}
if the transform is not trans data, and some part of it
contains transData, transform the xs and ys to data coordinates

## QuadContourSet._get_allsegs_and_allkinds {doc}
Compute ``allsegs`` and ``allkinds`` using C extension.

## QuadContourSet._check_xyz {doc}

        For functions like contour, check that the dimensions
        of the input arrays match; if x and y are 1D, convert
        them to 2D using meshgrid.

        Possible change: I think we should make and use an ArgumentError
        Exception class (here and elsewhere).
        

## QuadContourSet._initialize_x_y {doc}

        Return X, Y arrays such that contour(Z) will match imshow(Z)
        if origin is not None.
        The center of pixel Z[i,j] depends on origin:
        if origin is None, x = j, y = i;
        if origin is 'lower', x = j + 0.5, y = i + 0.5;
        if origin is 'upper', x = j + 0.5, y = Nrows - i - 0.5
        If extent is not None, x and y will be scaled to match,
        as in imshow.
        If origin is None and extent is not None, then extent
        will give the minimum and maximum values of x and y.
        

## QuadContourSet._initialize_x_y#if:self.origin is None {trail}
Not for image-matching.

## QuadContourSet._initialize_x_y#if:self.extent is None {lead}
Match image behavior:
