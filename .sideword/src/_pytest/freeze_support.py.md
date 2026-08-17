---
style: plain
---

## <module> {doc}

Provides a function to report all internal modules for using freezing tools
pytest


## freeze_includes {doc}

    Returns a list of module names used by pytest that should be
    included by cx_freeze.
    

## _iter_all_modules {doc}

    Iterates over the names of all modules that can be found in the given
    package, recursively.
    Example:
        _iter_all_modules(_pytest) ->
            ['_pytest.assertion.newinterpret',
             '_pytest.capture',
             '_pytest.core',
             ...
            ]
    
