---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Bayesian Blocks for Time Series Analysis.

Bayesian Blocks for Time Series Analysis
========================================

Dynamic programming algorithm for solving a piecewise-constant model for
various datasets. This is based on the algorithm presented in Scargle
et al 2013 [1]_. This code was ported from the astroML project [2]_.

Applications include:

- finding an optimal histogram with adaptive bin widths
- finding optimal segmentation of time series data
- detecting inflection points in the rate of event data

The primary interface to these routines is the :func:`bayesian_blocks`
function. This module provides fitness functions suitable for three types
of data:

- Irregularly-spaced event data via the :class:`Events` class
- Regularly-spaced event data via the :class:`RegularEvents` class
- Irregularly-spaced point measurements via the :class:`PointMeasures` class

For more fine-tuned control over the fitness functions used, it is possible
to define custom :class:`FitnessFunc` classes directly and use them with
the :func:`bayesian_blocks` routine.

One common application of the Bayesian Blocks algorithm is the determination
of optimal adaptive-width histogram bins. This uses the same fitness function
as for irregularly-spaced time series events. The easiest interface for
creating Bayesian Blocks histograms is the :func:`astropy.stats.histogram`
function.

References
----------
.. [1] https://ui.adsabs.harvard.edu/abs/2013ApJ...764..167S
.. [2] https://www.astroml.org/ https://github.com//astroML/astroML/
.. [3] Bellman, R.E., Dreyfus, S.E., 1962. Applied Dynamic
   Programming. Princeton University Press, Princeton.
   https://press.princeton.edu/books/hardcover/9780691651873/applied-dynamic-programming
.. [4] Bellman, R., Roth, R., 1969. Curve fitting by segmented
   straight lines. J. Amer. Statist. Assoc. 64, 1079–1084.
   https://www.tandfonline.com/doi/abs/10.1080/01621459.1969.10501038


## __all__ {lead}
TODO: implement other fitness functions from appendix C of Scargle 2013

## FitnessFunc {doc}
Base class for bayesian blocks fitness functions.

    Derived classes should overload the following method:

    ``fitness(self, **kwargs)``:
      Compute the fitness given a set of named arguments.
      Arguments accepted by fitness must be among ``[T_k, N_k, a_k, b_k, c_k]``
      (See [1]_ for details on the meaning of these parameters).

    Additionally, other methods may be overloaded as well:

    ``__init__(self, **kwargs)``:
      Initialize the fitness function with any parameters beyond the normal
      ``p0`` and ``gamma``.

    ``validate_input(self, t, x, sigma)``:
      Enable specific checks of the input data (``t``, ``x``, ``sigma``)
      to be performed prior to the fit.

    ``compute_ncp_prior(self, N)``: If ``ncp_prior`` is not defined explicitly,
      this function is called in order to define it before fitting. This may be
      calculated from ``gamma``, ``p0``, or whatever method you choose.

    ``p0_prior(self, N)``:
      Specify the form of the prior given the false-alarm probability ``p0``
      (See [1]_ for details).

    For examples of implemented fitness functions, see :class:`Events`,
    :class:`RegularEvents`, and :class:`PointMeasures`.

    References
    ----------
    .. [1] Scargle, J et al. (2013)
       https://ui.adsabs.harvard.edu/abs/2013ApJ...764..167S
    

## FitnessFunc.validate_input {doc}
Validate inputs to the model.

        Parameters
        ----------
        t : array-like
            times of observations
        x : array-like, optional
            values observed at each time
        sigma : float or array-like, optional
            errors in values x

        Returns
        -------
        t, x, sigma : array-like, float or None
            validated and perhaps modified versions of inputs
        

## FitnessFunc.validate_input#assign:t~1 {lead}
validate array input

## FitnessFunc.validate_input#assign:t~2 {lead}
find unique values of t

## FitnessFunc.validate_input#if:x is None {lead}
if x is not specified, x will be counts at each time

## FitnessFunc.validate_input#if:x is None/else {lead}
if x is specified, then we need to simultaneously sort t and x

## FitnessFunc.validate_input#if:x is None/else/assign:x~1 {lead}
TODO: allow broadcasted x?

## FitnessFunc.validate_input#if:sigma is None {lead}
verify the given sigma value

## FitnessFunc.p0_prior {doc}
Empirical prior, parametrized by the false alarm probability ``p0``.

        See eq. 21 in Scargle (2013).

        Note that there was an error in this equation in the original Scargle
        paper (the "log" was missing). The following corrected form is taken
        from https://arxiv.org/abs/1304.2818
        

## FitnessFunc._fitness_args#decorator:property {lead}
the fitness_args property will return the list of arguments accepted by
the method fitness().  This allows more efficient computation below.

## FitnessFunc.compute_ncp_prior {doc}

        If ``ncp_prior`` is not explicitly defined, compute it from ``gamma``
        or ``p0``.
        

## FitnessFunc.fit {doc}
Fit the Bayesian Blocks model given the specified fitness function.

        Parameters
        ----------
        t : array-like
            data times (one dimensional, length N)
        x : array-like, optional
            data values
        sigma : array-like or float, optional
            data errors

        Returns
        -------
        edges : ndarray
            array containing the (M+1) edges defining the M optimal bins
        

## FitnessFunc.fit#if:"a_k" in self._fitness_args {lead}
compute values needed for computation, below

## FitnessFunc.fit#assign:edges {lead}
create length-(N + 1) array of cell edges

## FitnessFunc.fit#assign:N {lead}
arrays to store the best configuration

## FitnessFunc.fit#if:self.ncp_prior is None {lead}
Compute ncp_prior if not defined

## FitnessFunc.fit#for:R in range(N) {lead}
----------------------------------------------------------------
Start with first data cell; add one cell at each iteration
----------------------------------------------------------------

## FitnessFunc.fit#for:R in range(N)/assign:kwds {lead}
Compute fit_vec : fitness of putative last block (end at R)

## FitnessFunc.fit#for:R in range(N)/if:"T_k" in self._fitness_args {lead}
T_k: width/duration of each block

## FitnessFunc.fit#for:R in range(N)/if:"N_k" in self._fitness_args {lead}
N_k: number of elements in each block

## FitnessFunc.fit#for:R in range(N)/if:"a_k" in self._fitness_args {lead}
a_k: eq. 31

## FitnessFunc.fit#for:R in range(N)/if:"b_k" in self._fitness_args {lead}
b_k: eq. 32

## FitnessFunc.fit#for:R in range(N)/if:"c_k" in self._fitness_args {lead}
c_k: eq. 33

## FitnessFunc.fit#for:R in range(N)/assign:fit_vec {lead}
evaluate fitness function

## FitnessFunc.fit#assign:change_points~1 {lead}
----------------------------------------------------------------
Now find changepoints by iteratively peeling off the last block
----------------------------------------------------------------

## Events {doc}
Bayesian blocks fitness for binned or unbinned events.

    Parameters
    ----------
    p0 : float, optional
        False alarm probability, used to compute the prior on
        :math:`N_{\rm blocks}` (see eq. 21 of Scargle 2013). For the Events
        type data, ``p0`` does not seem to be an accurate representation of the
        actual false alarm probability. If you are using this fitness function
        for a triggering type condition, it is recommended that you run
        statistical trials on signal-free noise to determine an appropriate
        value of ``gamma`` or ``ncp_prior`` to use for a desired false alarm
        rate.
    gamma : float, optional
        If specified, then use this gamma to compute the general prior form,
        :math:`p \sim {\tt gamma}^{N_{\rm blocks}}`.  If gamma is specified, p0
        is ignored.
    ncp_prior : float, optional
        If specified, use the value of ``ncp_prior`` to compute the prior as
        above, using the definition :math:`{\tt ncp\_prior} = -\ln({\tt
        gamma})`.
        If ``ncp_prior`` is specified, ``gamma`` and ``p0`` is ignored.
    

## Events.fitness#return {lead}
eq. 19 from Scargle 2013

## RegularEvents {doc}
Bayesian blocks fitness for regular events.

    This is for data which has a fundamental "tick" length, so that all
    measured values are multiples of this tick length.  In each tick, there
    are either zero or one counts.

    Parameters
    ----------
    dt : float
        tick rate for data
    p0 : float, optional
        False alarm probability, used to compute the prior on :math:`N_{\rm
        blocks}` (see eq. 21 of Scargle 2013). If gamma is specified, p0 is
        ignored.
    ncp_prior : float, optional
        If specified, use the value of ``ncp_prior`` to compute the prior as
        above, using the definition :math:`{\tt ncp\_prior} = -\ln({\tt
        gamma})`.  If ``ncp_prior`` is specified, ``gamma`` and ``p0`` are
        ignored.
    

## RegularEvents.fitness#assign:M_k {lead}
Eq. C23 of Scargle 2013

## PointMeasures {doc}
Bayesian blocks fitness for point measures.

    Parameters
    ----------
    p0 : float, optional
        False alarm probability, used to compute the prior on :math:`N_{\rm
        blocks}` (see eq. 21 of Scargle 2013). If gamma is specified, p0 is
        ignored.
    ncp_prior : float, optional
        If specified, use the value of ``ncp_prior`` to compute the prior as
        above, using the definition :math:`{\tt ncp\_prior} = -\ln({\tt
        gamma})`.  If ``ncp_prior`` is specified, ``gamma`` and ``p0`` are
        ignored.
    

## PointMeasures.fitness#return {lead}
eq. 41 from Scargle 2013
