---
style: plain
---

## <module> {doc}

Provides classes of simple units that will be used with AxesDivider
class (or others) to determine the size of each axes. The unit
classes define `get_size` method that returns a tuple of two floats,
meaning relative and absolute sizes, respectively.

Note that this class is nothing more than a simple tuple of two
floats. Take a look at the Divider class to see how these two
values are used.


## _Base {doc}
Base class

## _Base.__rmul__#call:float/arg:other {trail}
just to check if number if given

## Fixed {doc}

    Simple fixed size with absolute part = *fixed_size* and relative part = 0.
    

## Scaled {doc}

    Simple scaled(?) size with absolute part = 0 and
    relative part = *scalable_size*.
    

## _get_axes_aspect#if:aspect in ('normal', 'auto') {lead}
when aspec is "auto", consider it as 1.

## AxesX {doc}

    Scaled size whose relative part corresponds to the data width
    of the *axes* multiplied by the *aspect*.
    

## AxesY {doc}

    Scaled size whose relative part corresponds to the data height
    of the *axes* multiplied by the *aspect*.
    

## MaxExtent {doc}

    Size whose absolute part is the largest width (or height) of
    the given *artist_list*.
    

## MaxWidth {doc}

    Size whose absolute part is the largest width of
    the given *artist_list*.
    

## MaxHeight {doc}

    Size whose absolute part is the largest height of
    the given *artist_list*.
    

## Padded {doc}

    Return a instance where the absolute part of *size* is
    increase by the amount of *pad*.
    
