---
style: plain
---

## MarkerStyle {doc}

    Allow MarkerStyle to accept a MarkerStyle object as parameter.

    Supports matplotlib < 3.3.0
    https://github.com/matplotlib/matplotlib/pull/16692

    

## norm_from_scale {doc}
Produce a Normalize object given a Scale and min/max domain limits.

## norm_from_scale#if:isinstance(norm, mpl.colors.Normalize) {lead}
This is an internal maplotlib function that simplifies things to access
It is likely to become part of the matplotlib API at some point:
https://github.com/matplotlib/matplotlib/issues/20329

## norm_from_scale#if:norm is None/else/assign:vmin, vmax {trail}
TODO more helpful error if this fails?

## norm_from_scale.ScaledNorm.__call__#assign:value, is_scalar {lead}
From github.com/matplotlib/matplotlib/blob/v3.4.2/lib/matplotlib/colors.py
See github.com/matplotlib/matplotlib/tree/v3.4.2/LICENSE

## norm_from_scale.ScaledNorm.__call__#assign:t_value~1 {lead}
***** Seaborn changes start ****

## norm_from_scale.ScaledNorm.__call__#if:not np.isfinite([t_vmin, t_vmax]).all() {lead}
***** Seaborn changes end *****

## scale_factory {doc}

    Backwards compatability for creation of independent scales.

    Matplotlib scales require an Axis object for instantiation on < 3.4.
    But the axis is not used, aside from extraction of the axis_name in LogScale.

    

## scale_factory#if:modify_transform/if:kwargs.get("nonpositive") == "mask"/assign:transform._clip {lead}
Setting a private attribute, but we only get here
on an old matplotlib, so this won't break going forwards

## set_scale_obj {doc}
Handle backwards compatability with setting matplotlib scale.

## set_scale_obj#if:Version(mpl.__version__) < Version("3.4")/if:scale.name is None {lead}
The ability to pass a BaseScale instance to Axes.set_{}scale was added
to matplotlib in version 3.4.0: GH: matplotlib/matplotlib/pull/19089
Workaround: use the scale name, which is restrictive only if the user
wants to define a custom scale; they'll need to update the registry too.

## set_scale_obj#if:Version(mpl.__version__) < Version("3.4")/if:scale.name is None/return {lead}
Hack to support our custom Formatter-less CatScale

## get_colormap {doc}
Handle changes to matplotlib colormap interface in 3.6.

## register_colormap {doc}
Handle changes to matplotlib colormap interface in 3.6.

## set_layout_engine {doc}
Handle changes to auto layout engine interface in 3.6

## share_axis {doc}
Handle changes to post-hoc axis sharing.
