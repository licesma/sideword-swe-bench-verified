---
style: numpy
---

## Mappable.__init__ {doc}

        Property that can be mapped from data or set directly, with flexible defaults.

        Parameters
        ----------
        val : Any
            Use this value as the default.
        depend : str
            Use the value of this feature as the default.
        rc : str
            Use the value of this rcParam as the default.
        auto : bool
            The default value will depend on other parameters at compile time.
        grouping : bool
            If True, use the mapped variable to define groups.

        

## Mappable.__repr__ {doc}
Nice formatting for when object appears in Mark init signature.

## Mappable.depend {doc}
Return the name of the feature to source a default value from.

## Mappable.default {doc}
Get the default value for this feature, or access the relevant rcParam.

## MappableBool {lead}
TODO where is the right place to put this kind of type aliasing?

## Mark {doc}
Base class for objects that visually represent data.

## Mark._grouping_props#return {lead}
TODO does it make sense to have variation within a Mark's
properties about whether they are grouping?

## Mark._resolve {lead}
TODO make this method private? Would extender every need to call directly?

## Mark._resolve {doc}
Obtain default, specified, or mapped value for a named feature.

        Parameters
        ----------
        data : DataFrame or dict with scalar values
            Container with data values for features that will be semantically mapped.
        name : string
            Identity of the feature / semantic.
        scales: dict
            Mapping from variable to corresponding scale object.

        Returns
        -------
        value or array of values
            Outer return type depends on whether `data` is a dict (implying that
            we want a single value) or DataFrame (implying that we want an array
            of values with matching length).

        

## Mark._resolve#if:name == "width" {lead}
Special case width because it needs to be resolved and added to the dataframe
during layer prep (so the Move operations use it properly).
TODO how does width *scaling* work, e.g. for violin width by count?

## Mark._resolve#if:name in data/if:scales is None or name not in scales/assign:feature {lead}
TODO Might this obviate the identity scale? Just don't add a scale?

## Mark._resolve#if:feature.depend is not None/return {lead}
TODO add source_func or similar to transform the source value?
e.g. set linewidth as a proportion of pointsize?

## Mark._infer_orient {trail}
TODO type scales

## Mark._infer_orient#assign:x {lead~1}
TODO The original version of this (in seaborn._oldcore) did more checking.
Paring that down here for the prototype to see what restrictions make sense.

## Mark._infer_orient#assign:x {lead~2}
TODO rethink this to map from scale type to "DV priority" and use that?
e.g. Nominal > Discrete > Continuous

## Mark._plot {doc}
Main interface for creating a plot.

## resolve_color {doc}

    Obtain a default, specified, or mapped value for a color feature.

    This method exists separately to support the relationship between a
    color and its corresponding alpha. We want to respect alpha values that
    are passed in specified (or mapped) color values but also make use of a
    separate `alpha` variable, which can be mapped. This approach may also
    be extended to support mapping of specific color channels (i.e.
    luminance, chroma) in the future.

    Parameters
    ----------
    mark :
        Mark with the color property.
    data :
        Container with data values for features that will be semantically mapped.
    prefix :
        Support "color", "fillcolor", etc.

    

## resolve_color.visible {doc}
Detect "invisible" colors to set alpha appropriately.

## resolve_color.visible#return {lead}
TODO First clause only needed to handle non-rgba arrays,
which we are trying to handle upstream

## resolve_color#if:np.ndim(color) < 2 and all(isinstance(x, float) for x in color) {lead}
Second check here catches vectors of strings with identity scale
It could probably be handled better upstream. This is a tricky problem

## resolve_color#if:np.ndim(color) < 2 and all(isinstance(x, float) for x in color)/else {post}
TODO should we be implementing fill here too?
(i.e. set fillalpha to 0 when fill=False)
