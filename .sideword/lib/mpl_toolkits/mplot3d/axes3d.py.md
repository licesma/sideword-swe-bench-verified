---
style: numpy
---

## <module> {doc}

axes3d.py, original mplot3d version by John Porter
Created: 23 Sep 2005

Parts fixed by Reinier Heeres <reinier@heeres.eu>
Minor additions by Ben Axelrod <baxelrod@coroware.com>
Significant updates and revisions by Ben Root <ben.v.root@gmail.com>

Module containing Axes3D, an object which can plot 3D objects on a
2D matplotlib figure.


## Axes3D {doc}

    3D Axes object.

    .. note::

        As a user, you do not instantiate Axes directly, but use Axes creation
        methods instead; e.g. from `.pyplot` or `.Figure`:
        `~.pyplot.subplots`, `~.pyplot.subplot_mosaic` or `.Figure.add_axes`.
    

## Axes3D.__init__ {doc}

        Parameters
        ----------
        fig : Figure
            The parent figure.
        rect : tuple (left, bottom, width, height), default: None.
            The ``(left, bottom, width, height)`` axes position.
        elev : float, default: 30
            The elevation angle in degrees rotates the camera above and below
            the x-y plane, with a positive angle corresponding to a location
            above the plane.
        azim : float, default: -60
            The azimuthal angle in degrees rotates the camera about the z axis,
            with a positive angle corresponding to a right-handed rotation. In
            other words, a positive azimuth rotates the camera about the origin
            from its location along the +x axis towards the +y axis.
        roll : float, default: 0
            The roll angle in degrees rotates the camera about the viewing
            axis. A positive angle spins the camera clockwise, causing the
            scene to rotate counter-clockwise.
        sharez : Axes3D, optional
            Other Axes to share z-limits with.
        proj_type : {'persp', 'ortho'}
            The projection type, default 'persp'.
        box_aspect : 3-tuple of floats, default: None
            Changes the physical dimensions of the Axes3D, such that the ratio
            of the axis lengths in display units is x:y:z.
            If None, defaults to 4:4:3
        computed_zorder : bool, default: True
            If True, the draw order is computed based on the average position
            of the `.Artist`\\s along the view direction.
            Set to False if you want to manually control the order in which
            Artists are drawn on top of each other using their *zorder*
            attribute. This can be used for fine-tuning if the automatic order
            does not produce the desired result. Note however, that a manual
            zorder will only be correct for a limited view angle. If the figure
            is rotated by the user, it will look wrong from certain angles.
        focal_length : float, default: None
            For a projection type of 'persp', the focal length of the virtual
            camera. Must be > 0. If None, defaults to 1.
            For a projection type of 'ortho', must be set to either None
            or infinity (numpy.inf). If None, defaults to infinity.
            The focal length can be computed from a desired Field Of View via
            the equation: focal_length = 1/tan(FOV/2)

        **kwargs
            Other optional keyword arguments:

            %(Axes3D:kwdoc)s
        

## Axes3D.zz_dataLim {lead}
z-limits are encoded in the x-component of the Bbox, y is un-used

## Axes3D.__init__#call:self.view_init {lead}
inhibit autoscale_view until the axes are defined
they can't be defined until Axes.__init__ has been called

## Axes3D.__init__#call:super().set_axis_off {lead}
Disable drawing of axes by base class

## Axes3D.__init__#call:self.set_axis_on {lead}
Enable drawing of axes by Axes3D class

## Axes3D.fmt_zdata {lead}
func used to format z -- fall back on major formatters

## Axes3D.__init__#assign:pseudo_bbox {lead}
Calculate the pseudo-data width and height

## Axes3D.__init__#call:self.spines[:].set_visible {lead}
mplot3d currently manages its own spines and needs these turned off
for bounding box calculations

## Axes3D.convert_zunits {doc}

        For artists in an Axes, if the zaxis has units support,
        convert *z* using zaxis unit type
        

## Axes3D.set_top_view#assign:xdwl {lead}
this happens to be the right view for the viewing coordinates
moved up and to the left slightly to fit labels and axes

## Axes3D.set_top_view#assign:self.viewLim.intervalx {lead}
Set the viewing pane.

## Axes3D._init_axis {doc}
Init 3D axes; overrides creation of regular X/Y axes.

## Axes3D.get_zaxis {doc}
Return the ``ZAxis`` (`~.axis3d.Axis`) instance.

## Axes3D.set_aspect {doc}

        Set the aspect ratios.

        Parameters
        ----------
        aspect : {'auto', 'equal', 'equalxy', 'equalxz', 'equalyz'}
            Possible values:

            =========   ==================================================
            value       description
            =========   ==================================================
            'auto'      automatic; fill the position rectangle with data.
            'equal'     adapt all the axes to have equal aspect ratios.
            'equalxy'   adapt the x and y axes to have equal aspect ratios.
            'equalxz'   adapt the x and z axes to have equal aspect ratios.
            'equalyz'   adapt the y and z axes to have equal aspect ratios.
            =========   ==================================================

        adjustable : None or {'box', 'datalim'}, optional
            If not *None*, this defines which parameter will be adjusted to
            meet the required aspect. See `.set_adjustable` for further
            details.

        anchor : None or str or 2-tuple of float, optional
            If not *None*, this defines where the Axes will be drawn if there
            is extra space due to aspect constraints. The most common way to
            specify the anchor are abbreviations of cardinal directions:

            =====   =====================
            value   description
            =====   =====================
            'C'     centered
            'SW'    lower left corner
            'S'     middle of bottom edge
            'SE'    lower right corner
            etc.
            =====   =====================

            See `~.Axes.set_anchor` for further details.

        share : bool, default: False
            If ``True``, apply the settings to all shared Axes.

        See Also
        --------
        mpl_toolkits.mplot3d.axes3d.Axes3D.set_box_aspect
        

## Axes3D.set_aspect#if:aspect in ('equal', 'equalxy', 'equalxz', 'equalyz')/if:self._adjustable == 'datalim'/else {trail}
'box'

## Axes3D.set_aspect#if:aspect in ('equal', 'equalxy', 'equalxz', 'equalyz')/if:self._adjustable == 'datalim'/else/assign:box_aspect {lead}
Change the box aspect such that the ratio of the length of
the unmodified axis to the length of the diagonal
perpendicular to it remains unchanged.

## Axes3D._equal_aspect_axis_indices {doc}

        Get the indices for which of the x, y, z axes are constrained to have
        equal aspect ratios.

        Parameters
        ----------
        aspect : {'auto', 'equal', 'equalxy', 'equalxz', 'equalyz'}
            See descriptions in docstring for `.set_aspect()`.
        

## Axes3D._equal_aspect_axis_indices#assign:ax_indices {trail}
aspect == 'auto'

## Axes3D.set_box_aspect {doc}

        Set the Axes box aspect.

        The box aspect is the ratio of height to width in display
        units for each face of the box when viewed perpendicular to
        that face.  This is not to be confused with the data aspect (see
        `~.Axes3D.set_aspect`). The default ratios are 4:4:3 (x:y:z).

        To simulate having equal aspect in data space, set the box
        aspect to match your data range in each dimension.

        *zoom* controls the overall size of the Axes3D in the figure.

        Parameters
        ----------
        aspect : 3-tuple of floats or None
            Changes the physical dimensions of the Axes3D, such that the ratio
            of the axis lengths in display units is x:y:z.
            If None, defaults to (4, 4, 3).

        zoom : float, default: 1
            Control overall size of the Axes3D in the figure. Must be > 0.
        

## Axes3D.set_box_aspect#assign:aspect {lead}
default scale tuned to match the mpl32 appearance.

## Axes3D.apply_aspect#assign:trans {lead}
in the superclass, we would go through and actually deal with axis
scales and box/datalim. Those are all irrelevant - all we need to do
is make sure our coordinate system is square.

## Axes3D.apply_aspect#assign:fig_aspect {lead}
this is the physical aspect of the panel (or figure):

## Axes3D.draw#call:self.patch.draw {lead}
draw the background patch

## Axes3D.draw#assign:locator {lead}
first, set the aspect
this is duplicated from `axes._base._AxesBase.draw`
but must be called before any of the artist are drawn as
it adjusts the view limits and the size of the bounding box
of the Axes

## Axes3D.draw#assign:self.M {lead}
add the projection matrix to the renderer

## Axes3D.draw#if:self.computed_zorder/assign:zorder_offset {lead}
Calculate projection of collections and patches and zorder
them. Make sure they are drawn above the grids.

## Axes3D.draw#if:self._axis3don/for:axis in self._axis_map.values()~1 {lead}
Draw panes first

## Axes3D.draw#if:self._axis3don/for:axis in self._axis_map.values()~2 {lead}
Then axes

## Axes3D.draw#call:super().draw {lead}
Then rest

## Axes3D.update_datalim {doc}

        Not implemented in `~mpl_toolkits.mplot3d.axes3d.Axes3D`.
        

## Axes3D.set_zmargin {doc}

        Set padding of Z data limits prior to autoscaling.

        *m* times the data interval will be added to each end of that interval
        before it is used in autoscaling.  If *m* is negative, this will clip
        the data range instead of expanding it.

        For example, if your data is in the range [0, 2], a margin of 0.1 will
        result in a range [-0.2, 2.2]; a margin of -0.1 will result in a range
        of [0.2, 1.8].

        Parameters
        ----------
        m : float greater than -0.5
        

## Axes3D.margins {doc}

        Set or retrieve autoscaling margins.

        See `.Axes.margins` for full documentation.  Because this function
        applies to 3D Axes, it also takes a *z* argument, and returns
        ``(xmargin, ymargin, zmargin)``.
        

## Axes3D.autoscale {doc}

        Convenience method for simple axis view autoscaling.

        See `.Axes.autoscale` for full documentation.  Because this function
        applies to 3D Axes, *axis* can also be set to 'z', and setting *axis*
        to 'both' autoscales all three axes.
        

## Axes3D.auto_scale_xyz#if:np.shape(X) == np.shape(Y) {lead}
This updates the bounding boxes as to keep a record as to what the
minimum sized rectangular volume holds the data.

## Axes3D.auto_scale_xyz#call:self.autoscale_view {lead}
Let autoscale_view figure out how to use this data.

## Axes3D.autoscale_view {doc}

        Autoscale the view limits using the data limits.

        See `.Axes.autoscale_view` for full documentation.  Because this
        function applies to 3D Axes, it also takes a *scalez* argument.
        

## Axes3D.autoscale_view#if:tight is None {lead}
This method looks at the rectangular volume (see above)
of data and decides how to scale the view portal to fit it.

## Axes3D.autoscale_view#if:tight is None/if:not _tight/for:artist in self._children {lead}
if image data only just use the datalim

## Axes3D.get_w_lims {doc}
Get 3D world limits.

## Axes3D.set_zlim#decorator:_api.make_keyword_only {lead}
set_xlim, set_ylim are directly inherited from base Axes.

## Axes3D.set_zlim {doc}

        Set 3D z limits.

        See `.Axes.set_ylim` for full documentation
        

## Axes3D.get_xlim#return {lead}
docstring inherited

## Axes3D.get_ylim#return {lead}
docstring inherited

## Axes3D.get_zlim {doc}
Get 3D z limits.

## Axes3D.set_xscale {lead}
Redefine all three methods to overwrite their docstrings.

## Axes3D.clabel {doc}
Currently not implemented for 3D axes, and returns *None*.

## Axes3D.view_init {doc}

        Set the elevation and azimuth of the axes in degrees (not radians).

        This can be used to rotate the axes programmatically.

        To look normal to the primary planes, the following elevation and
        azimuth angles can be used. A roll angle of 0, 90, 180, or 270 deg
        will rotate these views while keeping the axes at right angles.

        ==========   ====  ====
        view plane   elev  azim
        ==========   ====  ====
        XY           90    -90
        XZ           0     -90
        YZ           0     0
        -XY          -90   90
        -XZ          0     90
        -YZ          0     180
        ==========   ====  ====

        Parameters
        ----------
        elev : float, default: None
            The elevation angle in degrees rotates the camera above the plane
            pierced by the vertical axis, with a positive angle corresponding
            to a location above that plane. For example, with the default
            vertical axis of 'z', the elevation defines the angle of the camera
            location above the x-y plane.
            If None, then the initial value as specified in the `Axes3D`
            constructor is used.
        azim : float, default: None
            The azimuthal angle in degrees rotates the camera about the
            vertical axis, with a positive angle corresponding to a
            right-handed rotation. For example, with the default vertical axis
            of 'z', a positive azimuth rotates the camera about the origin from
            its location along the +x axis towards the +y axis.
            If None, then the initial value as specified in the `Axes3D`
            constructor is used.
        roll : float, default: None
            The roll angle in degrees rotates the camera about the viewing
            axis. A positive angle spins the camera clockwise, causing the
            scene to rotate counter-clockwise.
            If None, then the initial value as specified in the `Axes3D`
            constructor is used.
        vertical_axis : {"z", "x", "y"}, default: "z"
            The axis to align vertically. *azim* rotates about this axis.
        

## Axes3D._dist {trail}
The camera distance from origin. Behaves like zoom

## Axes3D.set_proj_type {doc}

        Set the projection type.

        Parameters
        ----------
        proj_type : {'persp', 'ortho'}
            The projection type.
        focal_length : float, default: None
            For a projection type of 'persp', the focal length of the virtual
            camera. Must be > 0. If None, defaults to 1.
            The focal length can be computed from a desired Field Of View via
            the equation: focal_length = 1/tan(FOV/2)
        

## Axes3D.set_proj_type#if:proj_type == 'persp'/else {trail}
'ortho':

## Axes3D._roll_to_vertical {doc}
Roll arrays to match the different vertical axis.

## Axes3D.get_proj {doc}
Create the projection matrix from the current viewing position.

## Axes3D.get_proj#assign:box_aspect {lead}
Transform to uniform world coordinates 0-1, 0-1, 0-1

## Axes3D.get_proj#assign:R {lead}
Look into the middle of the world coordinates:

## Axes3D.get_proj#assign:elev_rad {lead}
elev: elevation angle in the z plane.
azim: azimuth angle in the xy plane.
Coordinates for a point that rotates around the box of data.
p0, p1 corresponds to rotating the box only around the vertical axis.
p2 corresponds to rotating the box only around the horizontal axis.

## Axes3D.get_proj#assign:ps {lead}
When changing vertical axis the coordinates changes as well.
Roll the values to get the same behaviour as the default:

## Axes3D.get_proj#assign:eye {lead}
The coordinates for the eye viewing point. The eye is looking
towards the middle of the box of data from a distance:

## Axes3D.get_proj#assign:vvec {lead}
vvec, self._vvec and self._eye are unused, remove when deprecated

## Axes3D.get_proj#assign:u, v, w {lead}
Calculate the viewing axes for the eye position

## Axes3D._view_u {trail}
_view_u is towards the right of the screen

## Axes3D._view_v {trail}
_view_v is towards the top of the screen

## Axes3D._view_w {trail}
_view_w is out of the screen

## Axes3D.get_proj#if:self._focal_length == np.inf {lead}
Generate the view and projection transformation matrices

## Axes3D.get_proj#if:self._focal_length == np.inf/assign:viewM {lead}
Orthographic projection

## Axes3D.get_proj#if:self._focal_length == np.inf/else/assign:eye_focal {lead}
Perspective projection
Scale the eye dist to compensate for the focal length zoom effect

## Axes3D.get_proj#assign:M0 {lead}
Combine all the transformation matrices to get the final projection

## Axes3D.mouse_init {doc}

        Set the mouse buttons for 3D rotation and zooming.

        Parameters
        ----------
        rotate_btn : int or list of int, default: 1
            The mouse button or buttons to use for 3D rotation of the axes.
        pan_btn : int or list of int, default: 2
            The mouse button or buttons to use to pan the 3D axes.
        zoom_btn : int or list of int, default: 3
            The mouse button or buttons to use to zoom the 3D axes.
        

## Axes3D._rotate_btn {lead}
coerce scalars into array-like, then convert into
a regular list to avoid comparisons against None
which breaks in recent versions of numpy.

## Axes3D.disable_mouse_rotation {doc}
Disable mouse buttons for 3D rotation, panning, and zooming.

## Axes3D.can_zoom {doc}

        Return whether this Axes supports the zoom box button functionality.
        

## Axes3D.can_pan {doc}

        Return whether this Axes supports the pan button functionality.
        

## Axes3D.sharez {doc}

        Share the z-axis with *other*.

        This is equivalent to passing ``sharez=other`` when constructing the
        Axes, and cannot be used if the z-axis is already being shared with
        another Axes.
        

## Axes3D.sharez#assign:self.zaxis.major {trail}
Ticker instances holding

## Axes3D.sharez#assign:self.zaxis.minor {trail}
locator and formatter.

## Axes3D.clear#call:super().clear {lead}
docstring inherited.

## Axes3D._button_release#if:toolbar and self.get_navigate_mode() is None {lead}
backend_bases.release_zoom and backend_bases.release_pan call
push_current, so check the navigation mode so we don't call it twice

## Axes3D._get_view#return {lead}
docstring inherited

## Axes3D._set_view#assign:xlim, ylim, zlim, elev, azim, roll {lead}
docstring inherited

## Axes3D.format_zdata {doc}

        Return *z* string formatted.  This function will use the
        :attr:`fmt_zdata` attribute if it is callable, else will fall
        back on the zaxis major formatter
        

## Axes3D.format_coord {doc}

        Given the 2D view coordinates attempt to guess a 3D coordinate.
        Looks for the nearest edge to the point and then assumes that
        the point is at the same z location as the nearest point on the edge.
        

## Axes3D.format_coord#if:self.button_pressed in self._rotate_btn/assign:norm_elev {lead}
ignore xd and yd and display angles instead

## Axes3D.format_coord#assign:p0, p1 {lead}
nearest edge

## Axes3D.format_coord#assign:x0, y0, z0 {lead}
scale the z value to match

## Axes3D._on_move {doc}

        Mouse moving.

        By default, button-1 rotates, button-2 pans, and button-3 zooms;
        these buttons can be modified via `mouse_init`.
        

## Axes3D._on_move#if:self.get_navigate_mode() is not None/return {lead}
we don't want to rotate if we are zooming/panning
from the toolbar

## Axes3D._on_move#if:x is None or event.inaxes != self {lead}
In case the mouse is out of bounds.

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn {lead}
Rotation

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn/if:dx == 0 and dy == 0 {lead}
rotate viewing point
get the x and y pixel coords

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn/elif:self.button_pressed in self._pan_btn/assign:px, py {lead}
Start the pan event with pixel coordinates

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn/elif:self.button_pressed in self._pan_btn/call:self.drag_pan {lead}
pan view (takes pixel coordinate input)

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn/elif:self.button_pressed in self._zoom_btn {lead}
Zoom

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn/elif:self.button_pressed in self._zoom_btn/assign:scale {lead}
zoom view (dragging down zooms in)

## Axes3D._on_move#assign:self._sx, self._sy {lead}
Store the event coordinates for the next time through.

## Axes3D._on_move#call:self.figure.canvas.draw_idle {lead}
Always request a draw update at the end of interaction

## Axes3D.drag_pan#param:self {post}
docstring inherited

## Axes3D.drag_pan#assign:p {lead}
Get the coordinates from the move event

## Axes3D.drag_pan#call:self.start_pan {lead}
Calling start_pan() to set the x/y of this event as the starting
move location for the next event

## Axes3D.drag_pan#assign:R~1 {lead}
Transform the pan from the view axes to the data axes

## Axes3D.drag_pan#assign:minx, maxx, miny, maxy, minz, maxz {lead}
Calculate pan distance

## Axes3D.drag_pan#call:self.set_xlim3d {lead}
Set the new axis limits

## Axes3D._calc_view_axes {doc}

        Get the unit vectors for the viewing axes in data coordinates.
        `u` is towards the right of the screen
        `v` is towards the top of the screen
        `w` is out of the screen
        

## Axes3D._calc_view_axes#assign:R {lead}
Look into the middle of the world coordinates

## Axes3D._calc_view_axes#assign:V {lead}
Define which axis should be vertical. A negative value
indicates the plot is upside down and therefore the values
have been reversed:

## Axes3D._set_view_from_bbox {doc}

        Zoom in or out of the bounding box.

        Will center the view in the center of the bounding box, and zoom by
        the ratio of the size of the bounding box to the size of the Axes3D.
        

## Axes3D._set_view_from_bbox#assign:start_x, stop_x {lead}
Clip to bounding box limits

## Axes3D._set_view_from_bbox#assign:zoom_center_x {lead}
Move the center of the view to the center of the bbox

## Axes3D._set_view_from_bbox#assign:dx {lead}
Calculate zoom level

## Axes3D._set_view_from_bbox#assign:scale {lead}
Keep aspect ratios equal

## Axes3D._set_view_from_bbox#if:direction == 'out' {lead}
Zoom out

## Axes3D._zoom_data_limits {doc}

        Zoom in or out of a 3D plot.

        Will scale the data limits by the scale factors. These will be
        transformed to the x, y, z data axes based on the current view angles.
        A scale factor > 1 zooms out and a scale factor < 1 zooms in.

        For an axes that has had its aspect ratio set to 'equal', 'equalxy',
        'equalyz', or 'equalxz', the relevant axes are constrained to zoom
        equally.

        Parameters
        ----------
        scale_u : float
            Scale factor for the u view axis (view screen horizontal).
        scale_v : float
            Scale factor for the v view axis (view screen vertical).
        scale_w : float
            Scale factor for the w view axis (view screen depth).
        

## Axes3D._zoom_data_limits#if:not np.allclose(scale, scale_u) {lead}
Only perform frame conversion if unequal scale factors

## Axes3D._zoom_data_limits#if:not np.allclose(scale, scale_u)/assign:R {lead}
Convert the scale factors from the view frame to the data frame

## Axes3D._zoom_data_limits#if:not np.allclose(scale, scale_u)/if:self._aspect in ('equal', 'equalxy', 'equalxz', 'equalyz') {lead}
Set the constrained scale factors to the factor closest to 1

## Axes3D._scale_axis_limits {doc}

        Keeping the center of the x, y, and z data axes fixed, scale their
        limits by scale factors. A scale factor > 1 zooms out and a scale
        factor < 1 zooms in.

        Parameters
        ----------
        scale_x : float
            Scale factor for the x data axis.
        scale_y : float
            Scale factor for the y data axis.
        scale_z : float
            Scale factor for the z data axis.
        

## Axes3D._scale_axis_limits#assign:minx, maxx, miny, maxy, minz, maxz {lead}
Get the axis limits and centers

## Axes3D._scale_axis_limits#assign:dx {lead}
Scale the data range

## Axes3D._scale_axis_limits#call:self.set_xlim3d {lead}
Set the scaled axis limits

## Axes3D.set_zlabel {doc}

        Set zlabel.  See doc for `.set_ylabel` for description.
        

## Axes3D.get_zlabel {doc}

        Get the z-label text string.
        

## Axes3D.get_frame_on {lead}
Axes rectangle characteristics

## Axes3D.get_frame_on {doc}
Get whether the 3D axes panels are drawn.

## Axes3D.set_frame_on {doc}

        Set whether the 3D axes panels are drawn.

        Parameters
        ----------
        b : bool
        

## Axes3D.grid {doc}

        Set / unset 3D grid.

        .. note::

            Currently, this function does not behave the same as
            `.axes.Axes.grid`, but it is intended to eventually support that
            behavior.
        

## Axes3D.grid#if:len(kwargs) {lead}
TODO: Operate on each axes separately

## Axes3D.tick_params {doc}

        Convenience method for changing the appearance of ticks and
        tick labels.

        See `.Axes.tick_params` for full documentation.  Because this function
        applies to 3D Axes, *axis* can also be set to 'z', and setting *axis*
        to 'both' autoscales all three axes.

        Also, because of how Axes3D objects are drawn very differently
        from regular 2D axes, some of these settings may have
        ambiguous meaning.  For simplicity, the 'z' axis will
        accept settings as if it was like the 'y' axis.

        .. note::
           Axes3D currently ignores some of these settings.
        

## Axes3D.invert_zaxis {lead}
data limits, ticks, tick labels, and formatting

## Axes3D.invert_zaxis {doc}

        Invert the z-axis.
        

## Axes3D.get_zbound {doc}

        Return the lower and upper z-axis bounds, in increasing order.
        

## Axes3D.set_zbound {doc}

        Set the lower and upper numerical bounds of the z-axis.

        This method will honor axes inversion regardless of parameter order.
        It will not change the autoscaling setting (`.get_autoscalez_on()`).
        

## Axes3D.text {doc}

        Add text to the plot.

        Keyword arguments will be passed on to `.Axes.text`, except for the
        *zdir* keyword, which sets the direction to be used as the z
        direction.
        

## Axes3D.plot {doc}

        Plot 2D or 3D data.

        Parameters
        ----------
        xs : 1D array-like
            x coordinates of vertices.
        ys : 1D array-like
            y coordinates of vertices.
        zs : float or 1D array-like
            z coordinates of vertices; either one for all points or one for
            each point.
        zdir : {'x', 'y', 'z'}, default: 'z'
            When plotting 2D data, the direction to use as z.
        **kwargs
            Other arguments are forwarded to `matplotlib.axes.Axes.plot`.
        

## Axes3D.plot#if:args and not isinstance(args[0], str) {lead}
`zs` can be passed positionally or as keyword; checking whether
args[0] is a string matches the behavior of 2D `plot` (via
`_process_plot_var_args`).

## Axes3D.plot#assign:zs {lead}
Match length

## Axes3D.plot_surface {doc}

        Create a surface plot.

        By default, it will be colored in shades of a solid color, but it also
        supports colormapping by supplying the *cmap* argument.

        .. note::

           The *rcount* and *ccount* kwargs, which both default to 50,
           determine the maximum number of samples used in each direction.  If
           the input data is larger, it will be downsampled (by slicing) to
           these numbers of points.

        .. note::

           To maximize rendering speed consider setting *rstride* and *cstride*
           to divisors of the number of rows minus 1 and columns minus 1
           respectively. For example, given 51 rows rstride can be any of the
           divisors of 50.

           Similarly, a setting of *rstride* and *cstride* equal to 1 (or
           *rcount* and *ccount* equal the number of rows and columns) can use
           the optimized path.

        Parameters
        ----------
        X, Y, Z : 2D arrays
            Data values.

        rcount, ccount : int
            Maximum number of samples used in each direction.  If the input
            data is larger, it will be downsampled (by slicing) to these
            numbers of points.  Defaults to 50.

        rstride, cstride : int
            Downsampling stride in each direction.  These arguments are
            mutually exclusive with *rcount* and *ccount*.  If only one of
            *rstride* or *cstride* is set, the other defaults to 10.

            'classic' mode uses a default of ``rstride = cstride = 10`` instead
            of the new default of ``rcount = ccount = 50``.

        color : color-like
            Color of the surface patches.

        cmap : Colormap
            Colormap of the surface patches.

        facecolors : array-like of colors.
            Colors of each individual patch.

        norm : Normalize
            Normalization for the colormap.

        vmin, vmax : float
            Bounds for the normalization.

        shade : bool, default: True
            Whether to shade the facecolors.  Shading is always disabled when
            *cmap* is specified.

        lightsource : `~matplotlib.colors.LightSource`
            The lightsource to use when *shade* is True.

        **kwargs
            Other keyword arguments are forwarded to `.Poly3DCollection`.
        

## Axes3D.plot_surface#if:mpl.rcParams['_internal.classic_mode']/assign:compute_strides {lead}
Strides have priority over counts in classic mode.
So, only compute strides from counts
if counts were explicitly given

## Axes3D.plot_surface#if:mpl.rcParams['_internal.classic_mode']/else/assign:compute_strides {lead}
If the strides are provided then it has priority.
Otherwise, compute the strides from the counts.

## Axes3D.plot_surface#assign:colset {trail}
the sampled facecolor

## Axes3D.plot_surface#if:(rows - 1) % rstride == 0 and (cols - 1) % cstride == 0 and fcolors is None/else/assign:row_inds {lead}
evenly spaced, and including both endpoints

## Axes3D.plot_surface#if:(rows - 1) % rstride == 0 and (cols - 1) % cstride == 0 and fcolors is None/else/for:rs, rs_next in zip(row_inds[:-1], row_inds[1:])/for:cs, cs_next in zip(col_inds[:-1], col_inds[1:])/assign:ps~1 {lead}
+1 ensures we share edges between polygons

## Axes3D.plot_surface#if:(rows - 1) % rstride == 0 and (cols - 1) % cstride == 0 and fcolors is None/else/for:rs, rs_next in zip(row_inds[:-1], row_inds[1:])/for:cs, cs_next in zip(col_inds[:-1], col_inds[1:])/assign:ps~2 {lead}
ps = np.stack(ps, axis=-1)

## Axes3D.plot_surface#if:not isinstance(polys, np.ndarray) or np.isnan(polys).any() {lead}
In cases where there are NaNs in the data (possibly from masked
arrays), artifacts can be introduced. Here check whether NaNs exist
and remove the entries if so

## Axes3D.plot_surface#if:not isinstance(polys, np.ndarray) or np.isnan(polys).any()/for:p, col in itertools.zip_longest(polys, colset) {lead}
Depending on fcolors, colset is either an empty list or has as
many elements as polys. In the former case new_colset results in
a list with None entries, that is discarded later.

## Axes3D.plot_surface#if:not isinstance(polys, np.ndarray) or np.isnan(polys).any()/assign:polys {lead}
Replace previous polys and, if fcolors is not None, colset

## Axes3D.plot_surface#if:fcolors is not None {lead}
note that the striding causes some polygons to have more coordinates
than others

## Axes3D.plot_surface#if:fcolors is not None/elif:cmap/if:isinstance(polys, np.ndarray) {lead}
can't always vectorize, because polys might be jagged

## Axes3D.plot_wireframe {doc}

        Plot a 3D wireframe.

        .. note::

           The *rcount* and *ccount* kwargs, which both default to 50,
           determine the maximum number of samples used in each direction.  If
           the input data is larger, it will be downsampled (by slicing) to
           these numbers of points.

        Parameters
        ----------
        X, Y, Z : 2D arrays
            Data values.

        rcount, ccount : int
            Maximum number of samples used in each direction.  If the input
            data is larger, it will be downsampled (by slicing) to these
            numbers of points.  Setting a count to zero causes the data to be
            not sampled in the corresponding direction, producing a 3D line
            plot rather than a wireframe plot.  Defaults to 50.

        rstride, cstride : int
            Downsampling stride in each direction.  These arguments are
            mutually exclusive with *rcount* and *ccount*.  If only one of
            *rstride* or *cstride* is set, the other defaults to 1.  Setting a
            stride to zero causes the data to be not sampled in the
            corresponding direction, producing a 3D line plot rather than a
            wireframe plot.

            'classic' mode uses a default of ``rstride = cstride = 1`` instead
            of the new default of ``rcount = ccount = 50``.

        **kwargs
            Other keyword arguments are forwarded to `.Line3DCollection`.
        

## Axes3D.plot_wireframe#assign:X, Y, Z {lead}
FIXME: Support masked arrays

## Axes3D.plot_wireframe#if:mpl.rcParams['_internal.classic_mode']/if:has_count {lead}
Strides have priority over counts in classic mode.
So, only compute strides from counts
if counts were explicitly given

## Axes3D.plot_wireframe#if:mpl.rcParams['_internal.classic_mode']/else/if:not has_stride {lead}
If the strides are provided then it has priority.
Otherwise, compute the strides from the counts.

## Axes3D.plot_wireframe#assign:tX, tY, tZ {lead}
We want two sets of lines, one running along the "rows" of
Z and another set of lines running along the "columns" of Z.
This transpose will make it easy to obtain the columns.

## Axes3D.plot_wireframe#if:rstride/if:rows > 0 and rii[-1] != (rows - 1) {lead}
Add the last index only if needed

## Axes3D.plot_wireframe#if:cstride/if:cols > 0 and cii[-1] != (cols - 1) {lead}
Add the last index only if needed

## Axes3D.plot_wireframe#if:Z.size == 0 {lead}
If the inputs were empty, then just
reset everything.

## Axes3D.plot_trisurf {doc}

        Plot a triangulated surface.

        The (optional) triangulation can be specified in one of two ways;
        either::

          plot_trisurf(triangulation, ...)

        where triangulation is a `~matplotlib.tri.Triangulation` object, or::

          plot_trisurf(X, Y, ...)
          plot_trisurf(X, Y, triangles, ...)
          plot_trisurf(X, Y, triangles=triangles, ...)

        in which case a Triangulation object will be created.  See
        `.Triangulation` for an explanation of these possibilities.

        The remaining arguments are::

          plot_trisurf(..., Z)

        where *Z* is the array of values to contour, one per point
        in the triangulation.

        Parameters
        ----------
        X, Y, Z : array-like
            Data values as 1D arrays.
        color
            Color of the surface patches.
        cmap
            A colormap for the surface patches.
        norm : Normalize
            An instance of Normalize to map values to colors.
        vmin, vmax : float, default: None
            Minimum and maximum value to map.
        shade : bool, default: True
            Whether to shade the facecolors.  Shading is always disabled when
            *cmap* is specified.
        lightsource : `~matplotlib.colors.LightSource`
            The lightsource to use when *shade* is True.
        **kwargs
            All other keyword arguments are passed on to
            :class:`~mpl_toolkits.mplot3d.art3d.Poly3DCollection`

        Examples
        --------
        .. plot:: gallery/mplot3d/trisurf3d.py
        .. plot:: gallery/mplot3d/trisurf3d_2.py
        

## Axes3D.plot_trisurf#if:color is None {lead}
TODO: Support custom face colours

## Axes3D.plot_trisurf#try/except:KeyError/assign:z, *args {lead}
We do this so Z doesn't get passed as an arg to PolyCollection

## Axes3D.plot_trisurf#if:cmap/assign:avg_z {lead}
average over the three points of each triangle

## Axes3D._3d_extend_contour {doc}

        Extend a contour in 3D by creating
        

## Axes3D._3d_extend_contour#for:z, linec in zip(levels, colls)/assign:polyverts~2 {lead}
all polygons have 4 vertices, so vectorize

## Axes3D._add_contourf_set {doc}

        Returns
        -------
        levels : `numpy.ndarray`
            Levels at which the filled contours are added.
        

## Axes3D._add_contourf_set#if:cset._extend_min {lead}
Linearly interpolate to get levels for any extensions

## Axes3D.contour {doc}

        Create a 3D contour plot.

        Parameters
        ----------
        X, Y, Z : array-like,
            Input data. See `.Axes.contour` for supported data shapes.
        extend3d : bool, default: False
            Whether to extend contour in 3D.
        stride : int
            Step size for extending contour.
        zdir : {'x', 'y', 'z'}, default: 'z'
            The direction to use.
        offset : float, optional
            If specified, plot a projection of the contour lines at this
            position in a plane normal to *zdir*.
        data : indexable object, optional
            DATA_PARAMETER_PLACEHOLDER

        *args, **kwargs
            Other arguments are forwarded to `matplotlib.axes.Axes.contour`.

        Returns
        -------
        matplotlib.contour.QuadContourSet
        

## Axes3D.tricontour {doc}

        Create a 3D contour plot.

        .. note::
            This method currently produces incorrect output due to a
            longstanding bug in 3D PolyCollection rendering.

        Parameters
        ----------
        X, Y, Z : array-like
            Input data. See `.Axes.tricontour` for supported data shapes.
        extend3d : bool, default: False
            Whether to extend contour in 3D.
        stride : int
            Step size for extending contour.
        zdir : {'x', 'y', 'z'}, default: 'z'
            The direction to use.
        offset : float, optional
            If specified, plot a projection of the contour lines at this
            position in a plane normal to *zdir*.
        data : indexable object, optional
            DATA_PARAMETER_PLACEHOLDER
        *args, **kwargs
            Other arguments are forwarded to `matplotlib.axes.Axes.tricontour`.

        Returns
        -------
        matplotlib.tri._tricontour.TriContourSet
        

## Axes3D.tricontour#if:'Z' in kwargs/else/assign:Z, *args {lead}
We do this so Z doesn't get passed as an arg to Axes.tricontour

## Axes3D._auto_scale_contourf#assign:dim_vals {lead}
Autoscale in the zdir based on the levels added, which are
different from data range if any contour extensions are present

## Axes3D._auto_scale_contourf#assign:limits {lead}
Input data and levels have different sizes, but auto_scale_xyz
expected same-size input, so manually take min/max limits

## Axes3D.contourf {doc}

        Create a 3D filled contour plot.

        Parameters
        ----------
        X, Y, Z : array-like
            Input data. See `.Axes.contourf` for supported data shapes.
        zdir : {'x', 'y', 'z'}, default: 'z'
            The direction to use.
        offset : float, optional
            If specified, plot a projection of the contour lines at this
            position in a plane normal to *zdir*.
        data : indexable object, optional
            DATA_PARAMETER_PLACEHOLDER
        *args, **kwargs
            Other arguments are forwarded to `matplotlib.axes.Axes.contourf`.

        Returns
        -------
        matplotlib.contour.QuadContourSet
        

## Axes3D.tricontourf {doc}

        Create a 3D filled contour plot.

        .. note::
            This method currently produces incorrect output due to a
            longstanding bug in 3D PolyCollection rendering.

        Parameters
        ----------
        X, Y, Z : array-like
            Input data. See `.Axes.tricontourf` for supported data shapes.
        zdir : {'x', 'y', 'z'}, default: 'z'
            The direction to use.
        offset : float, optional
            If specified, plot a projection of the contour lines at this
            position in a plane normal to zdir.
        data : indexable object, optional
            DATA_PARAMETER_PLACEHOLDER
        *args, **kwargs
            Other arguments are forwarded to
            `matplotlib.axes.Axes.tricontourf`.

        Returns
        -------
        matplotlib.tri._tricontour.TriContourSet
        

## Axes3D.tricontourf#if:'Z' in kwargs/else/assign:Z, *args {lead}
We do this so Z doesn't get passed as an arg to Axes.tricontourf

## Axes3D.add_collection3d {doc}

        Add a 3D collection object to the plot.

        2D collection types are converted to a 3D version by
        modifying the object and adding z coordinate information.

        Supported are:

        - PolyCollection
        - LineCollection
        - PatchCollection
        

## Axes3D.add_collection3d#assign:zsortval {trail}
FIXME: arbitrary default

## Axes3D.add_collection3d#if:type(col) is mcoll.PolyCollection {lead}
FIXME: use issubclass() (although, then a 3D collection
      object would also pass.)  Maybe have a collection3d
      abstract class to test for and exclude?

## Axes3D.scatter {doc}

        Create a scatter plot.

        Parameters
        ----------
        xs, ys : array-like
            The data positions.
        zs : float or array-like, default: 0
            The z-positions. Either an array of the same length as *xs* and
            *ys* or a single value to place all points in the same plane.
        zdir : {'x', 'y', 'z', '-x', '-y', '-z'}, default: 'z'
            The axis direction for the *zs*. This is useful when plotting 2D
            data on a 3D Axes. The data must be passed as *xs*, *ys*. Setting
            *zdir* to 'y' then plots the data to the x-z-plane.

            See also :doc:`/gallery/mplot3d/2dcollections3d`.

        s : float or array-like, default: 20
            The marker size in points**2. Either an array of the same length
            as *xs* and *ys* or a single value to make all markers the same
            size.
        c : color, sequence, or sequence of colors, optional
            The marker color. Possible values:

            - A single color format string.
            - A sequence of colors of length n.
            - A sequence of n numbers to be mapped to colors using *cmap* and
              *norm*.
            - A 2D array in which the rows are RGB or RGBA.

            For more details see the *c* argument of `~.axes.Axes.scatter`.
        depthshade : bool, default: True
            Whether to shade the scatter markers to give the appearance of
            depth. Each call to ``scatter()`` will perform its depthshading
            independently.
        data : indexable object, optional
            DATA_PARAMETER_PLACEHOLDER
        **kwargs
            All other keyword arguments are passed on to `~.axes.Axes.scatter`.

        Returns
        -------
        paths : `~matplotlib.collections.PathCollection`
        

## Axes3D.scatter#assign:s/arg:s {trail}
This doesn't have to match x, y in size.

## Axes3D.scatter#if:np.may_share_memory(zs_orig, zs) {lead}
For xs and ys, 2D scatter() will do the copying.

## Axes3D.scatter#if:np.may_share_memory(zs_orig, zs) {trail}
Avoid unnecessary copies.

## Axes3D.bar {doc}

        Add 2D bar(s).

        Parameters
        ----------
        left : 1D array-like
            The x coordinates of the left sides of the bars.
        height : 1D array-like
            The height of the bars.
        zs : float or 1D array-like
            Z coordinate of bars; if a single value is specified, it will be
            used for all bars.
        zdir : {'x', 'y', 'z'}, default: 'z'
            When plotting 2D data, the direction to use as z ('x', 'y' or 'z').
        data : indexable object, optional
            DATA_PARAMETER_PLACEHOLDER
        **kwargs
            Other keyword arguments are forwarded to
            `matplotlib.axes.Axes.bar`.

        Returns
        -------
        mpl_toolkits.mplot3d.art3d.Patch3DCollection
        

## Axes3D.bar#if:len(verts) > 0/assign:xs, ys {lead}
the following has to be skipped if verts is empty
NOTE: Bugs could still occur if len(verts) > 0,
      but the "2nd dimension" is empty.

## Axes3D.bar3d {doc}

        Generate a 3D barplot.

        This method creates three-dimensional barplot where the width,
        depth, height, and color of the bars can all be uniquely set.

        Parameters
        ----------
        x, y, z : array-like
            The coordinates of the anchor point of the bars.

        dx, dy, dz : float or array-like
            The width, depth, and height of the bars, respectively.

        color : sequence of colors, optional
            The color of the bars can be specified globally or
            individually. This parameter can be:

            - A single color, to color all bars the same color.
            - An array of colors of length N bars, to color each bar
              independently.
            - An array of colors of length 6, to color the faces of the
              bars similarly.
            - An array of colors of length 6 * N bars, to color each face
              independently.

            When coloring the faces of the boxes specifically, this is
            the order of the coloring:

            1. -Z (bottom of box)
            2. +Z (top of box)
            3. -Y
            4. +Y
            5. -X
            6. +X

        zsort : str, optional
            The z-axis sorting scheme passed onto `~.art3d.Poly3DCollection`

        shade : bool, default: True
            When true, this shades the dark sides of the bars (relative
            to the plot's source of light).

        lightsource : `~matplotlib.colors.LightSource`
            The lightsource to use when *shade* is True.

        data : indexable object, optional
            DATA_PARAMETER_PLACEHOLDER

        **kwargs
            Any additional keyword arguments are passed onto
            `~.art3d.Poly3DCollection`.

        Returns
        -------
        collection : `~.art3d.Poly3DCollection`
            A collection of three-dimensional polygons representing the bars.
        

## Axes3D.bar3d#assign:cuboid {lead}
shape (6, 4, 3)
All faces are oriented facing outwards - when viewed from the
outside, their vertices are in a counterclockwise ordering.

## Axes3D.bar3d#assign:cuboid/arg:[ ( (0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0), ), ( (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1), ), ( (0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1), ), ( (0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0), ), ( (0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0), ), ( (1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1), ), ]/item:( (0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0), ) {lead}
-z

## Axes3D.bar3d#assign:cuboid/arg:[ ( (0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0), ), ( (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1), ), ( (0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1), ), ( (0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0), ), ( (0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0), ), ( (1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1), ), ]/item:( (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1), ) {lead}
+z

## Axes3D.bar3d#assign:cuboid/arg:[ ( (0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0), ), ( (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1), ), ( (0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1), ), ( (0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0), ), ( (0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0), ), ( (1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1), ), ]/item:( (0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1), ) {lead}
-y

## Axes3D.bar3d#assign:cuboid/arg:[ ( (0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0), ), ( (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1), ), ( (0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1), ), ( (0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0), ), ( (0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0), ), ( (1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1), ), ]/item:( (0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0), ) {lead}
+y

## Axes3D.bar3d#assign:cuboid/arg:[ ( (0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0), ), ( (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1), ), ( (0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1), ), ( (0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0), ), ( (0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0), ), ( (1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1), ), ]/item:( (0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0), ) {lead}
-x

## Axes3D.bar3d#assign:cuboid/arg:[ ( (0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0), ), ( (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1), ), ( (0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1), ), ( (0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0), ), ( (0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0), ), ( (1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1), ), ]/item:( (1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1), ) {lead}
+x

## Axes3D.bar3d#assign:polys~1 {lead}
indexed by [bar, face, vertex, coord]

## Axes3D.bar3d#for:i, p, dp in [(0, x, dx), (1, y, dy), (2, z, dz)] {lead}
handle each coordinate separately

## Axes3D.bar3d#assign:polys~2 {lead}
collapse the first two axes

## Axes3D.bar3d#if:len(color) == len(x)/for:c in color {lead}
bar colors specified, need to expand to number of faces

## Axes3D.bar3d#if:len(color) == len(x)/else/assign:facecolors {lead}
a single color specified, or face colors specified explicitly

## Axes3D.set_title#assign:ret {lead}
docstring inherited

## Axes3D.quiver {doc}

        Plot a 3D field of arrows.

        The arguments can be array-like or scalars, so long as they can be
        broadcast together. The arguments can also be masked arrays. If an
        element in any of argument is masked, then that corresponding quiver
        element will not be plotted.

        Parameters
        ----------
        X, Y, Z : array-like
            The x, y and z coordinates of the arrow locations (default is
            tail of arrow; see *pivot* kwarg).

        U, V, W : array-like
            The x, y and z components of the arrow vectors.

        length : float, default: 1
            The length of each quiver.

        arrow_length_ratio : float, default: 0.3
            The ratio of the arrow head with respect to the quiver.

        pivot : {'tail', 'middle', 'tip'}, default: 'tail'
            The part of the arrow that is at the grid point; the arrow
            rotates about this point, hence the name *pivot*.

        normalize : bool, default: False
            Whether all arrows are normalized to have the same length, or keep
            the lengths defined by *u*, *v*, and *w*.

        data : indexable object, optional
            DATA_PARAMETER_PLACEHOLDER

        **kwargs
            Any additional keyword arguments are delegated to
            :class:`.Line3DCollection`
        

## Axes3D.quiver.calc_arrows#assign:x {lead}
get unit direction vector perpendicular to (u, v, w)

## Axes3D.quiver.calc_arrows#assign:ra {lead}
compute the two arrowhead direction unit vectors

## Axes3D.quiver.calc_arrows#assign:Rpos {lead}
construct the rotation matrices of shape (3, 3, n)

## Axes3D.quiver.calc_arrows#assign:Rneg {lead}
opposite rotation negates all the sin terms

## Axes3D.quiver.calc_arrows#assign:Rpos_vecs {lead}
Batch n (3, 3) x (3) matrix multiplications ((3, 3, n) x (n, 3)).

## Axes3D.quiver.calc_arrows#assign:head_dirs {lead}
Stack into (n, 2, 3) result.

## Axes3D.quiver#assign:masks~1 {lead}
extract the masks, if any

## Axes3D.quiver#assign:bcast {lead}
broadcast to match the shape

## Axes3D.quiver#if:masks/assign:mask {lead}
combine the masks into one

## Axes3D.quiver#if:masks/assign:input_args {lead}
put mask on and compress

## Axes3D.quiver#if:any(len(v) == 0 for v in input_args)/assign:linec {lead}
No quivers, so just make an empty collection and return early

## Axes3D.quiver#assign:norm {lead}
Normalize rows of UVW

## Axes3D.quiver#assign:mask {lead}
If any row of UVW is all zeros, don't make a quiver for it

## Axes3D.quiver#if:len(XYZ) > 0/assign:shafts {lead}
compute the shaft lines all at once with an outer product

## Axes3D.quiver#if:len(XYZ) > 0/assign:head_dirs {lead}
compute head direction vectors, n heads x 2 sides x 3 dimensions

## Axes3D.quiver#if:len(XYZ) > 0/assign:heads~1 {lead}
compute all head lines at once, starting from the shaft ends

## Axes3D.quiver#if:len(XYZ) > 0/assign:heads~2 {lead}
stack left and right head lines together

## Axes3D.quiver#if:len(XYZ) > 0/assign:heads~3 {lead}
transpose to get a list of lines

## Axes3D.voxels {doc}

        ax.voxels([x, y, z,] /, filled, facecolors=None, edgecolors=None, \
**kwargs)

        Plot a set of filled voxels

        All voxels are plotted as 1x1x1 cubes on the axis, with
        ``filled[0, 0, 0]`` placed with its lower corner at the origin.
        Occluded faces are not plotted.

        Parameters
        ----------
        filled : 3D np.array of bool
            A 3D array of values, with truthy values indicating which voxels
            to fill

        x, y, z : 3D np.array, optional
            The coordinates of the corners of the voxels. This should broadcast
            to a shape one larger in every dimension than the shape of
            *filled*.  These can be used to plot non-cubic voxels.

            If not specified, defaults to increasing integers along each axis,
            like those returned by :func:`~numpy.indices`.
            As indicated by the ``/`` in the function signature, these
            arguments can only be passed positionally.

        facecolors, edgecolors : array-like, optional
            The color to draw the faces and edges of the voxels. Can only be
            passed as keyword arguments.
            These parameters can be:

            - A single color value, to color all voxels the same color. This
              can be either a string, or a 1D rgb/rgba array
            - ``None``, the default, to use a single color for the faces, and
              the style default for the edges.
            - A 3D `~numpy.ndarray` of color names, with each item the color
              for the corresponding voxel. The size must match the voxels.
            - A 4D `~numpy.ndarray` of rgb/rgba data, with the components
              along the last axis.

        shade : bool, default: True
            Whether to shade the facecolors.

        lightsource : `~matplotlib.colors.LightSource`
            The lightsource to use when *shade* is True.

        **kwargs
            Additional keyword arguments to pass onto
            `~mpl_toolkits.mplot3d.art3d.Poly3DCollection`.

        Returns
        -------
        faces : dict
            A dictionary indexed by coordinate, where ``faces[i, j, k]`` is a
            `.Poly3DCollection` of the faces drawn for the voxel
            ``filled[i, j, k]``. If no faces were drawn for a given voxel,
            either because it was not asked to be drawn, or it is fully
            occluded, then ``(i, j, k) not in faces``.

        Examples
        --------
        .. plot:: gallery/mplot3d/voxels.py
        .. plot:: gallery/mplot3d/voxels_rgb.py
        .. plot:: gallery/mplot3d/voxels_torus.py
        .. plot:: gallery/mplot3d/voxels_numpy_logo.py
        

## Axes3D.voxels#if:len(args) >= 3 {lead}
work out which signature we should be using, and use it to parse
the arguments. Name must be voxels for the correct error message

## Axes3D.voxels.voxels~1 {lead}
underscores indicate position only

## Axes3D.voxels#if:filled.ndim != 3 {lead}
check dimensions

## Axes3D.voxels#assign:coord_shape {lead}
check xyz coordinates, which are one larger than the filled shape

## Axes3D.voxels._broadcast_color_arg#if:np.ndim(color) in (0, 1)/return {lead}
single color, like "red" or [1, 0, 0]

## Axes3D.voxels._broadcast_color_arg#if:np.ndim(color) in (0, 1)/elif:np.ndim(color) in (3, 4)/if:np.shape(color)[:3] != filled.shape {lead}
3D array of strings, or 4D array with last axis rgb

## Axes3D.voxels#if:facecolors is None {lead}
broadcast and default on facecolors

## Axes3D.voxels#assign:edgecolors {lead}
broadcast but no default on edgecolors

## Axes3D.voxels#call:self.auto_scale_xyz {lead}
scale to the full array, even if the data is only in the center

## Axes3D.voxels#assign:square {lead}
points lying on corners of a square

## Axes3D.voxels.permutation_matrices {doc}
Generate cyclic permutation matrices.

## Axes3D.voxels#for:permute in permutation_matrices(3) {lead}
iterate over each of the YZ, ZX, and XY orientations, finding faces
to render

## Axes3D.voxels#for:permute in permutation_matrices(3)/assign:pc, qc, rc {lead}
find the set of ranges to iterate over

## Axes3D.voxels#for:permute in permutation_matrices(3)/for:p in pinds {lead}
iterate within the current plane

## Axes3D.voxels#for:permute in permutation_matrices(3)/for:p in pinds/for:q in qinds/assign:p0 {lead~1}
iterate perpendicularly to the current plane, handling
boundaries. We only draw faces between a voxel and an
empty space, to avoid drawing internal faces.

## Axes3D.voxels#for:permute in permutation_matrices(3)/for:p in pinds/for:q in qinds/assign:p0 {lead~2}
draw lower faces

## Axes3D.voxels#for:permute in permutation_matrices(3)/for:p in pinds/for:q in qinds/for:r1, r2 in zip(rinds[:-1], rinds[1:]) {lead}
draw middle faces

## Axes3D.voxels#for:permute in permutation_matrices(3)/for:p in pinds/for:q in qinds/assign:pk {lead}
draw upper faces

## Axes3D.voxels#assign:polygons {lead}
iterate over the faces, and generate a Poly3DCollection for each
voxel

## Axes3D.voxels#for:coord, faces_inds in voxel_faces.items()/if:xyz is None {lead}
convert indices into 3D positions

## Axes3D.voxels#for:coord, faces_inds in voxel_faces.items()/assign:facecolor {lead}
shade the faces

## Axes3D.errorbar {doc}

        Plot lines and/or markers with errorbars around them.

        *x*/*y*/*z* define the data locations, and *xerr*/*yerr*/*zerr* define
        the errorbar sizes. By default, this draws the data markers/lines as
        well the errorbars. Use fmt='none' to draw errorbars only.

        Parameters
        ----------
        x, y, z : float or array-like
            The data positions.

        xerr, yerr, zerr : float or array-like, shape (N,) or (2, N), optional
            The errorbar sizes:

            - scalar: Symmetric +/- values for all data points.
            - shape(N,): Symmetric +/-values for each data point.
            - shape(2, N): Separate - and + values for each bar. First row
              contains the lower errors, the second row contains the upper
              errors.
            - *None*: No errorbar.

            Note that all error arrays should have *positive* values.

        fmt : str, default: ''
            The format for the data points / data lines. See `.plot` for
            details.

            Use 'none' (case-insensitive) to plot errorbars without any data
            markers.

        ecolor : color, default: None
            The color of the errorbar lines.  If None, use the color of the
            line connecting the markers.

        elinewidth : float, default: None
            The linewidth of the errorbar lines. If None, the linewidth of
            the current style is used.

        capsize : float, default: :rc:`errorbar.capsize`
            The length of the error bar caps in points.

        capthick : float, default: None
            An alias to the keyword argument *markeredgewidth* (a.k.a. *mew*).
            This setting is a more sensible name for the property that
            controls the thickness of the error bar cap in points. For
            backwards compatibility, if *mew* or *markeredgewidth* are given,
            then they will over-ride *capthick*. This may change in future
            releases.

        barsabove : bool, default: False
            If True, will plot the errorbars above the plot
            symbols. Default is below.

        xlolims, ylolims, zlolims : bool, default: False
            These arguments can be used to indicate that a value gives only
            lower limits. In that case a caret symbol is used to indicate
            this. *lims*-arguments may be scalars, or array-likes of the same
            length as the errors. To use limits with inverted axes,
            `~.Axes.set_xlim` or `~.Axes.set_ylim` must be called before
            `errorbar`. Note the tricky parameter names: setting e.g.
            *ylolims* to True means that the y-value is a *lower* limit of the
            True value, so, only an *upward*-pointing arrow will be drawn!

        xuplims, yuplims, zuplims : bool, default: False
            Same as above, but for controlling the upper limits.

        errorevery : int or (int, int), default: 1
            draws error bars on a subset of the data. *errorevery* =N draws
            error bars on the points (x[::N], y[::N], z[::N]).
            *errorevery* =(start, N) draws error bars on the points
            (x[start::N], y[start::N], z[start::N]). e.g. errorevery=(6, 3)
            adds error bars to the data at (x[6], x[9], x[12], x[15], ...).
            Used to avoid overlapping error bars when two series share x-axis
            values.

        Returns
        -------
        errlines : list
            List of `~mpl_toolkits.mplot3d.art3d.Line3DCollection` instances
            each containing an errorbar line.
        caplines : list
            List of `~mpl_toolkits.mplot3d.art3d.Line3D` instances each
            containing a capline object.
        limmarks : list
            List of `~mpl_toolkits.mplot3d.art3d.Line3D` instances each
            containing a marker with an upper or lower limit.

        Other Parameters
        ----------------
        data : indexable object, optional
            DATA_PARAMETER_PLACEHOLDER

        **kwargs
            All other keyword arguments for styling errorbar lines are passed
            `~mpl_toolkits.mplot3d.art3d.Line3DCollection`.

        Examples
        --------
        .. plot:: gallery/mplot3d/errorbar3d.py
        

## Axes3D.errorbar#assign:kwargs~2 {lead}
Drop anything that comes in as None to use the default instead.

## Axes3D.errorbar#assign:x {lead}
make sure all the args are iterable; use lists not arrays to
preserve units

## Axes3D.errorbar#assign:(data_line, base_style), {lead}
Create the main line and determine overall kwargs for child artists.
We avoid calling self.plot() directly, or self._get_lines(), because
that would call self._process_unit_info again, and do other indirect
data processing.

## Axes3D.errorbar#if:barsabove {lead}
Do this after creating `data_line` to avoid modifying `base_style`.

## Axes3D.errorbar#if:fmt.lower() != 'none' {lead}
Add line to plot, or throw it away and use it to determine kwargs.

## Axes3D.errorbar#if:fmt.lower() != 'none'/else/call:base_style.pop {lead}
Remove alpha=0 color that _process_plot_format returns.

## Axes3D.errorbar#for:key in ['marker', 'markersize', 'markerfacecolor', 'markeredgewidth', 'markeredgecolor', 'markevery', 'linestyle', 'fillstyle', 'drawstyle', 'dash_capstyle', 'dash_joinstyle', 'solid_capstyle', 'solid_joinstyle'] {lead}
Eject any line-specific information from format string, as it's not
needed for bars or caps.

## Axes3D.errorbar#assign:eb_lines_style {lead}
Make the style dict for the line collections (the bars).

## Axes3D.errorbar#assign:eb_cap_style {lead}
Make the style dict for caps (the "hats").

## Axes3D.errorbar._apply_mask#return {lead}
Return, for each array in *arrays*, the elements for which *mask*
is True, without using fancy indexing.

## Axes3D.errorbar._extract_errs#if:len(err.shape) == 2 {lead}
For separate +/- error values we need to unpack err

## Axes3D.errorbar#assign:errlines, caplines, limmarks {lead}
collect drawn items while looping over the three coordinates

## Axes3D.errorbar#assign:coorderrs~1 {lead}
list of endpoint coordinates, used for auto-scaling

## Axes3D.errorbar#assign:capmarker {lead}
define the markers used for errorbar caps and limits below
the dictionary key is mapped by the `i_xyz` helper dictionary

## Axes3D.errorbar#assign:quiversize~1 {lead}
Calculate marker size from points to quiver length. Because these are
not markers, and 3D Axes do not use the normal transform stack, this
is a bit involved. Since the quiver arrows will change size as the
scene is rotated, they are given a standard size based on viewing
them directly in planar form.

## Axes3D.errorbar#with:cbook._setattr_cm(self, elev=0, azim=0, roll=0) {lead}
quiversize is now in Axes coordinates, and to convert back to data
coordinates, we need to run it through the inverse 3D transform. For
consistency, this uses a fixed elevation, azimuth, and roll.

## Axes3D.errorbar#assign:quiversize~5 {lead}
elev=azim=roll=0 produces the Y-Z plane, so quiversize in 2D 'x' is
'y' in 3D, hence the 1 index.

## Axes3D.errorbar#assign:quiversize~6 {lead}
Quivers use a fixed 15-degree arrow head, so scale up the length so
that the size corresponds to the base. In other words, this constant
corresponds to the equation tan(15) = (base / 2) / (arrow length).

## Axes3D.errorbar#for:zdir, data, err, lolims, uplims in zip( ['x', 'y', 'z'], [x, y, z], [xerr, yerr, zerr], [xlolims, ylolims, zlolims], [xuplims, yuplims, zuplims]) {lead}
loop over x-, y-, and z-direction and draw relevant elements

## Axes3D.errorbar#for:zdir, data, err, lolims, uplims in zip( ['x', 'y', 'z'], [x, y, z], [xerr, yerr, zerr], [xlolims, ylolims, zlolims], [xuplims, yuplims, zuplims])/assign:lolims {lead}
arrays fine here, they are booleans and hence not units

## Axes3D.errorbar#for:zdir, data, err, lolims, uplims in zip( ['x', 'y', 'z'], [x, y, z], [xerr, yerr, zerr], [xlolims, ylolims, zlolims], [xuplims, yuplims, zuplims])/assign:coorderr {lead}
a nested list structure that expands to (xl,xh),(yl,yh),(zl,zh),
where x/y/z and l/h correspond to dimensions and low/high
positions of errorbars in a dimension we're looping over

## Axes3D.errorbar#for:zdir, data, err, lolims, uplims in zip( ['x', 'y', 'z'], [x, y, z], [xerr, yerr, zerr], [xlolims, ylolims, zlolims], [xuplims, yuplims, zuplims])/assign:nolims {lead}
draws capmarkers - flat caps orthogonal to the error bars

## Axes3D.errorbar#for:zdir, data, err, lolims, uplims in zip( ['x', 'y', 'z'], [x, y, z], [xerr, yerr, zerr], [xlolims, ylolims, zlolims], [xuplims, yuplims, zuplims])/if:nolims.any() and capsize > 0/assign:cap_lo {lead}
setting '_' for z-caps and '|' for x- and y-caps;
these markers will rotate as the viewing angle changes

## Axes3D.errorbar#assign:errorbar_container {lead}
Adapting errorbar containers for 3d case, assuming z-axis points "up"

## Axes3D.stem {doc}

        Create a 3D stem plot.

        A stem plot draws lines perpendicular to a baseline, and places markers
        at the heads. By default, the baseline is defined by *x* and *y*, and
        stems are drawn vertically from *bottom* to *z*.

        Parameters
        ----------
        x, y, z : array-like
            The positions of the heads of the stems. The stems are drawn along
            the *orientation*-direction from the baseline at *bottom* (in the
            *orientation*-coordinate) to the heads. By default, the *x* and *y*
            positions are used for the baseline and *z* for the head position,
            but this can be changed by *orientation*.

        linefmt : str, default: 'C0-'
            A string defining the properties of the vertical lines. Usually,
            this will be a color or a color and a linestyle:

            =========  =============
            Character  Line Style
            =========  =============
            ``'-'``    solid line
            ``'--'``   dashed line
            ``'-.'``   dash-dot line
            ``':'``    dotted line
            =========  =============

            Note: While it is technically possible to specify valid formats
            other than color or color and linestyle (e.g. 'rx' or '-.'), this
            is beyond the intention of the method and will most likely not
            result in a reasonable plot.

        markerfmt : str, default: 'C0o'
            A string defining the properties of the markers at the stem heads.

        basefmt : str, default: 'C3-'
            A format string defining the properties of the baseline.

        bottom : float, default: 0
            The position of the baseline, in *orientation*-coordinates.

        label : str, default: None
            The label to use for the stems in legends.

        orientation : {'x', 'y', 'z'}, default: 'z'
            The direction along which stems are drawn.

        data : indexable object, optional
            DATA_PARAMETER_PLACEHOLDER

        Returns
        -------
        `.StemContainer`
            The container may be treated like a tuple
            (*markerline*, *stemlines*, *baseline*)

        Examples
        --------
        .. plot:: gallery/mplot3d/stem3d_demo.py
        

## Axes3D.stem#if:orientation == 'x' {lead}
Determine the appropriate plane for the baseline and the direction of
stemlines based on the value of orientation.

## Axes3D.stem#assign:linestyle, linemarker, linecolor {lead}
Determine style for stem lines.

## Axes3D.stem#assign:baseline, {lead}
Plot everything in required order.

## get_test_data {doc}
Return a tuple X, Y, Z with a test data set.
