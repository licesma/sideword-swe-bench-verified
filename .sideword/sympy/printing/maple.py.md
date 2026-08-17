---
style: plain
---

## <module> {doc}

Maple code printer

The MapleCodePrinter converts single SymPy expressions into single
Maple expressions, using the functions defined in the Maple objects where possible.


FIXME: This module is still under actively developed. Some functions may be not completed.


## _known_func_same_name#item:'sqrt' {trail}
For automatic rewrites

## known_functions#key:Abs {lead}
SymPy -> Maple

## number_symbols#key:S.Pi {lead}
SymPy -> Maple

## spec_relational_ops#key:== {lead}
SymPy -> Maple

## MapleCodePrinter {doc}

    Printer which converts a SymPy expression into a maple code.
    

## MapleCodePrinter._print_Piecewise#if:(expr.args[-1].cond is not True) and (expr.args[-1].cond != S.BooleanTrue)/raise:ValueError {lead}
We need the last conditional to be a True, otherwise the resulting
function may not return a result.

## MapleCodePrinter._print_MatPow#return {lead}
This function requires LinearAlgebra Function in Maple

## maple_code {doc}
Converts ``expr`` to a string of Maple code.

    Parameters
    ==========

    expr : Expr
        A SymPy expression to be converted.
    assign_to : optional
        When given, the argument is used as the name of the variable to which
        the expression is assigned.  Can be a string, ``Symbol``,
        ``MatrixSymbol``, or ``Indexed`` type.  This can be helpful for
        expressions that generate multi-line statements.
    precision : integer, optional
        The precision for numbers such as pi  [default=16].
    user_functions : dict, optional
        A dictionary where keys are ``FunctionClass`` instances and values are
        their string representations.  Alternatively, the dictionary value can
        be a list of tuples i.e. [(argument_test, cfunction_string)].  See
        below for examples.
    human : bool, optional
        If True, the result is a single string that may contain some constant
        declarations for the number symbols.  If False, the same information is
        returned in a tuple of (symbols_to_declare, not_supported_functions,
        code_text).  [default=True].
    contract: bool, optional
        If True, ``Indexed`` instances are assumed to obey tensor contraction
        rules and the corresponding nested loops over indices are generated.
        Setting contract=False will not generate loops, instead the user is
        responsible to provide values for the indices in the code.
        [default=True].
    inline: bool, optional
        If True, we try to create single-statement code instead of multiple
        statements.  [default=True].

    
