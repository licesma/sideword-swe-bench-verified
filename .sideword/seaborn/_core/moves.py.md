---
style: numpy
---

## Move {doc}
Base class for objects that apply simple positional transforms.

## Jitter {doc}

    Random displacement along one or both axes to reduce overplotting.

    Parameters
    ----------
    width : float
        Magnitude of jitter, relative to mark width, along the orientation axis.
        If not provided, the default value will be 0 when `x` or `y` are set, otherwise
        there will be a small amount of jitter applied by default.
    x : float
        Magnitude of jitter, in data units, along the x axis.
    y : float
        Magnitude of jitter, in data units, along the y axis.

    Examples
    --------
    .. include:: ../docstrings/objects.Jitter.rst

    

## Dodge {doc}

    Displacement and narrowing of overlapping marks along orientation axis.
    

## Dodge.empty {trail}
Options: keep, drop, fill

## Dodge.by {lead}
TODO accept just a str here?
TODO should this always be present?
TODO should the default be an "all" singleton?

## Dodge.__call__.scale_widths#assign:empty {lead}
TODO what value to fill missing widths??? Hard problem...
TODO short circuit this if outer widths has no variance?

## Stack {doc}

    Displacement of overlapping bar or area marks along the value axis.
    

## Stack#decorator:dataclass {post}
TODO center? (or should this be a different move, eg. Stream())

## Stack._stack#if:df["baseline"].nunique() > 1 {lead}
TODO should stack do something with ymin/ymax style marks?
Should there be an upstream conversion to baseline/height parameterization?

## Stack.__call__#assign:groupers {lead}
TODO where to ensure that other semantic variables are sorted properly?
TODO why are we not using the passed in groupby here?

## Shift {doc}

    Displacement of all marks with the same magnitude / direction.
    

## Norm {doc}

    Divisive scaling on the value axis after aggregating within groups.
    

## <module> {post}
TODO
@dataclass
class Ridge(Move):
    ...
