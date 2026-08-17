---
style: numpy
---

## <module> {doc}

Classes to support contour plotting and labelling for the Axes class.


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
    

## _contour_labeler_event_handler#if:is_button and event.button == MouseButton.MIDDLE or is_key and event.key in ["escape", "enter"] {lead}
Quit (even if not in infinite mode; this is consistent with
MATLAB and sometimes quite useful, but will require the user to
test how many points were actually returned before using data).

## _contour_labeler_event_handler#if:is_button and event.button == MouseButton.MIDDLE or is_key and event.key in ["escape", "enter"]/elif:is_button and event.button == MouseButton.RIGHT or is_key and event.key in ["backspace", "delete"] {lead}
Pop last click.

## _contour_labeler_event_handler#if:is_button and event.button == MouseButton.MIDDLE or is_key and event.key in ["escape", "enter"]/elif:is_button and event.button == MouseButton.RIGHT or is_key and event.key in ["backspace", "delete"]/if:not inline {lead}
Unfortunately, if one is doing inline labels, then there is currently
no way to fix the broken contour - once humpty-dumpty is broken, he
can't be put back together.  In inline mode, this does nothing.

## _contour_labeler_event_handler#if:is_button and event.button == MouseButton.MIDDLE or is_key and event.key in ["escape", "enter"]/elif:is_button and event.button == MouseButton.LEFT or is_key and event.key is not None {lead}
Add new click.

## _contour_labeler_event_handler#if:is_button and event.button == MouseButton.MIDDLE or is_key and event.key in ["escape", "enter"]/elif:is_button and event.button == MouseButton.RIGHT or is_key and event.key in ["backspace", "delete"]/if:not inline {post}
On macOS/gtk, some keys return None.

## ContourLabeler {doc}
Mixin to provide labelling capability to `.ContourSet`.

## ContourLabeler.clabel {doc}

        Label a contour plot.

        Adds labels to line contours in this `.ContourSet` (which inherits from
        this mixin class).

        Parameters
        ----------
        levels : array-like, optional
            A list of level values, that should be labeled. The list must be
            a subset of ``cs.levels``. If not given, all levels are labeled.

        fontsize : str or float, default: :rc:`font.size`
            Size in points or relative size e.g., 'smaller', 'x-large'.
            See `.Text.set_size` for accepted string values.

        colors : color or colors or None, default: None
            The label colors:

            - If *None*, the color of each label matches the color of
              the corresponding contour.

            - If one string color, e.g., *colors* = 'r' or *colors* =
              'red', all labels will be plotted in this color.

            - If a tuple of colors (string, float, rgb, etc), different labels
              will be plotted in different colors in the order specified.

        inline : bool, default: True
            If ``True`` the underlying contour is removed where the label is
            placed.

        inline_spacing : float, default: 5
            Space in pixels to leave on each side of label when placing inline.

            This spacing will be exact for labels at locations where the
            contour is straight, less so for labels on curved contours.

        fmt : `.Formatter` or str or callable or dict, optional
            How the levels are formatted:

            - If a `.Formatter`, it is used to format all levels at once, using
              its `.Formatter.format_ticks` method.
            - If a str, it is interpreted as a %-style format string.
            - If a callable, it is called with one level at a time and should
              return the corresponding label.
            - If a dict, it should directly map levels to labels.

            The default is to use a standard `.ScalarFormatter`.

        manual : bool or iterable, default: False
            If ``True``, contour labels will be placed manually using
            mouse clicks. Click the first button near a contour to
            add a label, click the second button (or potentially both
            mouse buttons at once) to finish adding labels. The third
            button can be used to remove the last label added, but
            only if labels are not inline. Alternatively, the keyboard
            can be used to select label locations (enter to end label
            placement, delete or backspace act like the third mouse button,
            and any other key will select a label location).

            *manual* can also be an iterable object of (x, y) tuples.
            Contour labels will be created as if mouse is clicked at each
            (x, y) position.

        rightside_up : bool, default: True
            If ``True``, label rotations will always be plus
            or minus 90 degrees from level.

        use_clabeltext : bool, default: False
            If ``True``, `.ClabelText` class (instead of `.Text`) is used to
            create labels. `ClabelText` recalculates rotation angles
            of texts during the drawing time, therefore this can be used if
            aspect of the axes changes.

        zorder : float or None, default: ``(2 + contour.get_zorder())``
            zorder of the contour labels.

        Returns
        -------
        labels
            A list of `.Text` instances for the labels.
        

## ContourLabeler.clabel#if:fmt is None {lead}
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
Return whether a contour is long enough to hold a label.

## ContourLabeler.too_close {doc}
Return whether a label is already near this location.

## ContourLabeler._get_nth_label_width {doc}
Return the width of the *nth* label, in pixels.

## ContourLabeler.get_label_width {doc}
Return the width of the label in points.

## ContourLabeler.set_label_props {doc}
Set the label properties - color, fontsize, text.

## ContourLabeler.get_text {doc}
Get the text of the label.

## ContourLabeler.locate_label {doc}

        Find good place to draw a label (relatively flat part of the contour).
        

## ContourLabeler.locate_label#assign:xx {lead}
Split contour into blocks of length ``block_size``, filling the last
block by cycling the contour start (per `np.resize` semantics).  (Due
to cycling, the index returned is taken modulo ctr_size.)

## ContourLabeler.locate_label#with:np.errstate(divide='ignore', invalid='ignore') {lead}
Ignore warning that divide by zero throws, as this is a valid option

## ContourLabeler.locate_label#assign:hbsize {lead}
Labels are drawn in the middle of the block (``hbsize``) where the
contour is the closest (per ``distances``) to a straight line, but
not `too_close()` to a preexisting label.

## ContourLabeler.locate_label#for:idx in np.append(adist, adist[0]) {lead}
If all candidates are `too_close()`, go back to the straightest part
(``adist[0]``).

## ContourLabeler.calc_label_rot_and_inline {doc}

        Calculate the appropriate label rotation given the linecontour
        coordinates in screen units, the index of the label location and the
        label width.

        If *lc* is not None or empty, also break contours and compute
        inlining.

        *spacing* is the empty space to leave around the label, in pixels.

        Both tasks are done together to avoid calculating path lengths
        multiple times, which is relatively costly.

        The method used here involves computing the path length along the
        contour in pixel coordinates and then looking approximately (label
        width / 2) away from central point to determine rotation and then to
        break contour if desired.
        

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

## ContourLabeler._add_label#call:self.axes.add_artist {lead}
Add label to plot here - useful for manual mode label selection

## ContourLabeler.add_label {doc}

        Add contour label using :class:`~matplotlib.text.Text` class.
        

## ContourLabeler.add_label_clabeltext {doc}

        Add contour label using :class:`ClabelText` class.
        

## ContourLabeler.add_label_clabeltext#assign:t {lead}
x, y, rotation is given in pixel coordinate. Convert them to
the data coordinate and create a label using ClabelText
class. This way, the rotation of the clabel is along the
contour line always.

## ContourLabeler.add_label_near {doc}

        Add a label near the point ``(x, y)``.

        Parameters
        ----------
        x, y : float
            The approximate location of the label.
        inline : bool, default: True
            If *True* remove the segment of the contour beneath the label.
        inline_spacing : int, default: 5
            Space in pixels to leave on each side of label when placing
            inline. This spacing will be exact for labels at locations where
            the contour is straight, less so for labels on curved contours.
        transform : `.Transform` or `False`, default: ``self.axes.transData``
            A transform applied to ``(x, y)`` before labeling.  The default
            causes ``(x, y)`` to be interpreted as data coordinates.  `False`
            is a synonym for `.IdentityTransform`; i.e. ``(x, y)`` should be
            interpreted as display coordinates.
        

## ContourLabeler.add_label_near#assign:conmin, segmin, imin, xmin, ymin {lead}
find the nearest contour _in screen units_

## ContourLabeler.add_label_near#assign:paths {lead}
calc_label_rot_and_inline() requires that (xmin, ymin)
be a vertex in the path. So, if it isn't, add a vertex here

## ContourLabeler.add_label_near#assign:paths {trail}
paths of correct coll.

## ContourLabeler.add_label_near#assign:lc {trail}
vertices of correct segment

## ContourLabeler.add_label_near#assign:xcmin {lead}
Where should the new vertex be added in data-units?

## ContourLabeler.add_label_near#if:not np.allclose(xcmin, lc[imin])/assign:lc {lead}
No vertex is close enough, so add a new point in the vertices and
replace the path by the new one.

## ContourLabeler.add_label_near#assign:lmin {lead}
Get index of nearest level in subset of levels used for labeling

## ContourLabeler.add_label_near#assign:lw {lead}
Get label width for rotating labels and breaking contours

## ContourLabeler.add_label_near#assign:rotation, nlc {lead}
Figure out label rotation.

## ContourLabeler.add_label_near#assign:rotation, nlc/arg:self.axes.transData.transform(lc)/arg:lc {trail}
to pixel space.

## ContourLabeler.add_label_near#if:inline/call:paths.pop {lead}
Remove old, not looping over paths so we can do this up front

## ContourLabeler.add_label_near#if:inline/for:n in nlc {lead}
Add paths if not empty or single point

## ContourLabeler.pop_label {doc}
Defaults to removing last label, but any index can be supplied

## ContourLabeler.labels#for:idx, (icon, lev, cvalue) in enumerate(zip( self.labelIndiceList, self.labelLevelList, self.labelCValueList, ))/for:segNum, linepath in enumerate(paths)/assign:lc {trail}
Line contour

## ContourLabeler.labels#for:idx, (icon, lev, cvalue) in enumerate(zip( self.labelIndiceList, self.labelLevelList, self.labelCValueList, ))/for:segNum, linepath in enumerate(paths)/assign:slc/arg:lc {trail}
Line contour in screen coords

## ContourLabeler.labels#for:idx, (icon, lev, cvalue) in enumerate(zip( self.labelIndiceList, self.labelLevelList, self.labelCValueList, ))/for:segNum, linepath in enumerate(paths)/if:self.print_label(slc, lw) {lead}
Check if long enough for a label

## ContourLabeler.labels#for:idx, (icon, lev, cvalue) in enumerate(zip( self.labelIndiceList, self.labelLevelList, self.labelCValueList, ))/for:segNum, linepath in enumerate(paths)/if:self.print_label(slc, lw)/call:add_label {lead}
Actually add the label

## ContourLabeler.labels#for:idx, (icon, lev, cvalue) in enumerate(zip( self.labelIndiceList, self.labelLevelList, self.labelCValueList, ))/for:segNum, linepath in enumerate(paths)/if:self.print_label(slc, lw)/if:inline {lead}
If inline, add new contours

## ContourLabeler.labels#for:idx, (icon, lev, cvalue) in enumerate(zip( self.labelIndiceList, self.labelLevelList, self.labelCValueList, ))/for:segNum, linepath in enumerate(paths)/if:self.print_label(slc, lw)/if:inline/for:n in new/if:len(n) > 1 {lead}
Add path if not empty or single point

## ContourLabeler.labels#for:idx, (icon, lev, cvalue) in enumerate(zip( self.labelIndiceList, self.labelLevelList, self.labelCValueList, ))/for:segNum, linepath in enumerate(paths)/if:self.print_label(slc, lw)/else {trail}
If not adding label, keep old path

## ContourLabeler.labels#for:idx, (icon, lev, cvalue) in enumerate(zip( self.labelIndiceList, self.labelLevelList, self.labelCValueList, ))/if:inline {lead}
After looping over all segments on a contour, replace old paths
by new ones if inlining.

## _is_closed_polygon {doc}

    Return whether first and last object in a sequence are the same. These are
    presumably coordinates on a polygonal curve, in which case this function
    tests if that curve is closed.
    

## _find_closest_point_on_path {doc}

    Parameters
    ----------
    xys : (N, 2) array-like
        Coordinates of vertices.
    p : (float, float)
        Coordinates of point.

    Returns
    -------
    d2min : float
        Minimum square distance of *p* to *xys*.
    proj : (float, float)
        Projection of *p* onto *xys*.
    imin : (int, int)
        Consecutive indices of vertices of segment in *xys* where *proj* is.
        Segments are considered as including their end-points; i.e if the
        closest point on the path is a node in *xys* with index *i*, this
        returns ``(i-1, i)``.  For the special case where *xys* is a single
        point, this returns ``(0, 0)``.
    

## _find_closest_point_on_path#assign:dxys {trail}
Individual segment vectors.

## _find_closest_point_on_path#assign:norms[norms == 0] {trail}
For zero-length segment, replace 0/0 by 0/1.

## _find_closest_point_on_path#assign:rel_projs {lead}
Project onto each segment in relative 0-1 coords.

## _find_closest_point_on_path#assign:projs {trail}
Projs. onto each segment, in (x, y).

## _find_closest_point_on_path#assign:d2s/arg:axis {trail}
Squared distances.

## ContourSet {doc}

    Store a set of contour lines or filled regions.

    User-callable method: `~.Axes.clabel`

    Parameters
    ----------
    ax : `~.axes.Axes`

    levels : [level0, level1, ..., leveln]
        A list of floating point numbers indicating the contour levels.

    allsegs : [level0segs, level1segs, ...]
        List of all the polygon segments for all the *levels*.
        For contour lines ``len(allsegs) == len(levels)``, and for
        filled contour regions ``len(allsegs) = len(levels)-1``. The lists
        should look like ::

            level0segs = [polygon0, polygon1, ...]
            polygon0 = [[x0, y0], [x1, y1], ...]

    allkinds : ``None`` or [level0kinds, level1kinds, ...]
        Optional list of all the polygon vertex kinds (code types), as
        described and used in Path. This is used to allow multiply-
        connected paths such as holes within filled polygons.
        If not ``None``, ``len(allkinds) == len(allsegs)``. The lists
        should look like ::

            level0kinds = [polygon0kinds, ...]
            polygon0kinds = [vertexcode0, vertexcode1, ...]

        If *allkinds* is not ``None``, usually all polygons for a
        particular contour level are grouped together so that
        ``level0segs = [polygon0]`` and ``level0kinds = [polygon0kinds]``.

    **kwargs
        Keyword arguments are as described in the docstring of
        `~.Axes.contour`.

    %(contour_set_attributes)s
    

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
            should look like ::

                level0segs = [polygon0, polygon1, ...]
                polygon0 = [[x0, y0], [x1, y1], ...]

        allkinds : [level0kinds, level1kinds, ...], optional
            Optional list of all the polygon vertex kinds (code types), as
            described and used in Path. This is used to allow multiply-
            connected paths such as holes within filled polygons.
            If not ``None``, ``len(allkinds) == len(allsegs)``. The lists
            should look like ::

                level0kinds = [polygon0kinds, ...]
                polygon0kinds = [vertexcode0, vertexcode1, ...]

            If *allkinds* is not ``None``, usually all polygons for a
            particular contour level are grouped together so that
            ``level0segs = [polygon0]`` and ``level0kinds = [polygon0kinds]``.

        **kwargs
            Keyword arguments are as described in the docstring of
            `~.Axes.contour`.
        

## ContourSet.__init__#if:self.antialiased is None and self.filled/assign:self.antialiased {lead}
Eliminate artifacts; we are not stroking the boundaries.

## ContourSet.__init__#if:self.antialiased is None and self.filled/assign:self.antialiased {post}
The default for line contours will be taken from the
LineCollection default, which uses :rc:`lines.antialiased`.

## ContourSet.__init__#if:self.negative_linestyles is None {lead}
If negative_linestyles was not defined as a kwarg,
define negative_linestyles with rcParams

## ContourSet.__init__#if:self.colors is not None/assign:use_set_under_over {lead}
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

## ContourSet.allkinds {lead}
allsegs specified in constructor may or may not have allkinds as
well.  Must ensure allkinds can be zipped below.

## ContourSet.__init__#if:self.filled/assign:lowers, uppers {lead}
Lower and upper contour levels.

## ContourSet._contour_zorder {lead}
Default zorder taken from Collection

## ContourSet.__init__#if:self.filled/else/assign:self._contour_zorder {lead}
Default zorder taken from LineCollection, which is higher than
for filled contours so that lines are displayed on top.

## ContourSet.__init__#call:self.changed {trail}
set the colors

## ContourSet.get_transform {doc}
Return the `.Transform` instance used by this ContourSet.

## ContourSet.__getstate__#assign:state['_contour_generator'] {lead}
the C object _contour_generator cannot currently be pickled. This
isn't a big issue as it is not actually used once the contour has
been calculated.

## ContourSet.legend_elements {doc}

        Return a list of artists and labels suitable for passing through
        to `~.Axes.legend` which represent this ContourSet.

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
        artists : list[`.Artist`]
            A list of the artists.
        labels : list[str]
            A list of the labels.
        

## ContourSet.legend_elements#if:self.filled/else/for:collection, level in zip(self.collections, self.levels)/assign:level {lead}
format the level for insertion into the labels

## ContourSet._process_args {doc}

        Process *args* and *kwargs*; override in derived classes.

        Must set self.levels, self.zmin and self.zmax, and update axes limits.
        

## ContourSet._process_args#if:self.filled {lead}
Check lengths of levels and allsegs.

## ContourSet._process_args#if:self.allkinds is not None and len(self.allkinds) != len(self.allsegs) {lead}
Check length of allkinds.

## ContourSet._process_args#assign:flatseglist {lead}
Determine x, y bounds and update axes data limits.

## ContourSet._get_allsegs_and_allkinds {doc}
Compute ``allsegs`` and ``allkinds`` using C extension.

## ContourSet._get_lowers_and_uppers {doc}

        Return ``(lowers, uppers)`` for filled contours.
        

## ContourSet._get_lowers_and_uppers#if:self.zmin == lowers[0]/assign:lowers {lead}
Include minimum values in lowest interval

## ContourSet._get_lowers_and_uppers#if:self.zmin == lowers[0]/assign:lowers {trail}
so we don't change self._levels

## ContourSet._make_paths {doc}

        Create and return Path objects for the specified segments and optional
        kind codes.  segs is a list of numpy arrays, each array is either a
        closed line loop or open line strip of 2D points with a shape of
        (npoints, 2).  kinds is either None or a list (with the same length as
        segs) of numpy arrays, each array is of shape (npoints,) and contains
        the kinds codes for the corresponding line in segs.  If kinds is None
        then the Path constructor creates the kind codes assuming that the line
        is an open strip.
        

## ContourSet.changed#if:not hasattr(self, "cvalues")/call:cm.ScalarMappable.changed {lead}
Just return after calling the super() changed function

## ContourSet.changed#call:self.norm.autoscale_None {lead}
Force an autoscale immediately because self.to_rgba() calls
autoscale_None() internally with the data passed to it,
so if vmin/vmax are not set yet, this would override them with
content from *cvalues* rather than levels like we want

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

## ContourSet._process_contour_level_args {doc}

        Determine the contour levels and store in self.levels.
        

## ContourSet._process_contour_level_args#if:self.levels is None/if:len(args) == 0/assign:levels_arg {trail}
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

        Note that we base the colormapping on the contour levels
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
Return alpha to be applied to all ContourSet artists.

## ContourSet.set_alpha {doc}

        Set the alpha blending value for all ContourSet artists.
        *alpha* must be between 0 (transparent) and 1 (opaque).
        

## ContourSet.find_nearest_contour {doc}

        Find the point in the contour plot that is closest to ``(x, y)``.

        This method does not support filled contours.

        Parameters
        ----------
        x, y : float
            The reference point.
        indices : list of int or None, default: None
            Indices of contour levels to consider.  If None (the default), all
            levels are considered.
        pixel : bool, default: True
            If *True*, measure distance in pixel (screen) space, which is
            useful for manual contour labeling; else, measure distance in axes
            space.

        Returns
        -------
        contour : `.Collection`
            The contour that is closest to ``(x, y)``.
        segment : int
            The index of the `.Path` in *contour* that is closest to
            ``(x, y)``.
        index : int
            The index of the path segment in *segment* that is closest to
            ``(x, y)``.
        xmin, ymin : float
            The point in the contour plot that is closest to ``(x, y)``.
        d2 : float
            The squared distance from ``(xmin, ymin)`` to ``(x, y)``.
        

## ContourSet.find_nearest_contour#if:self.filled {lead}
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

    This class is typically not instantiated directly by the user but by
    `~.Axes.contour` and `~.Axes.contourf`.

    %(contour_set_attributes)s
    

## QuadContourSet._process_args {doc}

        Process args and kwargs.
        

## QuadContourSet._process_args#if:isinstance(args[0], QuadContourSet)/else/if:corner_mask is None/if:self._algorithm == "mpl2005"/assign:corner_mask {lead}
mpl2005 does not support corner_mask=True so if not
specifically requested then disable it.

## QuadContourSet._process_args#if:isinstance(args[0], QuadContourSet)/else/if:t != self.axes.transData and any(t.contains_branch_seperately(self.axes.transData)) {lead}
if the transform is not trans data, and some part of it
contains transData, transform the xs and ys to data coordinates

## QuadContourSet._check_xyz {doc}

        Check that the shapes of the input arrays match; if x and y are 1D,
        convert them to 2D using meshgrid.
        

## QuadContourSet._initialize_x_y {doc}

        Return X, Y arrays such that contour(Z) will match imshow(Z)
        if origin is not None.
        The center of pixel Z[i, j] depends on origin:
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
