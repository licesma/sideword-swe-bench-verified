---
style: plain
---

## <module> {doc}

A Printer for generating executable code.

The most important function here is srepr that returns a string so that the
relation eval(srepr(expr))=expr holds in an appropriate environment.


## ReprPrinter.reprify {doc}

        Prints each item in `args` and joins them with `sep`.
        

## ReprPrinter.emptyPrinter {doc}

        The fallback printer.
        

## ReprPrinter._print_Add#if:nargs > 255 {trail}
Issue #10259, Python < 3.7

## ReprPrinter._print_Permutation#if:perm_cyclic/assign:s {lead}
before taking Cycle notation, see if the last element is
a singleton and move it to the head of the string

## ReprPrinter._print_Heaviside#assign:r~1 {lead}
Same as _print_Function but uses pargs to suppress default value for
2nd arg.

## ReprPrinter._print_MatrixBase#if:(expr.rows == 0) ^ (expr.cols == 0) {lead}
special case for some empty matrices

## ReprPrinter._print_Mul#if:self.order not in ('old', 'none')/else/assign:args {lead}
use make_args in case expr was something like -x -> x

## ReprPrinter._print_Mul#if:nargs > 255 {trail}
Issue #10259, Python < 3.7

## ReprPrinter._print_Symbol#if:expr.is_Dummy {lead}
print the dummy_index like it was an assumption

## ReprPrinter._print_AppliedPredicate#assign:args {lead}
will be changed to just expr.args when args overriding is removed

## ReprPrinter._print_MonogenicFiniteExtension#return {lead}
The expanded tree shown by srepr(ext.modulus)
is not practical.

## srepr {doc}
return expr in repr form
