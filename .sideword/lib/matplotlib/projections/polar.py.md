---
style: numpy
---

## PolarTransform {doc}

    The base polar transform.

    This transform maps polar coordinates :math:`\theta, r` into Cartesian
    coordinates :math:`x, y = r \cos(\theta), r \sin(\theta)`
    (but does not fully transform into Axes coordinates or
    handle positioning in screen space).

    This transformation is designed to be applied to data after any scaling
    along the radial axis (e.g. log-scaling) has been applied to the input
    data.

    Path segments at a fixed radius are automatically transformed to circular
    arcs as long as ``path._interpolation_steps > 1``.
    

## PolarTransform.__init__ {doc}

        Parameters
        ----------
        axis : `~matplotlib.axis.Axis`, optional
            Axis associated with this transform. This is used to get the
            minimum radial limit.
        use_rmin : `bool`, optional
            If ``True``, subtract the minimum radial axis limit before
            transforming to Cartesian coordinates. *axis* must also be
            specified for this to take effect.
        

## PolarTransform._get_rorigin#return {lead}
Get lower r limit after being scaled by the radial scale transform

## PolarTransform.transform_non_affine#assign:theta, r {lead}
docstring inherited

## PolarTransform.transform_non_affine#if:self._apply_theta_transforms and self._axis is not None {lead}
PolarAxes does not use the theta transforms here, but apply them for
backwards-compatibility if not being used by it.

## PolarTransform.transform_path_non_affine#if:not len(path) or path._interpolation_steps == 1 {lead}
docstring inherited

## PolarTransform.transform_path_non_affine#for:trs, c in path.iter_segments()/if:c == Path.LINETO/if:t == last_t {trail}
Same angle: draw a straight line.

## PolarTransform.transform_path_non_affine#for:trs, c in path.iter_segments()/if:c == Path.LINETO/if:t == last_t/elif:r == last_r {trail}
Same radius: draw an arc.

## PolarTransform.transform_path_non_affine#for:trs, c in path.iter_segments()/if:c == Path.LINETO/if:t == last_t/elif:r == last_r/assign:last_td, td {lead}
The following is complicated by Path.arc() being
"helpful" and unwrapping the angles, but we don't want
that behavior here.

## PolarTransform.transform_path_non_affine#for:trs, c in path.iter_segments()/if:c == Path.LINETO/if:t == last_t/elif:r == last_r/if:last_td <= td/else/while:last_td - td > 360 {lead}
The reverse version also relies on the fact that all
codes but the first one are the same.

## PolarTransform.transform_path_non_affine#for:trs, c in path.iter_segments()/if:c == Path.LINETO/if:t == last_t/else {trail}
Interpolate.

## PolarTransform.transform_path_non_affine#for:trs, c in path.iter_segments()/if:c == Path.LINETO/else {trail}
Not a straight line.

## PolarTransform.inverted#return {lead}
docstring inherited

## PolarAffine {doc}

    The affine part of the polar projection.

    Scales the output so that maximum radius rests on the edge of the axes
    circle and the origin is mapped to (0.5, 0.5). The transform applied is
    the same to x and y components and given by:

    .. math::

        x_{1} = 0.5 \left [ \frac{x_{0}}{(r_{\max} - r_{\min})} + 1 \right ]

    :math:`r_{\min}, r_{\max}` are the minimum and maximum radial limits after
    any scaling (e.g. log scaling) has been removed.
    

## PolarAffine.__init__ {doc}

        Parameters
        ----------
        scale_transform : `~matplotlib.transforms.Transform`
            Scaling transform for the data. This is used to remove any scaling
            from the radial view limits.
        limits : `~matplotlib.transforms.BboxBase`
            View limits of the data. The only part of its bounds that is used
            is the y limits (for the radius limits).
        

## PolarAffine.get_matrix#if:self._invalid {lead}
docstring inherited

## InvertedPolarTransform {doc}

    The inverse of the polar transform, mapping Cartesian
    coordinate space *x* and *y* back to *theta* and *r*.
    

## InvertedPolarTransform.__init__ {doc}

        Parameters
        ----------
        axis : `~matplotlib.axis.Axis`, optional
            Axis associated with this transform. This is used to get the
            minimum radial limit.
        use_rmin : `bool`, optional
            If ``True`` add the minimum radial axis limit after
            transforming from Cartesian coordinates. *axis* must also be
            specified for this to take effect.
        

## InvertedPolarTransform.transform_non_affine#assign:x, y {lead}
docstring inherited

## InvertedPolarTransform.transform_non_affine#if:self._apply_theta_transforms and self._axis is not None {lead}
PolarAxes does not use the theta transforms here, but apply them for
backwards-compatibility if not being used by it.

## InvertedPolarTransform.inverted#return {lead}
docstring inherited

## ThetaFormatter {doc}

    Used to format the *theta* tick labels.  Converts the native
    unit of radians into degrees and adds a degree symbol.
    

## ThetaFormatter.__call__#return {lead}
Use Unicode rather than mathtext with \circ, so that it will work
correctly with any arbitrary font (assuming it has a degree sign),
whereas $5\circ$ will only work correctly with one of the supported
math fonts (Computer Modern and STIX).

## ThetaLocator {doc}

    Used to locate theta ticks.

    This will work the same as the base locator except in the case that the
    view spans the entire circle. In such cases, the previously used default
    locations of every 45 degrees are returned.
    

## ThetaTick {doc}

    A theta-axis tick.

    This subclass of `.XTick` provides angular ticks with some small
    modification to their re-positioning such that ticks are rotated based on
    tick location. This results in ticks that are correctly perpendicular to
    the arc spine.

    When 'auto' rotation is enabled, labels are also rotated to be parallel to
    the spine. The label padding is also applied here since it's not possible
    to use a generic axes transform to produce tick-specific padding.
    

## ThetaTick._apply_params#assign:trans~1 {lead}
Ensure transform is correct; sometimes this gets reset.

## ThetaTick.update_position#if:marker in (mmarkers.TICKUP, '|')~1/else/assign:trans {lead}
Don't modify custom tick line markers.

## ThetaTick.update_position#if:marker in (mmarkers.TICKUP, '|')~2/else/assign:trans {lead}
Don't modify custom tick line markers.

## ThetaTick.update_position#assign:pad {lead}
This extra padding helps preserve the look from previous releases but
is also needed because labels are anchored to their center.

## ThetaAxis {doc}

    A theta Axis.

    This overrides certain properties of an `.XAxis` to provide special-casing
    for an angular axis.
    

## ThetaAxis.axis_name {trail}
: Read-only name identifying the axis.

## ThetaAxis.clear#call:super().clear {lead}
docstring inherited

## ThetaAxis._set_scale#call:self.get_major_locator().set_params {lead}
LinearScale.set_default_locators_and_formatters just set the major
locator to be an AutoLocator, so we customize it here to have ticks
at sensible degree multiples.

## ThetaAxis._copy_tick_props {doc}
Copy the props from src tick to dest tick.

## ThetaAxis._copy_tick_props#assign:trans~1 {lead}
Ensure that tick transforms are independent so that padding works.

## RadialLocator {doc}

    Used to locate radius ticks.

    Ensures that all ticks are strictly positive.  For all other tasks, it
    delegates to the base `.Locator` (which may be different depending on the
    scale of the *r*-axis).
    

## RadialLocator.__call__#if:self._axes {lead}
Ensure previous behaviour with full circle non-annular views.

## RadialLocator._zero_in_bounds {doc}

        Return True if zero is within the valid values for the
        scale of the radial axis.
        

## RadialLocator.nonsingular#if:self._zero_in_bounds() and (vmin, vmax) == (-np.inf, np.inf) {lead}
docstring inherited

## RadialLocator.nonsingular#if:self._zero_in_bounds() and (vmin, vmax) == (-np.inf, np.inf)/return {lead}
Initial view limits

## RadialLocator.view_limits#if:self._zero_in_bounds() and vmax > vmin/assign:vmin {lead}
this allows inverted r/y-lims

## _ThetaShift {doc}

    Apply a padding shift based on axes theta limits.

    This is used to create padding for radial ticks.

    Parameters
    ----------
    axes : `~matplotlib.axes.Axes`
        The owning axes; used to determine limits.
    pad : float
        The padding to apply, in points.
    mode : {'min', 'max', 'rlabel'}
        Whether to shift away from the start (``'min'``) or the end (``'max'``)
        of the axes, or using the rlabel position (``'rlabel'``).
    

## RadialTick {doc}

    A radial-axis tick.

    This subclass of `.YTick` provides radial ticks with some small
    modification to their re-positioning such that ticks are rotated based on
    axes limits.  This results in ticks that are correctly perpendicular to
    the spine. Labels are also rotated to be perpendicular to the spine, when
    'auto' rotation is enabled.
    

## RadialTick._determine_anchor#if:mode == 'auto' {lead}
Note: angle is the (spine angle - 90) because it's used for the tick
& text setup, so all numbers below are -90 from (normed) spine angle.

## RadialTick.update_position#assign:text_angle~1 {trail}
between -90 and +90.

## RadialTick.update_position#if:marker == mmarkers.TICKLEFT~1/else/assign:trans {lead}
Don't modify custom tick line markers.

## RadialTick.update_position#assign:text_angle~2 {trail}
between -90 and +90.

## RadialTick.update_position#if:marker == mmarkers.TICKLEFT~2/else/assign:trans {lead}
Don't modify custom tick line markers.

## RadialAxis {doc}

    A radial Axis.

    This overrides certain properties of a `.YAxis` to provide special-casing
    for a radial axis.
    

## RadialAxis.axis_name {trail}
: Read-only name identifying the axis.

## RadialAxis.clear#call:super().clear {lead}
docstring inherited

## _is_full_circle_deg {doc}

    Determine if a wedge (in degrees) spans the full circle.

    The condition is derived from :class:`~matplotlib.patches.Wedge`.
    

## _is_full_circle_rad {doc}

    Determine if a wedge (in radians) spans the full circle.

    The condition is derived from :class:`~matplotlib.patches.Wedge`.
    

## _WedgeBbox {doc}

    Transform (theta, r) wedge Bbox into axes bounding box.

    Parameters
    ----------
    center : (float, float)
        Center of the wedge
    viewLim : `~matplotlib.transforms.Bbox`
        Bbox determining the boundaries of the wedge
    originLim : `~matplotlib.transforms.Bbox`
        Bbox determining the origin for the wedge, if different from *viewLim*
    

## _WedgeBbox.get_points#if:self._invalid {lead}
docstring inherited

## _WedgeBbox.get_points#if:self._invalid/assign:points[:, 0] {lead}
Scale angular limits to work with Wedge.

## _WedgeBbox.get_points#if:self._invalid/assign:points[:, 1]~1 {lead}
Scale radial limits based on origin radius.

## _WedgeBbox.get_points#if:self._invalid/assign:rscale {lead}
Scale radial limits to match axes limits.

## _WedgeBbox.get_points#if:self._invalid/assign:wedge {lead}
Generate bounding box for wedge.

## _WedgeBbox.get_points#if:self._invalid/assign:w, h {lead}
Ensure equal aspect ratio.

## PolarAxes {doc}

    A polar graph projection, where the input dimensions are *theta*, *r*.

    Theta starts pointing east and goes anti-clockwise.
    

## PolarAxes._default_theta_offset {lead}
docstring inherited

## PolarAxes.clear#call:super().clear {lead}
docstring inherited

## PolarAxes.xaxis {lead}
This is moved out of __init__ because non-separable axes don't use it

## PolarAxes.yaxis#arg:self {post}
Calling polar_axes.xaxis.clear() or polar_axes.yaxis.clear()
results in weird artifacts. Therefore we disable this for now.
self.spines['polar'].register_axis(self.yaxis)

## PolarAxes._originViewLim {lead}
A view limit where the minimum radius can be locked if the user
specifies an alternate origin.

## PolarAxes._direction {lead}
Handle angular offset and direction.

## PolarAxes._realViewLim {lead}
A view limit shifted to the correct location after accounting for
orientation and offset.

## PolarAxes.transScale {lead}
Transforms the x and y axis separately by a scale factor
It is assumed that this part will have non-linear components

## PolarAxes.axesLim {lead}
Scale view limit into a bbox around the selected wedge. This may be
smaller than the usual unit axes rectangle if not plotting the full
circle.

## PolarAxes.transWedge {lead}
Scale the wedge to fill the axes.

## PolarAxes.transAxes {lead}
Scale the axes to fill the figure.

## PolarAxes.transProjection {lead}
A (possibly non-linear) projection on the (already scaled)
data.  This one is aware of rmin

## PolarAxes._set_lim_and_transforms#call:self.transProjection.set_children {lead}
Add dependency on rorigin.

## PolarAxes.transProjectionAffine {lead}
An affine transformation on the data, generally to limit the
range of the axes

## PolarAxes.transData {lead}
The complete data transformation stack -- from data all the
way to display coordinates

1. Remove any radial axis scaling (e.g. log scaling)
2. Shift data in the theta direction
3. Project the data from polar to cartesian values
   (with the origin in the same place)
4. Scale and translate the cartesian values to Axes coordinates
   (here the origin is moved to the lower left of the Axes)
5. Move and scale to fill the Axes
6. Convert from Axes coordinates to Figure coordinates

## PolarAxes._xaxis_transform {lead}
This is the transform for theta-axis ticks.  It is
equivalent to transData, except it always puts r == 0.0 and r == 1.0
at the edge of the axis circles.

## PolarAxes._set_lim_and_transforms#assign:flipr_transform {lead}
The theta labels are flipped along the radius, so that text 1 is on
the outside by default. This should work the same as before.

## PolarAxes._yaxis_transform {lead}
This is the transform for r-axis ticks.  It scales the theta
axis so the gridlines from 0.0 to 1.0, now go from thetamin to
thetamax.

## PolarAxes._r_label_position {lead}
The r-axis labels are put at an angle and padded in the r-direction

## PolarAxes.draw#if:isinstance(self.patch, mpatches.Wedge)/assign:center {lead}
Backwards-compatibility: Any subclassed Axes might override the
patch to not be the Wedge that PolarAxes uses.

## PolarAxes.draw#assign:start {lead}
For backwards compatibility, any subclassed Axes might override the
spines to not include start/end that PolarAxes uses.

## PolarAxes.set_thetamax {doc}
Set the maximum theta limit in degrees.

## PolarAxes.get_thetamax {doc}
Return the maximum theta limit in degrees.

## PolarAxes.set_thetamin {doc}
Set the minimum theta limit in degrees.

## PolarAxes.get_thetamin {doc}
Get the minimum theta limit in degrees.

## PolarAxes.set_thetalim {doc}

        Set the minimum and maximum theta values.

        Can take the following signatures:

        - ``set_thetalim(minval, maxval)``: Set the limits in radians.
        - ``set_thetalim(thetamin=minval, thetamax=maxval)``: Set the limits
          in degrees.

        where minval and maxval are the minimum and maximum limits. Values are
        wrapped in to the range :math:`[0, 2\pi]` (in radians), so for example
        it is possible to do ``set_thetalim(-np.pi / 2, np.pi / 2)`` to have
        an axis symmetric around 0. A ValueError is raised if the absolute
        angle difference is larger than a full circle.
        

## PolarAxes.set_thetalim#assign:orig_lim {trail}
in radians

## PolarAxes.set_thetalim#if:abs(new_max - new_min) > 2 * np.pi {lead}
Parsing all permutations of *args, **kwargs is tricky; it is simpler
to let set_xlim() do it and then validate the limits.

## PolarAxes.set_thetalim#if:abs(new_max - new_min) > 2 * np.pi/call:self.set_xlim/arg:orig_lim {trail}
un-accept the change

## PolarAxes.set_theta_offset {doc}

        Set the offset for the location of 0 in radians.
        

## PolarAxes.get_theta_offset {doc}

        Get the offset for the location of 0 in radians.
        

## PolarAxes.set_theta_zero_location {doc}

        Set the location of theta's zero.

        This simply calls `set_theta_offset` with the correct value in radians.

        Parameters
        ----------
        loc : str
            May be one of "N", "NW", "W", "SW", "S", "SE", "E", or "NE".
        offset : float, default: 0
            An offset in degrees to apply from the specified *loc*. **Note:**
            this offset is *always* applied counter-clockwise regardless of
            the direction setting.
        

## PolarAxes.set_theta_direction {doc}

        Set the direction in which theta increases.

        clockwise, -1:
           Theta increases in the clockwise direction

        counterclockwise, anticlockwise, 1:
           Theta increases in the counterclockwise direction
        

## PolarAxes.get_theta_direction {doc}

        Get the direction in which theta increases.

        -1:
           Theta increases in the clockwise direction

        1:
           Theta increases in the counterclockwise direction
        

## PolarAxes.set_rmax {doc}

        Set the outer radial limit.

        Parameters
        ----------
        rmax : float
        

## PolarAxes.get_rmax {doc}

        Returns
        -------
        float
            Outer radial limit.
        

## PolarAxes.set_rmin {doc}

        Set the inner radial limit.

        Parameters
        ----------
        rmin : float
        

## PolarAxes.get_rmin {doc}

        Returns
        -------
        float
            The inner radial limit.
        

## PolarAxes.set_rorigin {doc}

        Update the radial origin.

        Parameters
        ----------
        rorigin : float
        

## PolarAxes.get_rorigin {doc}

        Returns
        -------
        float
        

## PolarAxes.set_rlim {doc}

        Set the radial axis view limits.

        This function behaves like `.Axes.set_ylim`, but additionally supports
        *rmin* and *rmax* as aliases for *bottom* and *top*.

        See Also
        --------
        .Axes.set_ylim
        

## PolarAxes.get_rlabel_position {doc}

        Returns
        -------
        float
            The theta position of the radius labels in degrees.
        

## PolarAxes.set_rlabel_position {doc}

        Update the theta position of the radius labels.

        Parameters
        ----------
        value : number
            The angular position of the radius labels in degrees.
        

## PolarAxes.set_thetagrids {doc}

        Set the theta gridlines in a polar plot.

        Parameters
        ----------
        angles : tuple with floats, degrees
            The angles of the theta gridlines.

        labels : tuple with strings or None
            The labels to use at each theta gridline. The
            `.projections.polar.ThetaFormatter` will be used if None.

        fmt : str or None
            Format string used in `matplotlib.ticker.FormatStrFormatter`.
            For example '%f'. Note that the angle that is used is in
            radians.

        Returns
        -------
        lines : list of `.lines.Line2D`
            The theta gridlines.

        labels : list of `.text.Text`
            The tick labels.

        Other Parameters
        ----------------
        **kwargs
            *kwargs* are optional `.Text` properties for the labels.

        See Also
        --------
        .PolarAxes.set_rgrids
        .Axis.get_gridlines
        .Axis.get_ticklabels
        

## PolarAxes.set_thetagrids#assign:angles~1 {lead}
Make sure we take into account unitized data

## PolarAxes.set_rgrids {doc}

        Set the radial gridlines on a polar plot.

        Parameters
        ----------
        radii : tuple with floats
            The radii for the radial gridlines

        labels : tuple with strings or None
            The labels to use at each radial gridline. The
            `matplotlib.ticker.ScalarFormatter` will be used if None.

        angle : float
            The angular position of the radius labels in degrees.

        fmt : str or None
            Format string used in `matplotlib.ticker.FormatStrFormatter`.
            For example '%f'.

        Returns
        -------
        lines : list of `.lines.Line2D`
            The radial gridlines.

        labels : list of `.text.Text`
            The tick labels.

        Other Parameters
        ----------------
        **kwargs
            *kwargs* are optional `.Text` properties for the labels.

        See Also
        --------
        .PolarAxes.set_thetagrids
        .Axis.get_gridlines
        .Axis.get_ticklabels
        

## PolarAxes.set_rgrids#assign:radii~1 {lead}
Make sure we take into account unitized data

## PolarAxes.format_coord#assign:screen_xy {lead}
docstring inherited

## PolarAxes.format_coord.format_sig {lead}
See ScalarFormatter.format_data_short.  For r, use #g-formatting
(as for linear axes), but for theta, use f-formatting as scientific
notation doesn't make sense and the trailing dot is ugly.

## PolarAxes.format_coord.format_sig#assign:prec {lead}
For "f", only count digits after decimal point.

## PolarAxes.get_data_ratio {doc}

        Return the aspect ratio of the data itself.  For a polar plot,
        this should always be 1.0
        

## PolarAxes.can_zoom {lead}
\# # Interactive panning

## PolarAxes.can_zoom {doc}

        Return whether this Axes supports the zoom box button functionality.

        A polar Axes does not support zoom boxes.
        

## PolarAxes.can_pan {doc}

        Return whether this Axes supports the pan/zoom button functionality.

        For a polar Axes, this is slightly misleading. Both panning and
        zooming are performed by the same button. Panning is performed
        in azimuth while zooming is done along the radial.
        

## PolarAxes.drag_pan#if:p.mode == 'drag_r_labels'/assign:dt {lead}
Deal with theta

## PolarAxes.drag_pan#if:p.mode == 'drag_r_labels'/elif:p.mode == 'zoom'/assign:scale {lead}
Deal with r

## <module>#assign:PolarAxes.PolarTransform {lead}
To keep things all self-contained, we can put aliases to the Polar classes
defined above. This isn't strictly necessary, but it makes some of the
code more readable, and provides a backwards compatible Polar API. In
particular, this is used by the :doc:`/gallery/specialty_plots/radar_chart`
example to override PolarTransform on a PolarAxes subclass, so make sure that
that example is unaffected before changing this.
