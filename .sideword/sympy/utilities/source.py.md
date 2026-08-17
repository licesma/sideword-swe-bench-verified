---
style: plain
---

## <module> {doc}

This module adds several functions for interactive source code inspection.


## source {doc}

    Prints the source code of a given object.

    .. deprecated:: 1.3

       The ``source()`` function is deprecated. Use ``inspect.getsource()`` or
       ``??`` in IPython/Jupyter instead.

    

## get_class {doc}

    Convert a string version of a class name to the object.

    For example, get_class('sympy.core.Basic') will return
    class Basic located in module sympy.core
    
