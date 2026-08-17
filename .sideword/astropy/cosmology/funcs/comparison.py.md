---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Comparison functions for `astropy.cosmology.Cosmology`.

This module is **NOT** public API. To use these functions, import them from
the top-level namespace -- :mod:`astropy.cosmology`.
This module will be moved.


## __all__ {trail}
Nothing is scoped here

## _FormatType {lead}
\#############################################################################
PARAMETERS

## _COSMO_AOK#item:None {post}
The numpy bool also catches real bool for ops "==" and "in"

## _CosmologyWrapper {lead}
\#############################################################################
UTILITIES

## _CosmologyWrapper {doc}

    A private wrapper class to hide things from :mod:`numpy`.
    This should never be exposed to the user.
    

## _CosmologyWrapper.__slots__#item:"wrapped" {post}
Use less memory and speed up initialization.

## _wrap_to_ufunc {lead}
TODO! when py3.9+ use @functools.partial(np.frompyfunc, nin=2, nout=1)
TODO! https://github.com/numpy/numpy/issues/9477 segfaults on astropy.row
and np.vectorize can't coerce table to dtypes

## _parse_format {doc}
Parse Cosmology-like input into Cosmologies, given a format hint.

    Parameters
    ----------
    cosmo : |Cosmology|-like, positional-only
        |Cosmology| to parse.
    format : bool or None or str, positional-only
        Whether to allow, before equivalence is checked, the object to be
        converted to a |Cosmology|. This allows, e.g. a |Table| to be equivalent
        to a |Cosmology|. `False` (default) will not allow conversion. `True` or
        `None` will, and will use the auto-identification to try to infer the
        correct format. A `str` is assumed to be the correct format to use when
        converting.

    Returns
    -------
    |Cosmology| or generator thereof

    Raises
    ------
    TypeError
        If ``cosmo`` is not a |Cosmology| and ``format`` equals `False`.
    TypeError
        If ``cosmo`` is a |Cosmology| and ``format`` is not `None` or equal to
        `True`.
    

## _parse_format#if:isinstance(cosmo, _CosmologyWrapper) {lead}
Deal with private wrapper

## _parse_format#if:isinstance(cosmo, Cosmology) {lead}
Shortcut if already a cosmology

## _parse_format#if:isinstance(cosmo, Cosmology)/elif:format == False_ {lead}
Convert, if allowed.

## _parse_format#if:isinstance(cosmo, Cosmology)/elif:format == False_ {trail}
catches False and False_

## _parse_format#if:isinstance(cosmo, Cosmology)/else/assign:format {trail}
str->str, None/True/True_->None

## _parse_format#if:isinstance(cosmo, Cosmology)/else/assign:out/arg:cosmo {trail}
this can error!

## _parse_formats {doc}
Parse Cosmology-like to |Cosmology|, using provided formats.

    ``format`` is broadcast to match the shape of the cosmology arguments. Note
    that the cosmology arguments are not broadcast against ``format``, so it
    cannot determine the output shape.

    Parameters
    ----------
    *cosmos : |Cosmology|-like
        The objects to compare. Must be convertible to |Cosmology|, as specified
        by the corresponding ``format``.

    format : bool or None or str or array-like thereof, positional-only
        Whether to allow, before equivalence is checked, the object to be
        converted to a |Cosmology|. This allows, e.g. a |Table| to be equivalent
        to a |Cosmology|. `False` (default) will not allow conversion. `True` or
        `None` will, and will use the auto-identification to try to infer the
        correct format. A `str` is assumed to be the correct format to use when
        converting. Note ``format`` is broadcast as an object array to match the
        shape of ``cosmos`` so ``format`` cannot determine the output shape.

    Raises
    ------
    TypeError
        If any in ``cosmos`` is not a |Cosmology| and the corresponding
        ``format`` equals `False`.
    

## _parse_formats#assign:formats/arg:np.array(format, dtype=object)/arg:format {post}
parse each cosmo & format

## _parse_formats#assign:towrap {lead}
Have to deal with things that do not broadcast well.
astropy.row cannot be used in an array, even if dtype=object
and will raise a segfault when used in a ufunc.

## _comparison_decorator {doc}
Decorator to make wrapper function that parses |Cosmology|-like inputs.

    Parameters
    ----------
    pyfunc : Python function object
        An arbitrary Python function.

    Returns
    -------
    callable[..., Any]
        Wrapped `pyfunc`, as described above.

    Notes
    -----
    All decorated functions should add the following to 'Parameters'.

    format : bool or None or str or array-like thereof, optional keyword-only
        Whether to allow the arguments to be converted to a |Cosmology|. This
        allows, e.g. a |Table| to be given instead a |Cosmology|. `False`
        (default) will not allow conversion. `True` or `None` will, and will use
        the auto-identification to try to infer the correct format. A `str` is
        assumed to be the correct format to use when converting. Note ``format``
        is broadcast as an object array to match the shape of ``cosmos`` so
        ``format`` cannot determine the output shape.
    

## _comparison_decorator.wrapper#decorator:functools.wraps {lead}
Make wrapper function that parses cosmology-like inputs

## _comparison_decorator.wrapper#assign:cosmos {lead}
Parse cosmologies to format. Only do specified number.

## _comparison_decorator.wrapper#assign:result {lead}
Evaluate pyfunc, erroring if didn't match specified number.

## _comparison_decorator.wrapper#return {lead}
Return, casting to correct type casting is possible.

## cosmology_equal#decorator:_comparison_decorator {lead}
\#############################################################################
COMPARISON FUNCTIONS

## cosmology_equal#if:not allow_equivalent {lead}
Check parameter equality

## cosmology_equal#if:not allow_equivalent/else/assign:eq~1 {lead}
Check parameter equivalence
The options are: 1) same class & parameters; 2) same class, different
parameters; 3) different classes, equivalent parameters; 4) different
classes, different parameters. (1) & (3) => True, (2) & (4) => False.

## cosmology_equal#if:not allow_equivalent/else/if:eq is NotImplemented/assign:eq/arg:cosmo1 {trail}
that failed, try from 'other'

## cosmology_equal#return {lead}
TODO! include equality check of metadata

## _cosmology_not_equal {doc}
Return element-wise cosmology non-equality check.

    .. note::

        Cosmologies are currently scalar in their parameters.

    Parameters
    ----------
    cosmo1, cosmo2 : |Cosmology|-like
        The objects to compare. Must be convertible to |Cosmology|, as specified
        by ``format``.

    out : ndarray, None, optional
        A location into which the result is stored. If provided, it must have a
        shape that the inputs broadcast to. If not provided or None, a
        freshly-allocated array is returned.

    format : bool or None or str or tuple thereof, optional keyword-only
        Whether to allow the arguments to be converted to a |Cosmology|. This
        allows, e.g. a |Table| to be given instead a Cosmology. `False`
        (default) will not allow conversion. `True` or `None` will, and will use
        the auto-identification to try to infer the correct format. A `str` is
        assumed to be the correct format to use when converting. ``format`` is
        broadcast to match the shape of the cosmology arguments. Note that the
        cosmology arguments are not broadcast against ``format``, so it cannot
        determine the output shape.

    allow_equivalent : bool, optional keyword-only
        Whether to allow cosmologies to be equal even if not of the same class.
        For example, an instance of |LambdaCDM| might have :math:`\Omega_0=1`
        and :math:`\Omega_k=0` and therefore be flat, like |FlatLambdaCDM|.

    See Also
    --------
    astropy.cosmology.cosmology_equal
        Element-wise equality check, with argument conversion to Cosmology.
    

## _cosmology_not_equal#assign:neq {post}
TODO! it might eventually be worth the speed boost to implement some of
      the internals of cosmology_equal here, but for now it's a hassle.
