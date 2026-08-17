---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:pathlib {lead}
STDLIB

## <module>#import:astropy.utils.data {lead}
LOCAL

## __getattr__ {doc}
Make specific realizations from data files with lazy import from
    `PEP 562 <https://www.python.org/dev/peps/pep-0562/>`_.

    Raises
    ------
    AttributeError
        If "name" is not in :mod:`astropy.cosmology.realizations`
    

## __getattr__#call:setattr {lead}
Cache in this module so `__getattr__` is only called once per `name`.

## __dir__ {doc}
Directory, including lazily-imported objects.

## default_cosmology {lead}
\########################################################################
The science state below contains the current cosmology.
\########################################################################

## default_cosmology.get_cosmology_from_string {doc}
Return a cosmology instance from a string.

## default_cosmology.validate {doc}
Return a Cosmology given a value.

        Parameters
        ----------
        value : None, str, or `~astropy.cosmology.Cosmology`

        Returns
        -------
        `~astropy.cosmology.Cosmology` instance

        Raises
        ------
        TypeError
            If ``value`` is not a string or |Cosmology|.
        

## default_cosmology.validate#if:value is None {lead}
None -> default

## default_cosmology.validate#if:isinstance(value, str) {lead}
Parse to Cosmology. Error if cannot.

## default_cosmology.validate#if:isinstance(value, str)/if:value == "no_default" {lead}
special-case one string

## default_cosmology._get_from_registry {doc}
Get a registered Cosmology realization.

        Parameters
        ----------
        name : str
            The built-in |Cosmology| realization to retrieve.

        Returns
        -------
        `astropy.cosmology.Cosmology`
            The cosmology realization of `name`.

        Raises
        ------
        ValueError
            If ``name`` is a str, but not for a built-in Cosmology.
        TypeError
            If ``name`` is for a non-Cosmology object.
        
