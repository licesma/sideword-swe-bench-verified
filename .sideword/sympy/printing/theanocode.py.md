---
style: plain
---

## <module> {doc}

.. deprecated:: 1.8

  ``sympy.printing.theanocode`` is deprecated. Theano has been renamed to
  Aesara. Use ``sympy.printing.aesaracode`` instead. See
  :ref:`theanocode-deprecated` for more information.



## mapping#key:sympy.Max {trail}
SymPy accept >2 inputs, Theano only 2

## mapping#key:sympy.Min {trail}
SymPy accept >2 inputs, Theano only 2

## mapping#key:sympy.MatAdd {lead}
Matrices

## TheanoPrinter {doc}
 Code printer which creates Theano symbolic expression graphs.

    Parameters
    ==========

    cache : dict
        Cache dictionary to use. If None (default) will use
        the global cache. To create a printer which does not depend on or alter
        global state pass an empty dictionary. Note: the dictionary is not
        copied on initialization of the printer and will be updated in-place,
        so using the same dict object when creating multiple printers or making
        multiple calls to :func:`.theano_code` or :func:`.theano_function` means
        the cache is shared between all these applications.

    Attributes
    ==========

    cache : dict
        A cache of Theano variables which have been created for SymPy
        symbol-like objects (e.g. :class:`sympy.core.symbol.Symbol` or
        :class:`sympy.matrices.expressions.MatrixSymbol`). This is used to
        ensure that all references to a given symbol in an expression (or
        multiple expressions) are printed as the same Theano variable, which is
        created only once. Symbols are differentiated only by name and type. The
        format of the cache's contents should be considered opaque to the user.
    

## TheanoPrinter._get_key {doc}
 Get the cache key for a SymPy object.

        Parameters
        ==========

        s : sympy.core.basic.Basic
            SymPy object to get key for.

        name : str
            Name of object, if it does not have a ``name`` attribute.
        

## TheanoPrinter._get_or_create {doc}

        Get the Theano variable for a SymPy symbol from the cache, or create it
        if it does not exist.
        

## TheanoPrinter._get_or_create#if:name is None {lead}
Defaults

## TheanoPrinter._print_Number#return {lead}
Integers already taken care of below, interpret as float

## TheanoPrinter._print_Piecewise#assign:e, cond {trail}
First condition and corresponding value

## TheanoPrinter._print_Piecewise#assign:p_cond {lead}
Print conditional expression and value for first condition

## TheanoPrinter._print_Piecewise#if:len(expr.args) == 1 {lead}
One condition only

## TheanoPrinter._print_Piecewise#if:len(expr.args) == 1/return {lead}
Return value if condition else NaN

## TheanoPrinter._print_Piecewise#assign:p_remaining {lead}
Return value_1 if condition_1 else evaluate remaining conditions

## TheanoPrinter.doprint {doc}
 Convert a SymPy expression to a Theano graph variable.

        The ``dtypes`` and ``broadcastables`` arguments are used to specify the
        data type, dimension, and broadcasting behavior of the Theano variables
        corresponding to the free symbols in ``expr``. Each is a mapping from
        SymPy symbols to the value of the corresponding argument to
        ``theano.tensor.Tensor``.

        See the corresponding `documentation page`__ for more information on
        broadcasting in Theano.

        .. __: http://deeplearning.net/software/theano/tutorial/broadcasting.html

        Parameters
        ==========

        expr : sympy.core.expr.Expr
            SymPy expression to print.

        dtypes : dict
            Mapping from SymPy symbols to Theano datatypes to use when creating
            new Theano variables for those symbols. Corresponds to the ``dtype``
            argument to ``theano.tensor.Tensor``. Defaults to ``'floatX'``
            for symbols not included in the mapping.

        broadcastables : dict
            Mapping from SymPy symbols to the value of the ``broadcastable``
            argument to ``theano.tensor.Tensor`` to use when creating Theano
            variables for those symbols. Defaults to the empty tuple for symbols
            not included in the mapping (resulting in a scalar).

        Returns
        =======

        theano.gof.graph.Variable
            A variable corresponding to the expression's value in a Theano
            symbolic expression graph.

        

## theano_code {doc}

    Convert a SymPy expression into a Theano graph variable.

    .. deprecated:: 1.8

      ``sympy.printing.theanocode`` is deprecated. Theano has been renamed to
      Aesara. Use ``sympy.printing.aesaracode`` instead. See
      :ref:`theanocode-deprecated` for more information.

    Parameters
    ==========

    expr : sympy.core.expr.Expr
        SymPy expression object to convert.

    cache : dict
        Cached Theano variables (see :class:`TheanoPrinter.cache
        <TheanoPrinter>`). Defaults to the module-level global cache.

    dtypes : dict
        Passed to :meth:`.TheanoPrinter.doprint`.

    broadcastables : dict
        Passed to :meth:`.TheanoPrinter.doprint`.

    Returns
    =======

    theano.gof.graph.Variable
        A variable corresponding to the expression's value in a Theano symbolic
        expression graph.

    

## dim_handling {doc}

    Get value of ``broadcastables`` argument to :func:`.theano_code` from
    keyword arguments to :func:`.theano_function`.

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
        :meth:`.TheanoPrinter.doprint`. If not None function will return this value unchanged.

    Returns
    =======
    dict
        Dictionary mapping elements of ``inputs`` to their "broadcastable"
        values (tuple of ``bool``\ s).
    

## theano_function#assign:cache {lead}
Pop off non-theano keyword args

## theano_function#assign:code {lead}
Print inputs/outputs

## theano_function#assign:toutputs~2 {lead}
fix constant expressions as variables

## theano_function#assign:func {lead}
Compile theano func

## theano_function#if:not scalar or not any(is_0d) {lead}
No wrapper required

## theano_function.wrapper {lead}
Create wrapper to convert 0-dimensional outputs to scalars

## theano_function.wrapper#assign:out/arg:*args {post}
out can be array(1.0) or [array(1.0), array(2.0)]
