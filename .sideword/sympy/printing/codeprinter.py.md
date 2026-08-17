---
style: numpy
---

## requires {doc}
 Decorator for registering requirements on print methods. 

## AssignmentError {doc}

    Raised if an assignment variable for a loop is missing.
    

## CodePrinter {doc}

    The base class for code-printing subclasses.
    

## CodePrinter._rewriteable_functions {lead}
Functions which are "simple" to rewrite to other functions that
may be supported
function_to_rewrite : (function_to_rewrite_to, iterable_with_other_functions_required)

## CodePrinter.doprint {doc}

        Print the expression as code.

        Parameters
        ----------
        expr : Expression
            The expression to be printed.

        assign_to : Symbol, string, MatrixSymbol, list of strings or Symbols (optional)
            If provided, the printed code will set the expression to a variable or multiple variables
            with the name or names given in ``assign_to``.
        

## CodePrinter.doprint#assign:expr~3 {lead}
Remove re(...) nodes due to UnevaluatedExpr.is_real always is None:

## CodePrinter._not_supported {lead}
keep a set of expressions that are not strictly translatable to Code
and number constants that must be declared and initialized

## CodePrinter.doprint#if:self._settings["human"] {lead}
format the output

## CodePrinter._doprint_loops#param:self {post}
Here we print an expression that contains Indexed objects, they
correspond to arrays in the generated code.  The low-level implementation
involves looping over array elements and possibly storing results in temporary
variables or accumulate it in the assign_to object.

## CodePrinter._doprint_loops#if:self._settings.get('contract', True)/assign:indices {lead}
Setup loops over non-dummy indices  --  all terms need these

## CodePrinter._doprint_loops#if:self._settings.get('contract', True)/assign:dummies {lead}
Setup loops over dummy indices  --  each term needs separate treatment

## CodePrinter._doprint_loops#if:None in dummies {lead}
terms with no summations first

## CodePrinter._doprint_loops#if:None in dummies/else/assign:text {lead}
If all terms have summations we must initialize array to Zero

## CodePrinter._doprint_loops#assign:lhs_printed {lead}
skip redundant assignments (where lhs == rhs)

## CodePrinter._doprint_loops#for:d in dummies {lead}
then terms with summations

## CodePrinter._doprint_loops#for:d in dummies/if:isinstance(d, tuple)/for:term in dummies[d]/if:term in dummies and not ([list(f.keys()) for f in dummies[term]] == [[None] for f in dummies[term]])/raise:NotImplementedError {lead}
If one factor in the term has it's own internal
contractions, those must be computed first.
(temporary variables?)

## CodePrinter._doprint_loops#for:d in dummies/if:isinstance(d, tuple)/for:term in dummies[d]/if:term in dummies and not ([list(f.keys()) for f in dummies[term]] == [[None] for f in dummies[term]])/else/if:assign_to is None {lead}
We need the lhs expression as an accumulator for
the loops, i.e

for (int d=0; d < dim; d++){
   lhs[] = lhs[] + term[][d]
}           ^.................. the accumulator

We check if the expression already contains the
lhs, and raise an exception if it does, as that
syntax is currently undefined.  FIXME: What would be
a good interpretation?

## CodePrinter._get_expression_indices#if:linds and not rinds {lead}
support broadcast of scalar

## CodePrinter._sort_optimized#assign:score_table {lead}
determine optimized loop order by giving a score to each index
the index with the highest score are put in the innermost loop.

## CodePrinter._rate_index_position {doc}
function to calculate score based on position among indices

        This method is used to sort loops in an optimized order, see
        CodePrinter._sort_optimized()
        

## CodePrinter._get_statement {doc}
Formats a codestring with the proper line ending.

## CodePrinter._get_comment {doc}
Formats a text string as a comment.

## CodePrinter._declare_number_const {doc}
Declare a numeric constant at the top of a function

## CodePrinter._format_code {doc}
Take in a list of lines of code, and format them accordingly.

        This may include indenting, wrapping long lines, etc...

## CodePrinter._get_loop_opening_ending {doc}
Returns a tuple (open_lines, close_lines) containing lists
        of codelines

## CodePrinter._print_Assignment#if:isinstance(expr.rhs, Piecewise) {lead}
We special case assignments that take multiple lines

## CodePrinter._print_Assignment#if:isinstance(expr.rhs, Piecewise)/assign:expressions {lead}
Here we modify Piecewise so each expression is now
an Assignment, and then continue on the print.

## CodePrinter._print_Assignment#if:isinstance(expr.rhs, Piecewise)/elif:isinstance(lhs, MatrixSymbol)/assign:lines {lead}
Here we form an Assignment for each element in the array,
printing each one.

## CodePrinter._print_Assignment#if:isinstance(expr.rhs, Piecewise)/elif:self._settings.get("contract", False) and (lhs.has(IndexedBase) or rhs.has(IndexedBase))/return {lead}
Here we check if there is looping to be done, and if so
print the required loops.

## CodePrinter._can_print {doc}
 Check if function ``name`` is either a known function or has its own
            printing method. Used to check if rewriting is possible.

## CodePrinter._print_Function#if:expr.func.__name__ in self.known_functions/elif:hasattr(expr, '_imp_') and isinstance(expr._imp_, Lambda)/return {lead}
inlined function

## CodePrinter._print_Function#if:expr.func.__name__ in self.known_functions/elif:expr.func.__name__ in self._rewriteable_functions/assign:target_f, required_fs {lead}
Simple rewrite to supported function possible

## CodePrinter._print_Heaviside {lead}
Don't inherit the str-printer method for Heaviside to the code printers

## CodePrinter._print_NumberSymbol#if:self._settings.get("inline", False)/else/call:self._number_symbols.add {lead}
A Number symbol that is not implemented here or with _printmethod
is registered and evaluated

## CodePrinter._print_Mul#assign:a~1 {trail}
items in the numerator

## CodePrinter._print_Mul#assign:b {trail}
items that are in the denominator (if any)

## CodePrinter._print_Mul#assign:pow_paren {trail}
Will collect all pow with more than one base element and exp = -1

## CodePrinter._print_Mul#if:self.order not in ('old', 'none')/else/assign:args {lead}
use make_args in case expr was something like -x -> x

## CodePrinter._print_Mul#for:item in args {lead}
Gather args for numerator/denominator

## CodePrinter._print_Mul#for:item in args/if:item.is_commutative and item.is_Pow and item.exp.is_Rational and item.exp.is_negative/if:item.exp != -1/else/if:len(item.args[0].args) != 1 and isinstance(item.base, Mul) {trail}
To avoid situations like #14160

## CodePrinter._print_Mul#if:len(a) == 1 and sign == "-"/assign:a_str {lead}
Unary minus does not have a SymPy class, and hence there's no
precedence weight associated with it, Python's unary minus has
an operator precedence between multiplication and exponentiation,
so we use this to compute a weight.

## CodePrinter._print_Mul#for:item in pow_paren {lead}
To parenthesize Pow with exp = -1 and having more than one Symbol

## CodePrinter._print_not_supported#try/except:TypeError/pass {lead}
not hashable

## CodePrinter._print_Basic {lead}
The following can not be simply translated into C or Fortran

## ccode {lead}
Code printer functions. These are included in this file so that they can be
imported in the top-level __init__.py without importing the sympy.codegen
module.

## print_ccode {doc}
Prints C representation of the given expression.

## print_fcode {doc}
Prints the Fortran representation of the given expression.

       See fcode for the meaning of the optional arguments.
    

## cxxcode {doc}
 C++ equivalent of :func:`~.ccode`. 
