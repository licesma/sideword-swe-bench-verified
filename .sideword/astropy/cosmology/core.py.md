---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## __all__ {lead~1}
Originally authored by Andrew Becker (becker@astro.washington.edu),
and modified by Neil Crighton (neilcrighton@gmail.com), Roban Kramer
(robanhk@gmail.com), and Nathaniel Starkman (n.starkman@mail.utoronto.ca).

## __all__ {lead~2}
Many of these adapted from Hogg 1999, astro-ph/9905116
and Linder 2003, PRL 90, 91301

## __doctest_requires__ {trail}
needed until __getattr__ removed

## _COSMOLOGY_CLASSES {lead~1}
\#############################################################################
Parameters

## _COSMOLOGY_CLASSES {lead~2}
registry of cosmology classes with {key=name : value=class}

## _CosmoT {lead}
typing

## CosmologyError {lead}
\#############################################################################

## Cosmology {doc}
Base-class for all Cosmologies.

    Parameters
    ----------
    *args
        Arguments into the cosmology; used by subclasses, not this base class.
    name : str or None (optional, keyword-only)
        The name of the cosmology.
    meta : dict or None (optional, keyword-only)
        Metadata for the cosmology, e.g., a reference.
    **kwargs
        Arguments into the cosmology; used by subclasses, not this base class.

    Notes
    -----
    Class instances are static -- you cannot (and should not) change the values
    of the parameters.  That is, all of the above attributes (except meta) are
    read only.

    For details on how to create performant custom subclasses, see the
    documentation on :ref:`astropy-cosmology-fast-integrals`.
    

## Cosmology.from_format {lead}
Unified I/O object interchange methods

## Cosmology.read {lead}
Unified I/O read and write methods

## Cosmology.__parameters__ {lead}
Parameters

## Cosmology.__init_subclass__ {lead}
---------------------------------------------------------------

## Cosmology.__init_subclass__#assign:parameters~1 {lead~1}
-------------------
Parameters

## Cosmology.__init_subclass__#assign:parameters~1 {lead~2}
Get parameters that are still Parameters, either in this class or above.

## Cosmology.__init_subclass__#for:n, v in cls.__dict__.items() {lead}
Add new parameter definitions

## Cosmology.__init_subclass__#assign:ordered {lead}
reorder to match signature

## Cosmology.__init_subclass__#assign:parameters~2 {trail}
place "unordered" at the end

## Cosmology.__init_subclass__#assign:_COSMOLOGY_CLASSES[cls.__qualname__] {lead}
-------------------
register as a Cosmology subclass

## Cosmology._init_signature {doc}
Initialization signature (without 'self').

## Cosmology._init_signature#assign:sig~1 {lead}
get signature, dropping "self" by taking arguments [1:]

## Cosmology.__init__ {lead}
---------------------------------------------------------------

## Cosmology.name {doc}
The name of the Cosmology instance.

## Cosmology.is_flat {doc}

        Return bool; `True` if the cosmology is flat.
        This is abstract and must be defined in subclasses.
        

## Cosmology.clone#if:meta is None and not kwargs {lead}
Quick return check, taking advantage of the Cosmology immutability.

## Cosmology.clone#assign:_modname {lead}
There are changed parameter or metadata values.
The name needs to be changed accordingly, if it wasn't already.

## Cosmology.clone#assign:meta {lead}
mix new meta into existing, preferring the former.

## Cosmology.clone#assign:new_init {lead}
Mix kwargs into initial arguments, preferring the former.

## Cosmology.clone#assign:ba {lead}
Create BoundArgument to handle args versus kwargs.
This also handles all errors from mismatched arguments

## Cosmology.clone#assign:cloned {lead}
Instantiate, respecting args vs kwargs

## Cosmology.clone#if:(cloned.name == _modname) and not meta and cloned.is_equivalent(self) {lead}
Check if nothing has changed.
TODO! or should return self?

## Cosmology._init_arguments#assign:kw {lead}
parameters

## Cosmology._init_arguments#assign:kw["name"] {lead}
other info

## Cosmology.is_equivalent {lead}
---------------------------------------------------------------
comparison methods

## Cosmology.is_equivalent#try/except:Exception/return {lead}
`is_equivalent` allows `other` to be any object and returns False
if `other` cannot be converted to a Cosmology, rather than
raising an Exception.

## Cosmology.__equiv__ {doc}
Cosmology equivalence. Use ``.is_equivalent()`` for actual check!

        Parameters
        ----------
        other : `~astropy.cosmology.Cosmology` subclass instance, positional-only
            The object in which to compare.

        Returns
        -------
        bool or `NotImplemented`
            `NotImplemented` if ``other`` is from a different class.
            `True` if ``other`` is of the same class and has matching parameters
            and parameter values.
            `False` otherwise.
        

## Cosmology.__equiv__#if:other.__class__ is not self.__class__/return {trail}
allows other.__equiv__

## Cosmology.__equiv__#assign:params_eq {lead}
Check all parameters in 'other' match those in 'self' and 'other' has
no extra parameters (latter part should never happen b/c same class)

## Cosmology.__eq__ {doc}
Check equality between Cosmologies.

        Checks the Parameters and immutable fields (i.e. not "meta").

        Parameters
        ----------
        other : `~astropy.cosmology.Cosmology` subclass instance, positional-only
            The object in which to compare.

        Returns
        -------
        bool
            `True` if Parameters and names are the same, `False` otherwise.
        

## Cosmology.__eq__#if:other.__class__ is not self.__class__/return {trail}
allows other.__eq__

## Cosmology.__eq__#assign:eq {lead~1}
non-Parameter checks: name

## Cosmology.__eq__#assign:eq {lead~2}
check all parameters in 'other' match those in 'self' and 'other'
has no extra parameters (latter part should never happen b/c same
class) TODO! element-wise when there are array cosmologies

## Cosmology.__repr__ {lead}
---------------------------------------------------------------

## Cosmology.__repr__#assign:fmtps {lead}
nicely formatted parameters

## Cosmology.__astropy_table__ {doc}
Return a `~astropy.table.Table` of type ``cls``.

        Parameters
        ----------
        cls : type
            Astropy ``Table`` class or subclass.
        copy : bool
            Ignored.
        **kwargs : dict, optional
            Additional keyword arguments. Passed to ``self.to_format()``.
            See ``Cosmology.to_format.help("astropy.table")`` for allowed kwargs.

        Returns
        -------
        `astropy.table.Table` or subclass instance
            Instance of type ``cls``.
        

## FlatCosmologyMixin {doc}

    Mixin class for flat cosmologies. Do NOT instantiate directly.
    Note that all instances of ``FlatCosmologyMixin`` are flat, but not all
    flat cosmologies are instances of ``FlatCosmologyMixin``. As example,
    ``LambdaCDM`` **may** be flat (for the a specific set of parameter values),
    but ``FlatLambdaCDM`` **will** be flat.
    

## FlatCosmologyMixin.__init_subclass__#expr:cls.__nonflatclass__ {lead}
Determine the non-flat class.
This will raise a TypeError if the MRO is inconsistent.

## FlatCosmologyMixin._get_nonflat_cls#decorator:classmethod {lead}
===============================================================

## FlatCosmologyMixin._get_nonflat_cls#decorator:classmethod {trail}
TODO! make metaclass-method

## FlatCosmologyMixin._get_nonflat_cls {doc}
Find the corresponding non-flat class.

        The class' bases are searched recursively.

        Parameters
        ----------
        kls : :class:`astropy.cosmology.Cosmology` class or None, optional
            If `None` (default) this class is searched instead of `kls`.

        Raises
        ------
        TypeError
            If more than one non-flat class is found at the same level of the
            inheritance. This is similar to the error normally raised by Python
            for an inconsistent method resolution order.

        Returns
        -------
        type
            A :class:`Cosmology` subclass this class inherits from that is not a
            :class:`FlatCosmologyMixin` subclass.
        

## FlatCosmologyMixin._get_nonflat_cls#assign:nonflat~1 {lead}
Find non-flat classes

## FlatCosmologyMixin._get_nonflat_cls#if:not nonflat~1 {trail}
e.g. subclassing FlatLambdaCDM

## FlatCosmologyMixin._get_nonflat_cls#if:not nonflat~2 {trail}
e.g. FlatFLRWMixin(FlatCosmologyMixin)

## FlatCosmologyMixin.is_flat#decorator:property {lead}
===============================================================

## FlatCosmologyMixin.is_flat {doc}
Return `True`, the cosmology is flat.

## FlatCosmologyMixin.nonflat {doc}
Return the equivalent non-flat-class instance of this cosmology.

## FlatCosmologyMixin.__equiv__ {lead}
===============================================================

## FlatCosmologyMixin.__equiv__ {doc}
flat-|Cosmology| equivalence.

        Use `astropy.cosmology.funcs.cosmology_equal` with
        ``allow_equivalent=True`` for actual checks!

        Parameters
        ----------
        other : `~astropy.cosmology.Cosmology` subclass instance
            The object to which to compare for equivalence.

        Returns
        -------
        bool or `NotImplemented`
            `True` if ``other`` is of the same class / non-flat class (e.g.
            |FlatLambdaCDM| and |LambdaCDM|) has matching parameters and
            parameter values.
            `False` if ``other`` is of the same class but has different
            parameters.
            `NotImplemented` otherwise.
        

## FlatCosmologyMixin.__equiv__#if:isinstance(other, FlatCosmologyMixin)/return/arg:other {trail}
super gets from Cosmology

## FlatCosmologyMixin.__equiv__#if:not issubclass(other.__class__, self.__nonflatclass__) {lead}
check if `other` is the non-flat version of this class this makes the
assumption that any further subclass of a flat cosmo keeps the same
physics.

## FlatCosmologyMixin.__equiv__#assign:params_eq {lead~1}
Check if have equivalent parameters and all parameters in `other`
match those in `self`` and `other`` has no extra parameters.

## FlatCosmologyMixin.__equiv__#assign:params_eq {lead~2}
no extra

## FlatCosmologyMixin.__equiv__#assign:params_eq {lead~3}
equal

## FlatCosmologyMixin.__equiv__#assign:params_eq {lead~4}
flatness check

## __getattr__ {lead}
-----------------------------------------------------------------------------
