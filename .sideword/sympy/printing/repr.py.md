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

## ReprPrinter._print_MatrixBase#if:(expr.rows == 0) ^ (expr.cols == 0) {lead}
special case for some empty matrices

## ReprPrinter._print_Mul#if:nargs > 255 {trail}
Issue #10259, Python < 3.7

## ReprPrinter._print_Symbol#if:expr.is_Dummy {lead}
print the dummy_index like it was an assumption

## ReprPrinter._print_MonogenicFiniteExtension#return {lead}
The expanded tree shown by srepr(ext.modulus)
is not practical.

## srepr {doc}
return expr in repr form
