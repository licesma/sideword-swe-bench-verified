---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#try {lead}
Hack to make circular imports with units work

## _lines {lead}
for updating the constants module docstring

## <module>#call:_utils._set_c {lead}
NOTE: Update this when default changes.

## set_enabled_constants#decorator:contextmanager {lead}
TODO: Re-implement in a way that is more consistent with astropy.units.
      See https://github.com/astropy/astropy/pull/7008 discussions.

## set_enabled_constants {doc}

    Context manager to temporarily set values in the ``constants``
    namespace to an older version.
    See :ref:`astropy-constants-prior` for usage.

    Parameters
    ----------
    modname : {'astropyconst13'}
        Name of the module containing an older version.

    

## set_enabled_constants#import:inspect {lead}
Re-import here because these were deleted from namespace on init.

## set_enabled_constants#if:modname == 'astropyconst13' {lead}
NOTE: Update this when default changes.

## set_enabled_constants#with:warnings.catch_warnings() {lead}
Ignore warnings about "Constant xxx already has a definition..."

## set_enabled_constants#try/finally/with:warnings.catch_warnings()/call:_utils._set_c {lead}
NOTE: Update this when default changes.

## <module>#del:inspect {lead}
Clean up namespace
