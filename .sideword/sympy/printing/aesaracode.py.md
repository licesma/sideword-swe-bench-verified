---
style: plain
---

## mapping#key:sympy.And {trail}
bitwise

## mapping#key:sympy.Or {trail}
bitwise

## mapping#key:sympy.Not {trail}
bitwise

## mapping#key:sympy.Xor {trail}
bitwise

## mapping#key:sympy.Max {trail}
Sympy accept >2 inputs, Aesara only 2

## mapping#key:sympy.Min {trail}
Sympy accept >2 inputs, Aesara only 2

## mapping#key:sympy.MatAdd {lead}
Matrices

## AesaraPrinter {doc}
 Code printer which creates Aesara symbolic expression graphs.

    Parameters
    ==========

    cache : dict
        Cache dictionary to use. If None (default) will use
        the global cache. To create a printer which does not depend on or alter
        global state pass an empty dictionary. Note: the dictionary is not
        copied on initialization of the printer and will be updated in-place,
        so using the same dict object when creating multiple printers or making
        multiple calls to :func:`.aesara_code` or :func:`.aesara_function` means
        the cache is shared between all these applications.

    Attributes
    ==========

    cache : dict
        A cache of Aesara variables which have been created for SymPy
        symbol-like objects (e.g. :class:`sympy.core.symbol.Symbol` or
        :class:`sympy.matrices.expressions.MatrixSymbol`). This is used to
        ensure that all references to a given symbol in an expression (or
        multiple expressions) are printed as the same Aesara variable, which is
        created only once. Symbols are differentiated only by name and type. The
        format of the cache's contents should be considered opaque to the user.
    

## AesaraPrinter._get_key {doc}
 Get the cache key for a SymPy object.

        Parameters
        ==========

        s : sympy.core.basic.Basic
            SymPy object to get key for.

        name : str
            Name of object, if it does not have a ``name`` attribute.
        

## AesaraPrinter._get_or_create {doc}

        Get the Aesara variable for a SymPy symbol from the cache, or create it
        if it does not exist.
        

## AesaraPrinter._get_or_create#if:name is None {lead}
Defaults

## AesaraPrinter._print_Number#return {lead}
Integers already taken care of below, interpret as float

## AesaraPrinter._print_Piecewise#assign:e, cond {trail}
First condition and corresponding value

## AesaraPrinter._print_Piecewise#assign:p_cond {lead}
Print conditional expression and value for first condition

## AesaraPrinter._print_Piecewise#if:len(expr.args) == 1 {lead}
One condition only

## AesaraPrinter._print_Piecewise#if:len(expr.args) == 1/return {lead}
Return value if condition else NaN

## AesaraPrinter._print_Piecewise#assign:p_remaining {lead}
Return value_1 if condition_1 else evaluate remaining conditions

## AesaraPrinter.doprint {doc}
 Convert a SymPy expression to a Aesara graph variable.

        The ``dtypes`` and ``broadcastables`` arguments are used to specify the
        data type, dimension, and broadcasting behavior of the Aesara variables
        corresponding to the free symbols in ``expr``. Each is a mapping from
        SymPy symbols to the value of the corresponding argument to
        ``aesara.tensor.var.TensorVariable``.

        See the corresponding `documentation page`__ for more information on
        broadcasting in Aesara.

        .. __: https://aesara.readthedocs.io/en/latest/tutorial/broadcasting.html

        Parameters
        ==========

        expr : sympy.core.expr.Expr
            SymPy expression to print.

        dtypes : dict
            Mapping from SymPy symbols to Aesara datatypes to use when creating
            new Aesara variables for those symbols. Corresponds to the ``dtype``
            argument to ``aesara.tensor.var.TensorVariable``. Defaults to ``'floatX'``
            for symbols not included in the mapping.

        broadcastables : dict
            Mapping from SymPy symbols to the value of the ``broadcastable``
            argument to ``aesara.tensor.var.TensorVariable`` to use when creating Aesara
            variables for those symbols. Defaults to the empty tuple for symbols
            not included in the mapping (resulting in a scalar).

        Returns
        =======

        aesara.graph.basic.Variable
            A variable corresponding to the expression's value in a Aesara
            symbolic expression graph.

        

## aesara_code {doc}

    Convert a SymPy expression into a Aesara graph variable.

    Parameters
    ==========

    expr : sympy.core.expr.Expr
        SymPy expression object to convert.

    cache : dict
        Cached Aesara variables (see :class:`AesaraPrinter.cache
        <AesaraPrinter>`). Defaults to the module-level global cache.

    dtypes : dict
        Passed to :meth:`.AesaraPrinter.doprint`.

    broadcastables : dict
        Passed to :meth:`.AesaraPrinter.doprint`.

    Returns
    =======

    aesara.graph.basic.Variable
        A variable corresponding to the expression's value in a Aesara symbolic
        expression graph.

    

## dim_handling {doc}

    Get value of ``broadcastables`` argument to :func:`.aesara_code` from
    keyword arguments to :func:`.aesara_function`.

    Included for backwards compatibility.

    Parameters
    ==========

    inputs
        Sequence of input symbols.

    dim : int
        Common number of dimensions for all inputs. Overrides other arguments
        if given.

    dims : dict
        Mapping from input symbols to number of dimensions. Overrides
        ``broadcastables`` argument if given.

    broadcastables : dict
        Explicit value of ``broadcastables`` argument to
        :meth:`.AesaraPrinter.doprint`. If not None function will return this value unchanged.

    Returns
    =======
    dict
        Dictionary mapping elements of ``inputs`` to their "broadcastable"
        values (tuple of ``bool``\ s).
    

## aesara_function#assign:cache {lead}
Pop off non-aesara keyword args

## aesara_function#assign:code {lead}
Print inputs/outputs

## aesara_function#assign:toutputs~2 {lead}
fix constant expressions as variables

## aesara_function#assign:func {lead}
Compile aesara func

## aesara_function#if:not scalar or not any(is_0d) {lead}
No wrapper required

## aesara_function.wrapper {lead}
Create wrapper to convert 0-dimensional outputs to scalars

## aesara_function.wrapper#assign:out/arg:*args {post}
out can be array(1.0) or [array(1.0), array(2.0)]
