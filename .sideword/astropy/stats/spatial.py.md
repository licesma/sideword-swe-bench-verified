---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module implements functions and classes for spatial statistics.


## RipleysKEstimator.poisson {doc}

        Evaluates the Ripley K function for the homongeneous Poisson process,
        also known as Complete State of Randomness (CSR).

        Parameters
        ----------
        radii : 1D array
            Set of distances in which Ripley's K function will be evaluated.

        Returns
        -------
        output : 1D array
            Ripley's K function evaluated at ``radii``.
        

## RipleysKEstimator.Lfunction {doc}

        Evaluates the L function at ``radii``. For parameter description
        see ``evaluate`` method.
        

## RipleysKEstimator.Hfunction {doc}

        Evaluates the H function at ``radii``. For parameter description
        see ``evaluate`` method.
        

## RipleysKEstimator.evaluate {doc}

        Evaluates the Ripley K estimator for a given set of values ``radii``.

        Parameters
        ----------
        data : 2D array
            Set of observed points in as a n by 2 array which will be used to
            estimate Ripley's K function.
        radii : 1D array
            Set of distances in which Ripley's K estimator will be evaluated.
            Usually, it's common to consider max(radii) < (area/2)**0.5.
        mode : str
            Keyword which indicates the method for edge effects correction.
            Available methods are 'none', 'translation', 'ohser', 'var-width',
            and 'ripley'.

            * 'none'
                this method does not take into account any edge effects
                whatsoever.
            * 'translation'
                computes the intersection of rectangular areas centered at
                the given points provided the upper bounds of the
                dimensions of the rectangular area of study. It assumes that
                all the points lie in a bounded rectangular region satisfying
                x_min < x_i < x_max; y_min < y_i < y_max. A detailed
                description of this method can be found on ref [4].
            * 'ohser'
                this method uses the isotropized set covariance function of
                the window of study as a weigth to correct for
                edge-effects. A detailed description of this method can be
                found on ref [4].
            * 'var-width'
                this method considers the distance of each observed point to
                the nearest boundary of the study window as a factor to
                account for edge-effects. See [3] for a brief description of
                this method.
            * 'ripley'
                this method is known as Ripley's edge-corrected estimator.
                The weight for edge-correction is a function of the
                proportions of circumferences centered at each data point
                which crosses another data point of interest. See [3] for
                a detailed description of this method.

        Returns
        -------
        ripley : 1D array
            Ripley's K function estimator evaluated at ``radii``.
        

## RipleysKEstimator.evaluate#if:mode == 'none'/elif:mode == 'translation' {lead}
eq. 15.11 Stoyan book page 283

## RipleysKEstimator.evaluate#if:mode == 'none'/elif:mode == 'ohser' {lead}
Stoyan book page 123 and eq 15.13

## RipleysKEstimator.evaluate#if:mode == 'none'/elif:mode == 'var-width' {lead}
Cressie book eq 8.2.20 page 616

## RipleysKEstimator.evaluate#if:mode == 'none'/elif:mode == 'ripley' {lead}
Cressie book eq 8.4.22 page 640
