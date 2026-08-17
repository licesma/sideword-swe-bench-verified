---
style: numpy
---

## <module> {doc}

======================================
Radar chart (aka spider or star chart)
======================================

This example creates a radar chart, also known as a spider or star chart [1]_.

Although this example allows a frame of either 'circle' or 'polygon', polygon
frames don't have proper gridlines (the lines are circles instead of polygons).
It's possible to get a polygon grid by setting GRIDLINE_INTERPOLATION_STEPS in
`matplotlib.axis` to the desired number of vertices, but the orientation of the
polygon is not aligned with the radial axes.

.. [1] https://en.wikipedia.org/wiki/Radar_chart


## radar_factory {doc}

    Create a radar chart with `num_vars` axes.

    This function creates a RadarAxes projection and registers it.

    Parameters
    ----------
    num_vars : int
        Number of variables for radar chart.
    frame : {'circle', 'polygon'}
        Shape of frame surrounding axes.

    

## radar_factory#assign:theta {lead}
calculate evenly-spaced axis angles

## radar_factory.RadarTransform.transform_path_non_affine#if:path._interpolation_steps > 1 {lead}
Paths with non-unit interpolation steps correspond to gridlines,
in which case we force interpolation (to defeat PolarTransform's
autoconversion to circular arcs).

## radar_factory.RadarAxes.__init__#call:self.set_theta_zero_location {lead}
rotate plot such that the first axis is at the top

## radar_factory.RadarAxes.fill {doc}
Override fill so that line is closed by default

## radar_factory.RadarAxes.plot {doc}
Override plot so that line is closed by default

## radar_factory.RadarAxes._close_line#if:x[0] != x[-1] {lead}
FIXME: markers at x[0], y[0] get doubled-up

## radar_factory.RadarAxes._gen_axes_patch#if:frame == 'circle' {lead}
The Axes patch must be centered at (0.5, 0.5) and of radius 0.5
in axes coordinates.

## radar_factory.RadarAxes._gen_axes_spines#if:frame == 'circle'/elif:frame == 'polygon'/assign:spine {lead}
spine_type must be 'left'/'right'/'top'/'bottom'/'circle'.

## radar_factory.RadarAxes._gen_axes_spines#if:frame == 'circle'/elif:frame == 'polygon'/call:spine.set_transform {lead}
unit_regular_polygon gives a polygon of radius 1 centered at
(0, 0) but we want a polygon of radius 0.5 centered at (0.5,
0.5) in axes coordinates.

## example_data#assign:data {lead}
The following data is from the Denver Aerosol Sources and Health study.
See doi:10.1016/j.atmosenv.2008.12.017

The data are pollution source profile estimates for five modeled
pollution sources (e.g., cars, wood-burning, etc) that emit 7-9 chemical
species. The radar charts are experimented with here to see if we can
nicely visualize how the modeled source profiles change across four
scenarios:
 1) No gas-phase species present, just seven particulate counts on
    Sulfate
    Nitrate
    Elemental Carbon (EC)
    Organic Carbon fraction 1 (OC)
    Organic Carbon fraction 2 (OC2)
    Organic Carbon fraction 3 (OC3)
    Pyrolyzed Organic Carbon (OP)
 2)Inclusion of gas-phase specie carbon monoxide (CO)
 3)Inclusion of gas-phase specie ozone (O3).
 4)Inclusion of both gas-phase species is present...

## <module>#if:__name__ == '__main__'/for:ax, (title, case_data) in zip(axs.flat, data) {lead}
Plot the four cases from the example data on separate axes

## labels {lead}
add legend relative to top-left plot

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.path`
   - `matplotlib.path.Path`
   - `matplotlib.spines`
   - `matplotlib.spines.Spine`
   - `matplotlib.projections`
   - `matplotlib.projections.polar`
   - `matplotlib.projections.polar.PolarAxes`
   - `matplotlib.projections.register_projection`
