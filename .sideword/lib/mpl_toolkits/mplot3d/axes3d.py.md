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

    3D axes object.
    

## Axes3D.__init__ {doc}

        Parameters
        ----------
        fig : Figure
            The parent figure.
        rect : (float, float, float, float)
            The ``(left, bottom, width, height)`` axes position.
        azim : float, optional
            Azimuthal viewing angle, defaults to -60.
        elev : float, optional
            Elevation viewing angle, defaults to 30.
        zscale : [%(scale)s], optional
            The z scale.  Note that currently, only a linear scale is
            supported.
        sharez : Axes3D, optional
            Other axes to share z-limits with.
        proj_type : {'persp', 'ortho'}
            The projection type, default 'persp'.

        Notes
        -----
        .. versionadded:: 1.2.1
            The *sharez* parameter.
        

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

## Axes3D.__init__#for:k in self.spines.keys() {lead}
mplot3d currently manages its own spines and needs these turned off
for bounding box calculations

## Axes3D.have_units {doc}

        Return *True* if units are set on the *x*, *y*, or *z* axes

        

## Axes3D.convert_zunits {doc}

        For artists in an axes, if the zaxis has units support,
        convert *z* using zaxis unit type

        .. versionadded :: 1.2.1

        

## Axes3D._process_unit_info {doc}

        Look for unit *kwargs* and update the axis instances as necessary

        

## Axes3D._process_unit_info#if:zdata is not None/if:not self.zaxis.have_units() {lead}
we only need to update if there is nothing set yet.

## Axes3D._process_unit_info#if:kwargs is not None {lead}
process kwargs 2nd since these will override default units

## Axes3D._process_unit_info#if:kwargs is not None/if:zunits != self.zaxis.units/if:zdata is not None {lead}
If the units being set imply a different converter,
we need to update.

## Axes3D.set_top_view#assign:xdwl {lead}
this happens to be the right view for the viewing coordinates
moved up and to the left slightly to fit labels and axes

## Axes3D.set_top_view#call:super().set_xlim {lead}
This is purposely using the 2D Axes's set_xlim and set_ylim,
because we are trying to place our viewing pane.

## Axes3D._init_axis {doc}
Init 3D axes; overrides creation of regular X/Y axes

## Axes3D.w_xaxis {lead}
Provide old aliases

## Axes3D.get_zaxis {doc}
Return the ``ZAxis`` (`~.axis3d.Axis`) instance.

## Axes3D.draw#call:self.patch.draw {lead}
draw the background patch

## Axes3D.draw#assign:locator {lead}
first, set the aspect
this is duplicated from `axes._base._AxesBase.draw`
but must be called before any of the artist are drawn as
it adjusts the view limits and the size of the bounding box
of the axes

## Axes3D.draw#assign:self.M {lead}
add the projection matrix to the renderer

## Axes3D.draw#assign:zorder_offset {lead}
Calculate projection of collections and patches and zorder them.
Make sure they are drawn above the grids.

## Axes3D.draw#if:self._axis3don/for:axis in self._get_axis_list()~1 {lead}
Draw panes first

## Axes3D.draw#if:self._axis3don/for:axis in self._get_axis_list()~2 {lead}
Then axes

## Axes3D.draw#call:super().draw {lead}
Then rest

## Axes3D._on_units_changed {doc}

        Callback for processing changes to axis units.

        Currently forces updates of data limits and view limits.
        

## Axes3D.get_autoscale_on {doc}

        Get whether autoscaling is applied for all axes on plot commands

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.get_autoscalez_on {doc}

        Get whether autoscaling for the z-axis is applied on plot commands

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.set_autoscale_on {doc}

        Set whether autoscaling is applied on plot commands

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.

        Parameters
        ----------
        b : bool
        

## Axes3D.set_autoscalez_on {doc}

        Set whether autoscaling for the z-axis is applied on plot commands

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.

        Parameters
        ----------
        b : bool
        

## Axes3D.set_zmargin {doc}

        Set padding of Z data limits prior to autoscaling.

        *m* times the data interval will be added to each
        end of that interval before it is used in autoscaling.

        accepts: float in range 0 to 1

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.margins {doc}

        Convenience method to set or retrieve autoscaling margins.

        signatures::
            margins()

        returns xmargin, ymargin, zmargin

        ::

            margins(margin)

            margins(xmargin, ymargin, zmargin)

            margins(x=xmargin, y=ymargin, z=zmargin)

            margins(..., tight=False)

        All forms above set the xmargin, ymargin and zmargin
        parameters. All keyword parameters are optional.  A single
        positional argument specifies xmargin, ymargin and zmargin.
        Passing both positional and keyword arguments for xmargin,
        ymargin, and/or zmargin is invalid.

        The *tight* parameter
        is passed to :meth:`autoscale_view`, which is executed after
        a margin is changed; the default here is *True*, on the
        assumption that when margins are specified, no additional
        padding to match tick marks is usually desired.  Setting
        *tight* to *None* will preserve the previous setting.

        Specifying any margin changes only the autoscaling; for example,
        if *xmargin* is not None, then *xmargin* times the X data
        interval will be added to each end of that interval before
        it is used in autoscaling.

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.autoscale {doc}

        Convenience method for simple axis view autoscaling.
        See :meth:`matplotlib.axes.Axes.autoscale` for full explanation.
        Note that this function behaves the same, but for all
        three axes.  Therefore, 'z' can be passed for *axis*,
        and 'both' applies to all three axes.

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.auto_scale_xyz#assign:X {lead}
This updates the bounding boxes as to keep a record as to what the
minimum sized rectangular volume holds the data.

## Axes3D.auto_scale_xyz#call:self.autoscale_view {lead}
Let autoscale_view figure out how to use this data.

## Axes3D.autoscale_view {doc}

        Autoscale the view limits using the data limits.
        See :meth:`matplotlib.axes.Axes.autoscale_view` for documentation.
        Note that this function applies to the 3D axes, and as such
        adds the *scalez* to the function arguments.

        .. versionchanged :: 1.1.0
            Function signature was changed to better match the 2D version.
            *tight* is now explicitly a kwarg and placed first.

        .. versionchanged :: 1.2.1
            This is now fully functional.

        

## Axes3D.autoscale_view#if:tight is None {lead}
This method looks at the rectangular volume (see above)
of data and decides how to scale the view portal to fit it.

## Axes3D.autoscale_view#if:tight is None/assign:_tight {lead}
if image data only just use the datalim

## Axes3D.get_w_lims {doc}
Get 3D world limits.

## Axes3D.set_xlim3d {doc}

        Set 3D x limits.

        See :meth:`matplotlib.axes.Axes.set_xlim` for full documentation.

        

## Axes3D.set_xlim3d#if:emit/for:other in self._shared_x_axes.get_siblings(self) {lead}
Call all of the other x-axes that are shared with this one

## Axes3D.set_ylim3d {doc}

        Set 3D y limits.

        See :meth:`matplotlib.axes.Axes.set_ylim` for full documentation.

        

## Axes3D.set_ylim3d#if:emit/for:other in self._shared_y_axes.get_siblings(self) {lead}
Call all of the other y-axes that are shared with this one

## Axes3D.set_zlim3d {doc}

        Set 3D z limits.

        See :meth:`matplotlib.axes.Axes.set_ylim` for full documentation

        

## Axes3D.set_zlim3d#if:emit/for:other in self._shared_z_axes.get_siblings(self) {lead}
Call all of the other y-axes that are shared with this one

## Axes3D.get_zlim3d {doc}
Get 3D z limits.

## Axes3D.set_xscale {lead}
We need to slightly redefine these to pass scalez=False
to their calls of autoscale_view.

## Axes3D.set_zscale {doc}

        Set the z-axis scale.

        Parameters
        ----------
        value : {"linear", "log", "symlog", "logit", ...}
            The axis scale type to apply.

        **kwargs
            Different keyword arguments are accepted, depending on the scale.
            See the respective class keyword arguments:

            - `matplotlib.scale.LinearScale`
            - `matplotlib.scale.LogScale`
            - `matplotlib.scale.SymmetricalLogScale`
            - `matplotlib.scale.LogitScale`

        Notes
        -----
        Currently, Axes3D objects only supports linear scales.
        Other scales may or may not work, and support for these
        is improving with each release.

        By default, Matplotlib supports the above mentioned scales.
        Additionally, custom scales may be registered using
        `matplotlib.scale.register_scale`. These scales may then also
        be used here as support is added.
        

## Axes3D.set_zticks {doc}

        Set z-axis tick locations.
        See :meth:`matplotlib.axes.Axes.set_yticks` for more details.

        .. note::
            Minor ticks are not supported.

        .. versionadded:: 1.1.0
        

## Axes3D.get_zticks {doc}

        Return the z ticks as a list of locations
        See :meth:`matplotlib.axes.Axes.get_yticks` for more details.

        .. note::
            Minor ticks are not supported.

        .. versionadded:: 1.1.0
        

## Axes3D.get_zmajorticklabels {doc}

        Get the ztick labels as a list of Text instances

        .. versionadded :: 1.1.0
        

## Axes3D.get_zminorticklabels {doc}

        Get the ztick labels as a list of Text instances

        .. note::
            Minor ticks are not supported. This function was added
            only for completeness.

        .. versionadded :: 1.1.0
        

## Axes3D.set_zticklabels {doc}

        Set z-axis tick labels.
        See :meth:`matplotlib.axes.Axes.set_yticklabels` for more details.

        .. note::
            Minor ticks are not supported by Axes3D objects.

        .. versionadded:: 1.1.0
        

## Axes3D.get_zticklabels {doc}

        Get ztick labels as a list of Text instances.
        See :meth:`matplotlib.axes.Axes.get_yticklabels` for more details.

        .. note::
            Minor ticks are not supported.

        .. versionadded:: 1.1.0
        

## Axes3D.zaxis_date {doc}

        Sets up z-axis ticks and labels that treat the z data as dates.

        *tz* is a timezone string or :class:`tzinfo` instance.
        Defaults to rc value.

        .. note::
            This function is merely provided for completeness.
            Axes3D objects do not officially support dates for ticks,
            and so this may or may not work as expected.

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.get_zticklines {doc}

        Get ztick lines as a list of Line2D instances.
        Note that this function is provided merely for completeness.
        These lines are re-calculated as the display changes.

        .. versionadded:: 1.1.0
        

## Axes3D.clabel {doc}

        This function is currently not implemented for 3D axes.
        Returns *None*.
        

## Axes3D.view_init {doc}

        Set the elevation and azimuth of the axes in degrees (not radians).

        This can be used to rotate the axes programmatically.

        'elev' stores the elevation angle in the z plane (in degrees).
        'azim' stores the azimuth angle in the x,y plane (in degrees).

        if elev or azim are None (default), then the initial value
        is used which was specified in the :class:`Axes3D` constructor.
        

## Axes3D.set_proj_type {doc}

        Set the projection type.

        Parameters
        ----------
        proj_type : str
            Type of projection, accepts 'persp' and 'ortho'.

        

## Axes3D.get_proj {doc}

        Create the projection matrix from the current viewing position.

        elev stores the elevation angle in the z plane
        azim stores the azimuth angle in the x,y plane

        dist is the distance of the eye viewing point from the object
        point.

        

## Axes3D.get_proj#assign:worldM {lead}
transform to uniform world coordinates 0-1.0,0-1.0,0-1.0

## Axes3D.get_proj#assign:R {lead}
look into the middle of the new coordinates

## Axes3D.get_proj#if:abs(relev) > np.pi/2/assign:V {lead}
upside down

## Axes3D.mouse_init {doc}

        Initializes mouse button callbacks to enable 3D rotation of the axes.
        Also optionally sets the mouse buttons for 3D rotation and zooming.

        Parameters
        ----------
        rotate_btn : int or list of int
            The mouse button or buttons to use for 3D rotation of the axes;
            defaults to 1.
        zoom_btn : int or list of int
            The mouse button or buttons to use to zoom the 3D axes; defaults to
            3.
        

## Axes3D._rotate_btn {lead}
coerce scalars into array-like, then convert into
a regular list to avoid comparisons against None
which breaks in recent versions of numpy.

## Axes3D.can_zoom {doc}

        Return *True* if this axes supports the zoom box button functionality.

        3D axes objects do not use the zoom box button.
        

## Axes3D.can_pan {doc}

        Return *True* if this axes supports the pan/zoom button functionality.

        3D axes objects do not use the pan/zoom button.
        

## Axes3D.cla {doc}

        Clear axes
        

## Axes3D.cla#call:super().cla {lead}
Disabling mouse interaction might have been needed a long
time ago, but I can't find a reason for it now - BVR (2012-03)
self.disable_mouse_rotation()

## Axes3D.disable_mouse_rotation {doc}
Disable mouse button callbacks.
        

## Axes3D.disable_mouse_rotation#for:cid in self._cids {lead}
Disconnect the various events we set.

## Axes3D.format_zdata {doc}

        Return *z* string formatted.  This function will use the
        :attr:`fmt_zdata` attribute if it is callable, else will fall
        back on the zaxis major formatter
        

## Axes3D.format_coord {doc}

        Given the 2D view coordinates attempt to guess a 3D coordinate.
        Looks for the nearest edge to the point and then assumes that
        the point is at the same z location as the nearest point on the edge.
        

## Axes3D.format_coord#if:self.button_pressed in self._rotate_btn/return {post}
ignore xd and yd and display angles instead

## Axes3D.format_coord#assign:p0, p1 {lead}
nearest edge

## Axes3D.format_coord#assign:x0, y0, z0 {lead}
scale the z value to match

## Axes3D._on_move {doc}
Mouse moving

        button-1 rotates by default.  Can be set explicitly in mouse_init().
        button-3 zooms by default.  Can be set explicitly in mouse_init().
        

## Axes3D._on_move#if:x is None {lead}
In case the mouse is out of bounds.

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn {lead}
Rotation

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn/if:dx == 0 and dy == 0 {lead}
rotate viewing point
get the x and y pixel coords

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn/elif:self.button_pressed in self._zoom_btn {lead~1}
       elif self.button_pressed == 2:

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn/call:self.figure.canvas.draw_idle {post}
pan view
project xv,yv,zv -> xw,yw,zw
pan

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn/elif:self.button_pressed in self._zoom_btn {lead~2}
           pass

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn/elif:self.button_pressed in self._zoom_btn {lead~3}
Zoom

## Axes3D._on_move#if:self.button_pressed in self._rotate_btn/elif:self.button_pressed in self._zoom_btn/assign:minx, maxx, miny, maxy, minz, maxz {lead}
zoom view
hmmm..this needs some help from clipping....

## Axes3D.set_zlabel {doc}

        Set zlabel.  See doc for :meth:`set_ylabel` for description.
        

## Axes3D.get_zlabel {doc}

        Get the z-label text string.

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.get_frame_on {lead}
\### Axes rectangle characteristics

## Axes3D.get_frame_on {doc}

        Get whether the 3D axes panels are drawn.

        .. versionadded :: 1.1.0
        

## Axes3D.set_frame_on {doc}

        Set whether the 3D axes panels are drawn.

        .. versionadded :: 1.1.0

        Parameters
        ----------
        b : bool
        

## Axes3D.grid {doc}

        Set / unset 3D grid.

        .. note::

            Currently, this function does not behave the same as
            :meth:`matplotlib.axes.Axes.grid`, but it is intended to
            eventually support that behavior.

        .. versionchanged :: 1.1.0
            This function was changed, but not tested. Please report any bugs.
        

## Axes3D.grid#if:len(kwargs) {lead}
TODO: Operate on each axes separately

## Axes3D.ticklabel_format {doc}

        Convenience method for manipulating the ScalarFormatter
        used by default for linear axes in Axed3D objects.

        See :meth:`matplotlib.axes.Axes.ticklabel_format` for full
        documentation.  Note that this version applies to all three
        axes of the Axes3D object.  Therefore, the *axis* argument
        will also accept a value of 'z' and the value of 'both' will
        apply to all three axes.

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.ticklabel_format#if:scilimits is not None/try/expr:m+n+1 {trail}
check that both are numbers

## Axes3D.locator_params {doc}

        Convenience method for controlling tick locators.

        See :meth:`matplotlib.axes.Axes.locator_params` for full
        documentation.  Note that this is for Axes3D objects,
        therefore, setting *axis* to 'both' will result in the
        parameters being set for all three axes.  Also, *axis*
        can also take a value of 'z' to apply parameters to the
        z axis.

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.tick_params {doc}

        Convenience method for changing the appearance of ticks and
        tick labels.

        See :meth:`matplotlib.axes.Axes.tick_params` for more complete
        documentation.

        The only difference is that setting *axis* to 'both' will
        mean that the settings are applied to all three axes. Also,
        the *axis* parameter also accepts a value of 'z', which
        would mean to apply to only the z-axis.

        Also, because of how Axes3D objects are drawn very differently
        from regular 2D axes, some of these settings may have
        ambiguous meaning.  For simplicity, the 'z' axis will
        accept settings as if it was like the 'y' axis.

        .. note::
            While this function is currently implemented, the core part
            of the Axes3D object may ignore some of these settings.
            Future releases will fix this. Priority will be given to
            those who file bugs.

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.invert_zaxis {lead}
\## data limits, ticks, tick labels, and formatting

## Axes3D.invert_zaxis {doc}

        Invert the z-axis.

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.zaxis_inverted {doc}

        Returns True if the z-axis is inverted.

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.get_zbound {doc}

        Returns the z-axis numerical bounds where::

          lowerBound < upperBound

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.set_zbound {doc}

        Set the lower and upper numerical bounds of the z-axis.
        This method will honor axes inversion regardless of parameter order.
        It will not change the :attr:`_autoscaleZon` attribute.

        .. versionadded :: 1.1.0
            This function was added, but not tested. Please report any bugs.
        

## Axes3D.text {doc}

        Add text to the plot. kwargs will be passed on to Axes.text,
        except for the `zdir` keyword, which sets the direction to be
        used as the z direction.
        

## Axes3D.plot {doc}

        Plot 2D or 3D data.

        Parameters
        ----------
        xs : 1D array-like
            x coordinates of vertices.
        ys : 1D array-like
            y coordinates of vertices.
        zs : scalar or 1D array-like
            z coordinates of vertices; either one for all points or one for
            each point.
        zdir : {'x', 'y', 'z'}
            When plotting 2D data, the direction to use as z ('x', 'y' or 'z');
            defaults to 'z'.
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

        By default it will be colored in shades of a solid color, but it also
        supports color mapping by supplying the *cmap* argument.

        .. note::

           The *rcount* and *ccount* kwargs, which both default to 50,
           determine the maximum number of samples used in each direction.  If
           the input data is larger, it will be downsampled (by slicing) to
           these numbers of points.

        Parameters
        ----------
        X, Y, Z : 2d arrays
            Data values.

        rcount, ccount : int
            Maximum number of samples used in each direction.  If the input
            data is larger, it will be downsampled (by slicing) to these
            numbers of points.  Defaults to 50.

            .. versionadded:: 2.0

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

        shade : bool
            Whether to shade the facecolors. Defaults to True. Shading is
            always disabled when `cmap` is specified.

        lightsource : `~matplotlib.colors.LightSource`
            The lightsource to use when `shade` is True.

        **kwargs
            Other arguments are forwarded to `.Poly3DCollection`.
        

## Axes3D.plot_surface#assign:X, Y, Z {lead}
TODO: Support masked arrays

## Axes3D.plot_surface#if:rcParams['_internal.classic_mode']/assign:compute_strides {lead}
Strides have priority over counts in classic mode.
So, only compute strides from counts
if counts were explicitly given

## Axes3D.plot_surface#if:rcParams['_internal.classic_mode']/else/assign:compute_strides {lead}
If the strides are provided then it has priority.
Otherwise, compute the strides from the counts.

## Axes3D.plot_surface#assign:row_inds {lead}
evenly spaced, and including both endpoints

## Axes3D.plot_surface#assign:colset {trail}
the sampled facecolor

## Axes3D.plot_surface#for:rs, rs_next in zip(row_inds[:-1], row_inds[1:])/for:cs, cs_next in zip(col_inds[:-1], col_inds[1:])/assign:ps~1 {lead}
+1 ensures we share edges between polygons

## Axes3D.plot_surface#for:rs, rs_next in zip(row_inds[:-1], row_inds[1:])/for:cs, cs_next in zip(col_inds[:-1], col_inds[1:])/assign:ps~2 {lead}
ps = np.stack(ps, axis=-1)

## Axes3D.plot_surface#assign:polyc {lead}
note that the striding causes some polygons to have more coordinates
than others

## Axes3D.plot_surface#if:fcolors is not None/elif:cmap/assign:avg_z {lead}
doesn't vectorize because polys is jagged

## Axes3D._generate_normals {doc}

        Takes a list of polygons and return an array of their normals.

        Normals point towards the viewer for a face with its vertices in
        counterclockwise order, following the right hand rule.

        Uses three points equally spaced around the polygon.
        This normal of course might not make sense for polygons with more than
        three points not lying in a plane, but it's a plausible and fast
        approximation.

        Parameters
        ----------
        polygons: list of (M_i, 3) array_like, or (..., M, 3) array_like
            A sequence of polygons to compute normals for, which can have
            varying numbers of vertices. If the polygons all have the same
            number of vertices and array is passed, then the operation will
            be vectorized.

        Returns
        -------
        normals: (..., 3) array_like
            A normal vector estimated for the polygon.

        

## Axes3D._generate_normals#if:isinstance(polygons, np.ndarray)/assign:n {lead}
optimization: polygons all have the same number of points, so can
vectorize

## Axes3D._generate_normals#if:isinstance(polygons, np.ndarray)/else/assign:v1 {lead}
The subtraction doesn't vectorize because polygons is jagged.

## Axes3D._shade_colors {doc}

        Shade *color* using normal vectors given by *normals*.
        *color* can also be an array of the same length as *normals*.
        

## Axes3D._shade_colors#if:lightsource is None/assign:lightsource {lead}
chosen for backwards-compatibility

## Axes3D._shade_colors#if:mask.any()/assign:in_norm {lead}
convert dot product to allowed shading fractions

## Axes3D._shade_colors#if:mask.any()/assign:alpha {lead}
shape of color should be (M, 4) (where M is number of faces)
shape of shade should be (M,)
colors should have final shape of (M, 4)

## Axes3D.plot_wireframe {doc}

        Plot a 3D wireframe.

        .. note::

           The *rcount* and *ccount* kwargs, which both default to 50,
           determine the maximum number of samples used in each direction.  If
           the input data is larger, it will be downsampled (by slicing) to
           these numbers of points.

        Parameters
        ----------
        X, Y, Z : 2d arrays
            Data values.

        rcount, ccount : int
            Maximum number of samples used in each direction.  If the input
            data is larger, it will be downsampled (by slicing) to these
            numbers of points.  Setting a count to zero causes the data to be
            not sampled in the corresponding direction, producing a 3D line
            plot rather than a wireframe plot.  Defaults to 50.

            .. versionadded:: 2.0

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
            Other arguments are forwarded to `.Line3DCollection`.
        

## Axes3D.plot_wireframe#assign:X, Y, Z {lead}
FIXME: Support masked arrays

## Axes3D.plot_wireframe#if:rcParams['_internal.classic_mode']/if:has_count {lead}
Strides have priority over counts in classic mode.
So, only compute strides from counts
if counts were explicitly given

## Axes3D.plot_wireframe#if:rcParams['_internal.classic_mode']/else/if:not has_stride {lead}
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

        where triangulation is a :class:`~matplotlib.tri.Triangulation`
        object, or::

          plot_trisurf(X, Y, ...)
          plot_trisurf(X, Y, triangles, ...)
          plot_trisurf(X, Y, triangles=triangles, ...)

        in which case a Triangulation object will be created.  See
        :class:`~matplotlib.tri.Triangulation` for a explanation of
        these possibilities.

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
        vmin, vmax : scalar, optional, default: None
            Minimum and maximum value to map.
        shade : bool
            Whether to shade the facecolors. Defaults to True. Shading is
            always disabled when *cmap* is specified.
        lightsource : `~matplotlib.colors.LightSource`
            The lightsource to use when *shade* is True.
        **kwargs
            All other arguments are passed on to
            :class:`~mpl_toolkits.mplot3d.art3d.Poly3DCollection`

        Examples
        --------

        .. plot:: gallery/mplot3d/trisurf3d.py
        .. plot:: gallery/mplot3d/trisurf3d_2.py

        .. versionadded:: 1.2.0
            This plotting function was added for the v1.2.0 release.
        

## Axes3D.plot_trisurf#if:color is None {lead}
TODO: Support custom face colours

## Axes3D.plot_trisurf#if:'Z' in kwargs/else/assign:args {lead}
We do this so Z doesn't get passed as an arg to PolyCollection

## Axes3D.plot_trisurf#if:cmap/assign:avg_z {lead}
average over the three points of each triangle

## Axes3D._3d_extend_contour {doc}

        Extend a contour in 3D by creating
        

## Axes3D._3d_extend_contour#for:z, linec in zip(levels, colls)/assign:polyverts~2 {lead}
all polygons have 4 vertices, so vectorize

## Axes3D.contour {doc}

        Create a 3D contour plot.

        Parameters
        ----------
        X, Y, Z : array-likes
            Input data.
        extend3d : bool
            Whether to extend contour in 3D; defaults to False.
        stride : int
            Step size for extending contour.
        zdir : {'x', 'y', 'z'}
            The direction to use; defaults to 'z'.
        offset : scalar
            If specified, plot a projection of the contour lines at this
            position in a plane normal to zdir
        *args, **kwargs
            Other arguments are forwarded to `matplotlib.axes.Axes.contour`.

        Returns
        -------
        matplotlib.contour.QuadContourSet
        

## Axes3D.tricontour {doc}

        Create a 3D contour plot.

        .. versionchanged:: 1.3.0
            Added support for custom triangulations

        .. note::
            This method currently produces incorrect output due to a
            longstanding bug in 3D PolyCollection rendering.

        Parameters
        ----------
        X, Y, Z : array-likes
            Input data.
        extend3d : bool
            Whether to extend contour in 3D; defaults to False.
        stride : int
            Step size for extending contour.
        zdir : {'x', 'y', 'z'}
            The direction to use; defaults to 'z'.
        offset : scalar
            If specified, plot a projection of the contour lines at this
            position in a plane normal to zdir
        *args, **kwargs
            Other arguments are forwarded to `matplotlib.axes.Axes.tricontour`.

        Returns
        -------
        matplotlib.tri.tricontour.TriContourSet
        

## Axes3D.tricontour#if:'Z' in kwargs/else/assign:args {lead}
We do this so Z doesn't get passed as an arg to Axes.tricontour

## Axes3D.contourf {doc}

        Create a 3D filled contour plot.

        Parameters
        ----------
        X, Y, Z : array-likes
            Input data.
        zdir : {'x', 'y', 'z'}
            The direction to use; defaults to 'z'.
        offset : scalar
            If specified, plot a projection of the contour lines at this
            position in a plane normal to zdir
        *args, **kwargs
            Other arguments are forwarded to `matplotlib.axes.Axes.contourf`.

        Returns
        -------
        matplotlib.contour.QuadContourSet

        Notes
        -----
        .. versionadded:: 1.1.0
            The *zdir* and *offset* parameters.
        

## Axes3D.tricontourf {doc}

        Create a 3D filled contour plot.

        .. note::
            This method currently produces incorrect output due to a
            longstanding bug in 3D PolyCollection rendering.

        Parameters
        ----------
        X, Y, Z : array-likes
            Input data.
        zdir : {'x', 'y', 'z'}
            The direction to use; defaults to 'z'.
        offset : scalar
            If specified, plot a projection of the contour lines at this
            position in a plane normal to zdir
        *args, **kwargs
            Other arguments are forwarded to
            `matplotlib.axes.Axes.tricontourf`.

        Returns
        -------
        matplotlib.tri.tricontour.TriContourSet

        Notes
        -----
        .. versionadded:: 1.1.0
            The *zdir* and *offset* parameters.
        .. versionchanged:: 1.3.0
            Added support for custom triangulations
        

## Axes3D.tricontourf#if:'Z' in kwargs/else/assign:args {lead}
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
        zs : float or array-like, optional, default: 0
            The z-positions. Either an array of the same length as *xs* and
            *ys* or a single value to place all points in the same plane.
        zdir : {'x', 'y', 'z', '-x', '-y', '-z'}, optional, default: 'z'
            The axis direction for the *zs*. This is useful when plotting 2D
            data on a 3D Axes. The data must be passed as *xs*, *ys*. Setting
            *zdir* to 'y' then plots the data to the x-z-plane.

            See also :doc:`/gallery/mplot3d/2dcollections3d`.

        s : scalar or array-like, optional, default: 20
            The marker size in points**2. Either an array of the same length
            as *xs* and *ys* or a single value to make all markers the same
            size.
        c : color, sequence, or sequence of color, optional
            The marker color. Possible values:

            - A single color format string.
            - A sequence of color specifications of length n.
            - A sequence of n numbers to be mapped to colors using *cmap* and
              *norm*.
            - A 2-D array in which the rows are RGB or RGBA.

            For more details see the *c* argument of `~.axes.Axes.scatter`.
        depthshade : bool, optional, default: True
            Whether to shade the scatter markers to give the appearance of
            depth.
        **kwargs
            All other arguments are passed on to `~.axes.Axes.scatter`.

        Returns
        -------
        paths : `~matplotlib.collections.PathCollection`
        

## Axes3D.scatter#assign:s/arg:s {trail}
This doesn't have to match x, y in size.

## Axes3D.bar {doc}

        Add 2D bar(s).

        Parameters
        ----------
        left : 1D array-like
            The x coordinates of the left sides of the bars.
        height : 1D array-like
            The height of the bars.
        zs : scalar or 1D array-like
            Z coordinate of bars; if a single value is specified, it will be
            used for all bars.
        zdir : {'x', 'y', 'z'}
            When plotting 2D data, the direction to use as z ('x', 'y' or 'z');
            defaults to 'z'.
        **kwargs
            Other arguments are forwarded to `matplotlib.axes.Axes.bar`.

        Returns
        -------
        mpl_toolkits.mplot3d.art3d.Patch3DCollection
        

## Axes3D.bar#if:len(verts) > 0/assign:xs, ys {lead}
the following has to be skipped if verts is empty
NOTE: Bugs could still occur if len(verts) > 0,
      but the "2nd dimension" is empty.

## Axes3D.bar3d {doc}
Generate a 3D barplot.

        This method creates three dimensional barplot where the width,
        depth, height, and color of the bars can all be uniquely set.

        Parameters
        ----------
        x, y, z : array-like
            The coordinates of the anchor point of the bars.

        dx, dy, dz : scalar or array-like
            The width, depth, and height of the bars, respectively.

        color : sequence of valid color specifications, optional
            The color of the bars can be specified globally or
            individually. This parameter can be:

              - A single color value, to color all bars the same color.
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

        shade : bool, optional (default = True)
            When true, this shades the dark sides of the bars (relative
            to the plot's source of light).

        **kwargs
            Any additional keyword arguments are passed onto
            `~.art3d.Poly3DCollection`.

        Returns
        -------
        collection : `~.art3d.Poly3DCollection`
            A collection of three dimensional polygons representing
            the bars.
        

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

        ax.quiver(X, Y, Z, U, V, W, /, length=1, arrow_length_ratio=.3, \
pivot='tail', normalize=False, **kwargs)

        Plot a 3D field of arrows.

        The arguments could be array-like or scalars, so long as they
        they can be broadcast together. The arguments can also be
        masked arrays. If an element in any of argument is masked, then
        that corresponding quiver element will not be plotted.

        Parameters
        ----------
        X, Y, Z : array-like
            The x, y and z coordinates of the arrow locations (default is
            tail of arrow; see *pivot* kwarg)

        U, V, W : array-like
            The x, y and z components of the arrow vectors

        length : float
            The length of each quiver, default to 1.0, the unit is
            the same with the axes

        arrow_length_ratio : float
            The ratio of the arrow head with respect to the quiver,
            default to 0.3

        pivot : {'tail', 'middle', 'tip'}
            The part of the arrow that is at the grid point; the arrow
            rotates about this point, hence the name *pivot*.
            Default is 'tail'

        normalize : bool
            When True, all of the arrows will be the same length. This
            defaults to False, where the arrows will be different lengths
            depending on the values of u,v,w.

        **kwargs
            Any additional keyword arguments are delegated to
            :class:`~matplotlib.collections.LineCollection`
        

## Axes3D.quiver.calc_arrow {doc}

            To calculate the arrow head. uvw should be a unit vector.
            We normalize it here:
            

## Axes3D.quiver.calc_arrow#assign:norm {lead}
get unit direction vector perpendicular to (u,v,w)

## Axes3D.quiver.calc_arrow#assign:ra {lead}
compute the two arrowhead direction unit vectors

## Axes3D.quiver.calc_arrow#assign:Rpos {lead}
construct the rotation matrices

## Axes3D.quiver.calc_arrow#assign:Rneg {lead}
opposite rotation negates all the sin terms

## Axes3D.quiver.calc_arrow#return {lead}
multiply them to get the rotated vector

## Axes3D.quiver#assign:argi {lead}
handle args

## Axes3D.quiver#assign:input_args~1 {lead}
first 6 arguments are X, Y, Z, U, V, W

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

## Axes3D.quiver#if:len(XYZ) > 0/assign:heads.shape {lead}
stack left and right head lines together

## Axes3D.quiver#if:len(XYZ) > 0/assign:heads~2 {lead}
transpose to get a list of lines

## Axes3D.voxels {doc}

        ax.voxels([x, y, z,] /, filled, facecolors=None, edgecolors=None, \
**kwargs)

        Plot a set of filled voxels

        All voxels are plotted as 1x1x1 cubes on the axis, with filled[0,0,0]
        placed with its lower corner at the origin. Occluded faces are not
        plotted.

        .. versionadded:: 2.1

        Parameters
        ----------
        filled : 3D np.array of bool
            A 3d array of values, with truthy values indicating which voxels
            to fill

        x, y, z : 3D np.array, optional
            The coordinates of the corners of the voxels. This should broadcast
            to a shape one larger in every dimension than the shape of
            `filled`.  These can be used to plot non-cubic voxels.

            If not specified, defaults to increasing integers along each axis,
            like those returned by :func:`~numpy.indices`.
            As indicated by the ``/`` in the function signature, these
            arguments can only be passed positionally.

        facecolors, edgecolors : array_like, optional
            The color to draw the faces and edges of the voxels. Can only be
            passed as keyword arguments.
            This parameter can be:

              - A single color value, to color all voxels the same color. This
                can be either a string, or a 1D rgb/rgba array
              - ``None``, the default, to use a single color for the faces, and
                the style default for the edges.
              - A 3D ndarray of color names, with each item the color for the
                corresponding voxel. The size must match the voxels.
              - A 4D ndarray of rgb/rgba data, with the components along the
                last axis.

        shade : bool
            Whether to shade the facecolors. Defaults to True. Shading is
            always disabled when *cmap* is specified.

            .. versionadded:: 3.1

        lightsource : `~matplotlib.colors.LightSource`
            The lightsource to use when *shade* is True.

            .. versionadded:: 3.1

        **kwargs
            Additional keyword arguments to pass onto
            :func:`~mpl_toolkits.mplot3d.art3d.Poly3DCollection`

        Returns
        -------
        faces : dict
            A dictionary indexed by coordinate, where ``faces[i,j,k]`` is a
            `Poly3DCollection` of the faces drawn for the voxel
            ``filled[i,j,k]``. If no faces were drawn for a given voxel, either
            because it was not asked to be drawn, or it is fully occluded, then
            ``(i,j,k) not in faces``.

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
Generator of cyclic permutation matrices.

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

## get_test_data {doc}

    Return a tuple X, Y, Z with a test data set.
    

## <module>#call:proj.projection_registry.register {lead}
\#######################################################
Register Axes3D as a 'projection' object available
for use just like any other axes
\#######################################################
