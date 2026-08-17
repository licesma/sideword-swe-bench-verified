---
style: plain
---

## STRPRINT {lead}
A list of classes that should be printed using StrPrinter

## PythonPrinter {doc}
A printer which converts an expression into its Python interpretation.

## PythonPrinter.__init__#for:name in STRPRINT {lead}
Create print methods for classes that should use StrPrinter instead
of ReprPrinter.

## PythonPrinter._print_Symbol {lead}
procedure (!) for defining symbols which have be defined in print_python()

## python {doc}
Return Python interpretation of passed expression
    (can be passed to the exec() function without any modifications)

## python#assign:renamings {lead}
Returning found symbols and functions

## python#for:symbolname in printer.symbols/if:'{' in symbolname {lead}
Remove curly braces from subscripted variables

## python#for:symbolname in printer.symbols/if:kw.iskeyword(newsymbolname) {lead}
Escape symbol names that are reserved Python keywords

## python#for:functionname in printer.functions/if:kw.iskeyword(newfunctionname) {lead}
Escape function names that are reserved Python keywords

## print_python {doc}
Print output of python() function
