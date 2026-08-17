---
style: plain
---

## <module> {doc}

C++ code printer


## <module>#import:sympy.printing.codeprinter {lead}
These are defined in the other file so we can avoid importing sympy.codegen
from the top-level 'import sympy'. Export them here as well.

## reserved {lead}
from http://en.cppreference.com/w/cpp/keyword

## <module>#call:reserved['C++17'].remove/arg:'register' {post}
TM TS: atomic_cancel, atomic_commit, atomic_noexcept, synchronized
concepts TS: concept, requires
module TS: import, module

## <module>#for:k in ('Abs', 'exp', 'log', 'log10', 'sqrt', 'sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'atan2', 'sinh', 'cosh', 'tanh', 'floor') {lead~1}
from http://en.cppreference.com/w/cpp/header/cmath

## <module>#for:k in ('Abs', 'exp', 'log', 'log10', 'sqrt', 'sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'atan2', 'sinh', 'cosh', 'tanh', 'floor') {lead~2}
'Pow'

## _CXXCodePrinterBase._ns {trail}
namespace

## CXX11CodePrinter {lead}
_attach_print_methods(CXX98CodePrinter, _math_functions)

## CXX17CodePrinter {lead}
_attach_print_methods(CXX11CodePrinter, _math_functions)

## cxx_code_printers {lead}
_attach_print_methods(CXX17CodePrinter, _math_functions)
