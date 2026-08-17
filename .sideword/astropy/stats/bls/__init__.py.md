---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:warnings {lead}
The BoxLeastSquares periodogram functionality has been moved to
astropy.timeseries.periodograms.bls. The purpose of this file is to provide backward-
compatibility during a transition phase. We can't emit a deprecation warning
simply on import of this module, since the classes are imported into the
top-level astropy.stats, so instead we wrap the main class and emit a
warning during initialization.

## BoxLeastSquares {doc}

    Compute the box least squares periodogram.

    This class has been deprecated and will be removed in a future version.
    Use `astropy.timeseries.BoxLeastSquares` instead.
    

## BoxLeastSquaresResults {doc}

    The results of a BoxLeastSquares search.

    This class has been deprecated and will be removed in a future version.
    Use `astropy.timeseries.BoxLeastSquaresResults` instead.
    
