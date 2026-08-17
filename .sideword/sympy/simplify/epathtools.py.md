---
style: plain
---

## <module> {doc}
Tools for manipulation of expressions using paths. 

## EPath {doc}

    Manipulate expressions using paths.

    EPath grammar in EBNF notation::

        literal   ::= /[A-Za-z_][A-Za-z_0-9]*/
        number    ::= /-?\d+/
        type      ::= literal
        attribute ::= literal "?"
        all       ::= "*"
        slice     ::= "[" number? (":" number? (":" number?)?)? "]"
        range     ::= all | slice
        query     ::= (type | attribute) ("|" (type | attribute))*
        selector  ::= range | query range?
        path      ::= "/" selector ("/" selector)*

    See the docstring of the epath() function.

    

## EPath.__new__ {doc}
Construct new EPath. 

## EPath._get_ordered_args {doc}
Sort ``expr.args`` using printing order. 

## EPath._hasattrs {doc}
Check if ``expr`` has any of ``attrs``. 

## EPath._hastypes {doc}
Check if ``expr`` is any of ``types``. 

## EPath._has {doc}
Apply ``_hasattrs`` and ``_hastypes`` to ``expr``. 
