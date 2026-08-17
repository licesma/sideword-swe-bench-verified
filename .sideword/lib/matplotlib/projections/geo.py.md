---
style: plain
---

## GeoAxes {doc}
An abstract base class for geographic projections.

## GeoAxes.ThetaFormatter {doc}

        Used to format the theta tick labels.  Converts the native
        unit of radians into degrees and adds a degree symbol.
        

## GeoAxes._init_axis#call:self._update_transScale {lead}
Do not register xaxis or yaxis with spines -- as done in
Axes._init_axis() -- until GeoAxes.xaxis.cla() works.
self.spines['geo'].register_axis(self.yaxis)

## GeoAxes.cla#call:self.yaxis.set_tick_params/arg:label1On {post}
Why do we need to turn on yaxis tick labels, but
xaxis tick labels are already on?

## GeoAxes.transProjection {lead}
A (possibly non-linear) projection on the (already scaled) data

## GeoAxes.transData {lead}
The complete data transformation stack -- from data all the
way to display coordinates

## GeoAxes._xaxis_pretransform {lead}
This is the transform for longitude ticks.

## GeoAxes._set_lim_and_transforms#assign:yaxis_stretch {lead}
This is the transform for latitude ticks.

## GeoAxes.format_coord {doc}
return a format string formatting the coordinate

## GeoAxes.set_longitude_grid {doc}

        Set the number of degrees between each longitude grid.
        

## GeoAxes.set_longitude_grid#assign:grid {lead}
Skip -180 and 180, which are the fixed limits.

## GeoAxes.set_latitude_grid {doc}

        Set the number of degrees between each latitude grid.
        

## GeoAxes.set_latitude_grid#assign:grid {lead}
Skip -90 and 90, which are the fixed limits.

## GeoAxes.set_longitude_grid_ends {doc}

        Set the latitude(s) at which to stop drawing the longitude grids.
        

## GeoAxes.get_data_ratio {doc}

        Return the aspect ratio of the data itself.
        

## GeoAxes.can_zoom {lead}
\## Interactive panning

## GeoAxes.can_zoom {doc}

        Return *True* if this axes supports the zoom box button functionality.

        This axes object does not support interactive zoom box.
        

## GeoAxes.can_pan {doc}

        Return *True* if this axes supports the pan/zoom button functionality.

        This axes object does not support interactive pan/zoom.
        

## _GeoTransform.input_dims {lead}
Factoring out some common functionality.

## _GeoTransform.__init__ {doc}

        Create a new geographical transform.

        Resolution is the number of steps to interpolate between each input
        line segment to approximate its path in curved space.
        

## _GeoTransform.transform_path_non_affine#assign:ipath {lead}
docstring inherited

## AitoffAxes.AitoffTransform {doc}
The base Aitoff transform.

## AitoffAxes.AitoffTransform.transform_non_affine#assign:longitude {lead}
docstring inherited

## AitoffAxes.AitoffTransform.transform_non_affine#assign:half_long {lead}
Pre-compute some values

## AitoffAxes.AitoffTransform.transform_non_affine#assign:alpha[alpha == 0.0] {lead}
Avoid divide-by-zero errors using same method as NumPy.

## AitoffAxes.AitoffTransform.transform_non_affine#assign:sinc_alpha {lead}
We want unnormalized sinc.  numpy.sinc gives us normalized

## AitoffAxes.AitoffTransform.inverted#return {lead}
docstring inherited

## AitoffAxes.InvertedAitoffTransform.transform_non_affine#return {lead}
docstring inherited
MGDTODO: Math is hard ;(

## AitoffAxes.InvertedAitoffTransform.inverted#return {lead}
docstring inherited

## HammerAxes.HammerTransform {doc}
The base Hammer transform.

## HammerAxes.HammerTransform.transform_non_affine#assign:longitude {lead}
docstring inherited

## HammerAxes.HammerTransform.transform_non_affine#assign:half_long {lead}
Pre-compute some values

## HammerAxes.HammerTransform.inverted#return {lead}
docstring inherited

## HammerAxes.InvertedHammerTransform.transform_non_affine#assign:x, y {lead}
docstring inherited

## HammerAxes.InvertedHammerTransform.inverted#return {lead}
docstring inherited

## MollweideAxes.MollweideTransform {doc}
The base Mollweide transform.

## MollweideAxes.MollweideTransform.transform_non_affine.d {lead}
docstring inherited

## MollweideAxes.MollweideTransform.transform_non_affine#assign:ihigh {trail}
within 5 degrees of the poles

## MollweideAxes.MollweideTransform.transform_non_affine#if:ilow.any() {trail}
Newton-Raphson iteration

## MollweideAxes.MollweideTransform.transform_non_affine#if:ihigh.any() {trail}
Taylor series-based approx. solution

## MollweideAxes.MollweideTransform.inverted#return {lead}
docstring inherited

## MollweideAxes.InvertedMollweideTransform.transform_non_affine#assign:x {lead}
docstring inherited

## MollweideAxes.InvertedMollweideTransform.transform_non_affine#assign:theta {lead}
from Equations (7, 8) of
http://mathworld.wolfram.com/MollweideProjection.html

## MollweideAxes.InvertedMollweideTransform.inverted#return {lead}
docstring inherited

## LambertAxes.LambertTransform {doc}
The base Lambert transform.

## LambertAxes.LambertTransform.__init__ {doc}

            Create a new Lambert transform.  Resolution is the number of steps
            to interpolate between each input line segment to approximate its
            path in curved Lambert space.
            

## LambertAxes.LambertTransform.transform_non_affine#assign:longitude {lead}
docstring inherited

## LambertAxes.LambertTransform.transform_non_affine#assign:inner_k {lead}
Prevent divide-by-zero problems

## LambertAxes.LambertTransform.inverted#return {lead}
docstring inherited

## LambertAxes.InvertedLambertTransform.transform_non_affine#assign:x {lead}
docstring inherited

## LambertAxes.InvertedLambertTransform.inverted#return {lead}
docstring inherited
