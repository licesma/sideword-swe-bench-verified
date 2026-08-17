---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Handle loading six package from system or from the bundled copy


## _SIX_SEARCH_PATH {lead}
Update this to prevent Astropy from using its bundled copy of six
(but only if some other version of at least _SIX_MIN_VERSION can
be provided)

## _find_module {doc}

    Alternative to `imp.find_module` that can also search in subpackages.
    

## _import_six#for:mod_name in search_path/try~2/except:(AttributeError, ValueError)/continue {lead}
Attribute error if the six module isn't what it should be and
doesn't have a .__version__; ValueError if the version string
exists but is somehow bogus/unparseable
