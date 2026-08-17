---
style: plain
---

## <module> {doc}

=====================================================
:mod:`mpl_toolkits.axisartist.floating_axes` features
=====================================================

Demonstration of features of the :mod:`.floating_axes` module:

* Using `~.axes.Axes.scatter` and `~.axes.Axes.bar` with changing the shape of
  the plot.
* Using `~.floating_axes.GridHelperCurveLinear` to rotate the plot and set the
  plot boundary.
* Using `~.floating_axes.FloatingSubplot` to create a subplot using the return
  value from `~.floating_axes.GridHelperCurveLinear`.
* Making a sector plot by adding more features to
  `~.floating_axes.GridHelperCurveLinear`.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## setup_axes1 {doc}

    A simple one.
    

## setup_axes2 {doc}

    With custom locator and formatter.
    Note that the extreme values are swapped.
    

## setup_axes2#assign:aux_ax {lead}
create a parasite axes whose transData in RA, cz

## setup_axes2#assign:aux_ax.patch {trail}
for aux_ax to have a clip path as in ax

## setup_axes2#assign:ax1.patch.zorder {trail}
but this has a side effect that the patch is

## setup_axes2#assign:ax1.patch.zorder {post}
drawn twice, and possibly over some other
artists. So, we decrease the zorder a bit to
prevent this.

## setup_axes3 {doc}

    Sometimes, things like axis_direction need to be adjusted.
    

## setup_axes3#assign:tr_rotate {lead}
rotate a bit for better orientation

## setup_axes3#assign:tr_scale {lead}
scale degree to radians

## setup_axes3#assign:ra0, ra1 {lead}
Specify theta limits in degrees

## setup_axes3#assign:cz0, cz1 {lead}
Specify radial limits

## setup_axes3#call:ax1.axis["left"].set_axis_direction {lead}
adjust axis

## setup_axes3#assign:aux_ax {lead}
create a parasite axes whose transData in RA, cz

## setup_axes3#assign:aux_ax.patch {trail}
for aux_ax to have a clip path as in ax

## setup_axes3#assign:ax1.patch.zorder {trail}
but this has a side effect that the patch is

## setup_axes3#assign:ax1.patch.zorder {post}
drawn twice, and possibly over some other
artists. So, we decrease the zorder a bit to
prevent this.

## fig {lead}
\#########################################################

## <module>#assign:theta~2 {trail}
in degrees
