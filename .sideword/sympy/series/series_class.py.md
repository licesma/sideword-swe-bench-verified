---
style: plain
---

## <module> {doc}

Contains the base class for series
Made using sequences in mind


## SeriesBase {doc}
Base Class for series

## SeriesBase.interval {doc}
The interval on which the series is defined

## SeriesBase.start {doc}
The starting point of the series. This point is included

## SeriesBase.stop {doc}
The ending point of the series. This point is included

## SeriesBase.length {doc}
Length of the series expansion

## SeriesBase.variables {doc}
Returns a tuple of variables that are bounded

## SeriesBase.free_symbols {doc}

        This method returns the symbols in the object, excluding those
        that take on a specific value (i.e. the dummy symbols).
        

## SeriesBase.term {doc}
Term at point pt of a series

## SeriesBase._ith_point {doc}

        Returns the i'th point of a series
        If start point is negative infinity, point is returned from the end.
        Assumes the first point to be indexed zero.

        Examples
        ========

        TODO
        
