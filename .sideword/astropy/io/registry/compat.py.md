---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## default_registry {lead}
make a default global-state registry  (not publicly scoped, but often accessed)
this is for backward compatibility when ``io.registry`` was a file.

## _identifiers {lead}
also need to expose the enclosed registries

## _make_io_func {doc}
Makes a function for a method on UnifiedIORegistry.

    .. todo::

        Make kwarg "registry" not hidden.

    Returns
    -------
    wrapper : callable
        Signature matches method on UnifiedIORegistry.
        Accepts (hidden) kwarg "registry". default is ``default_registry``.
    

## _make_io_func.wrapper#if:registry is None {lead}
written this way in case ever controlled by ScienceState

## _make_io_func.wrapper#return {lead}
get and call bound method from registry instance

## __dir__ {lead}
=============================================================================
JIT function creation and lookup (PEP 562)
