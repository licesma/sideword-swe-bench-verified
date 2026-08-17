---
style: numpy
---

## <module> {doc}

Streamline plotting for 2D vector fields.



## streamplot {doc}

    Draw streamlines of a vector flow.

    Parameters
    ----------
    x, y : 1D arrays
        An evenly spaced grid.
    u, v : 2D arrays
        *x* and *y*-velocities. The number of rows and columns must match
        the length of *y* and *x*, respectively.
    density : float or (float, float)
        Controls the closeness of streamlines. When ``density = 1``, the domain
        is divided into a 30x30 grid. *density* linearly scales this grid.
        Each cell in the grid can have, at most, one traversing streamline.
        For different densities in each direction, use a tuple
        (density_x, density_y).
    linewidth : float or 2D array
        The width of the stream lines. With a 2D array the line width can be
        varied across the grid. The array must have the same shape as *u*
        and *v*.
    color : matplotlib color code, or 2D array
        The streamline color. If given an array, its values are converted to
        colors using *cmap* and *norm*.  The array must have the same shape
        as *u* and *v*.
    cmap : `~matplotlib.colors.Colormap`
        Colormap used to plot streamlines and arrows. This is only used if
        *color* is an array.
    norm : `~matplotlib.colors.Normalize`
        Normalize object used to scale luminance data to 0, 1. If ``None``,
        stretch (min, max) to (0, 1). This is only used if *color* is an array.
    arrowsize : float
        Scaling factor for the arrow size.
    arrowstyle : str
        Arrow style specification.
        See `~matplotlib.patches.FancyArrowPatch`.
    minlength : float
        Minimum length of streamline in axes coordinates.
    start_points : Nx2 array
        Coordinates of starting points for the streamlines in data coordinates
        (the same coordinates as the *x* and *y* arrays).
    zorder : int
        The zorder of the stream lines and arrows.
        Artists with lower zorder values are drawn first.
    maxlength : float
        Maximum length of streamline in axes coordinates.
    integration_direction : {'forward', 'backward', 'both'}
        Integrate the streamline in forward, backward or both directions.
        default is ``'both'``.

    Returns
    -------
    stream_container : StreamplotSet
        Container object with attributes

        - ``lines``: `.LineCollection` of streamlines

        - ``arrows``: `.PatchCollection` containing `.FancyArrowPatch`
          objects representing the arrows half-way along stream lines.

        This container will probably change in the future to allow changes
        to the colormap, alpha, etc. for both lines and arrows, but these
        changes should be backward compatible.
    

## streamplot#if:transform is None {lead}
default to data coordinates

## streamplot#if:u.shape != grid.shape or v.shape != grid.shape {lead}
\# Sanity checks.

## streamplot#if:start_points is None/else/for:xs, ys in sp2~1 {lead}
Check if start_points are outside the data boundaries

## streamplot#if:start_points is None/else/assign:sp2[:, 0] {lead}
Convert start_points from data to array coords
Shift the seed points from the bottom left of the data so that
data2grid works properly.

## streamplot#for:t in trajectories/assign:tx, ty {lead}
Rescale from grid-coordinates to data-coordinates.

## streamplot#for:t in trajectories/assign:s {lead}
Add arrows half way along each trajectory.

## DomainMap {lead}
Coordinate definitions
========================

## DomainMap {doc}
Map representing different coordinate systems.

    Coordinate definitions:

    * axes-coordinates goes from 0 to 1 in the domain.
    * data-coordinates are specified by the input x-y coordinates.
    * grid-coordinates goes from 0 to N and 0 to M for an N x M grid,
      where N and M match the shape of the input data.
    * mask-coordinates goes from 0 to N and 0 to M for an N x M mask,
      where N and M are user-specified to control the density of streamlines.

    This class also has methods for adding trajectories to the StreamMask.
    Before adding a trajectory, run `start_trajectory` to keep track of regions
    crossed by a given trajectory. Later, if you decide the trajectory is bad
    (e.g., if the trajectory is very short) just call `undo_trajectory`.
    

## DomainMap.x_grid2mask {lead}
Constants for conversion between grid- and mask-coordinates

## DomainMap.grid2mask {doc}
Return nearest space in mask-coords from given grid-coords.

## Grid {doc}
Grid of data.

## Grid.within_grid {doc}
Return True if point is a valid index of grid.

## Grid.within_grid#return {lead}
Note that xi/yi can be floats; so, for example, we can't simply check
`xi < self.nx` since `xi` can be `self.nx - 1 < xi < self.nx`

## StreamMask {doc}
Mask to keep track of discrete regions crossed by streamlines.

    The resolution of this grid determines the approximate spacing between
    trajectories. Streamlines are only allowed to pass through zeroed cells:
    When a streamline enters a cell, that cell is set to 1, and no new
    streamlines are allowed to enter.
    

## StreamMask._start_trajectory {doc}
Start recording streamline trajectory

## StreamMask._undo_trajectory {doc}
Remove current trajectory from mask

## StreamMask._update_trajectory {doc}
Update current trajectory position in mask.

        If the new position has already been filled, raise `InvalidIndexError`.
        

## get_integrator {lead}
Integrator definitions
========================

## get_integrator#assign:u, v {lead}
rescale velocity onto grid-coordinates for integrations.

## get_integrator#assign:u_ax {lead}
speed (path length) will be in axes-coordinates

## get_integrator.integrate {doc}
Return x, y grid-coordinates of trajectory based on starting point.

        Integrate both forward and backward in time from starting point in
        grid coordinates.

        Integration is terminated when a trajectory reaches a domain boundary
        or when it crosses into an already occupied cell in the StreamMask. The
        resulting trajectory is None if it is shorter than `minlength`.
        

## get_integrator.integrate#if:stotal > minlength/else {trail}
reject short trajectories

## _integrate_rk12 {doc}
2nd-order Runge-Kutta algorithm with adaptive step size.

    This method is also referred to as the improved Euler's method, or Heun's
    method. This method is favored over higher-order methods because:

    1. To get decent looking trajectories and to sample every mask cell
       on the trajectory we need a small timestep, so a lower order
       solver doesn't hurt us unless the data is *very* high resolution.
       In fact, for cases where the user inputs
       data smaller or of similar grid size to the mask grid, the higher
       order corrections are negligible because of the very fast linear
       interpolation used in `interpgrid`.

    2. For high resolution input data (i.e. beyond the mask
       resolution), we must reduce the timestep. Therefore, an adaptive
       timestep is more suited to the problem as this would be very hard
       to judge automatically otherwise.

    This integrator is about 1.5 - 2x as fast as both the RK4 and RK45
    solvers in most setups on my machine. I would recommend removing the
    other two to keep things simple.
    

## _integrate_rk12#assign:maxerror {lead}
This error is below that needed to match the RK4 integrator. It
is set for visual reasons -- too low and corners start
appearing ugly and jagged. Can be tuned.

## _integrate_rk12#assign:maxds {lead}
This limit is important (for all integrators) to avoid the
trajectory skipping some mask cells. We could relax this
condition if we use the code which is commented out below to
increment the location gradually. However, due to the efficient
nature of the interpolation, this doesn't boost speed by much
for quite a bit of complexity.

## _integrate_rk12#while:dmap.grid.within_grid(xi, yi)/try/except:IndexError/assign:ds, xf_traj, yf_traj {lead}
Out of the domain on one of the intermediate integration steps.
Take an Euler step to the boundary to improve neatness.

## _integrate_rk12#while:dmap.grid.within_grid(xi, yi)/assign:error {lead}
Error is normalized to the axes coordinates

## _integrate_rk12#while:dmap.grid.within_grid(xi, yi)/if:error < maxerror {lead}
Only save step if within error tolerance

## _integrate_rk12#while:dmap.grid.within_grid(xi, yi)/if:error == 0 {lead}
recalculate stepsize based on step error

## _euler_step {doc}
Simple Euler integration step that extends streamline to boundary.

## interpgrid {lead}
Utility functions
========================

## interpgrid {doc}
Fast 2D, linear interpolation on an integer grid

## interpgrid#if:isinstance(xi, np.ndarray)/assign:xn {lead}
Check that xn, yn don't exceed max index

## interpgrid#if:isinstance(xi, np.ndarray)/else/if:x == (Nx - 1) {lead}
conditional is faster than clipping for integers

## _gen_starting_points {doc}
Yield starting points for streamlines.

    Trying points on the boundary first gives higher quality streamlines.
    This algorithm starts with a point on the mask corner and spirals inward.
    This algorithm is inefficient, but fast compared to rest of streamplot.
    
