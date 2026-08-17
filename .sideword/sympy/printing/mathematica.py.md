---
style: plain
---

## <module> {doc}

Mathematica code printer


## known_functions {lead}
Used in MCodePrinter._print_Function(self)

## known_functions#key:sqrt/item:(lambda x: True, "Sqrt")/item:lambda x: True {trail}
For automatic rewrites

## MCodePrinter {doc}
A printer to convert Python expressions to
    strings of the Wolfram's Mathematica code
    

## MCodePrinter.__init__ {doc}
Register function mappings supplied by user

## MCodePrinter._print_Zero {lead}
Primitive numbers

## MCodePrinter._print_Infinity {lead}
Infinity and invalid numbers

## MCodePrinter._print_Exp1 {lead}
Mathematical constants

## MCodePrinter._print_ImmutableSparseNDimArray.to_mathematica_index {doc}
Helper function to change Python style indexing to
            Pathematica indexing.

            Python indexing (0, 1 ... n-1)
            -> Mathematica indexing (1, 2 ... n)
            

## MCodePrinter._print_ImmutableSparseNDimArray.print_rule {doc}
Helper function to print a rule of Mathematica

## MCodePrinter._print_ImmutableSparseNDimArray.print_data {doc}
Helper function to print data part of Mathematica
            sparse array.

            It uses the fourth notation ``SparseArray[data,{d1,d2,...}]``
            from
            https://reference.wolfram.com/language/ref/SparseArray.html

            ``data`` must be formatted with rule.
            

## MCodePrinter._print_ImmutableSparseNDimArray.print_dims {doc}
Helper function to print dimensions part of Mathematica
            sparse array.

            It uses the fourth notation ``SparseArray[data,{d1,d2,...}]``
            from
            https://reference.wolfram.com/language/ref/SparseArray.html
            

## MCodePrinter._print_Function#if:expr.func.__name__ in self.known_functions/elif:expr.func.__name__ in self._rewriteable_functions/assign:target_f, required_fs {lead}
Simple rewrite to supported function possible
