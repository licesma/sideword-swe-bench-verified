---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:warnings {lead}
The LombScargle periodogram functionality has been moved to
astropy.timeseries.periodograms.bls. The purpose of this file is to provide backward-
compatibility during a transition phase. We can't emit a deprecation warning
simply on import of this module, since the classes are imported into the
top-level astropy.stats, so instead we wrap the main class and emit a
warning during initialization.

## LombScargle {doc}

    Compute the Lomb-Scargle Periodogram.

    This class has been deprecated and will be removed in a future version.
    Use `astropy.timeseries.LombScargle` instead.
    
