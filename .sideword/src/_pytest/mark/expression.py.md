---
style: sphinx
---

## <module> {doc}
Evaluate match expressions, as used by `-k` and `-m`.

The grammar is:

expression: expr? EOF
expr:       and_expr ('or' and_expr)*
and_expr:   not_expr ('and' not_expr)*
not_expr:   'not' not_expr | '(' expr ')' | ident
ident:      (\w|:|\+|-|\.|\[|\]|\\|/)+

The semantics are:

- Empty expression evaluates to False.
- ident evaluates to True of False according to a provided matcher function.
- or/and/not evaluate according to the usual boolean semantics.


## ParseError {doc}
The expression contains invalid syntax.

    :param column: The column in the line where the error occurred (1-based).
    :param message: A description of the error.
    

## IDENT_PREFIX {lead}
True, False and None are legal match expression identifiers,
but illegal as Python identifiers. To fix this, this prefix
is added to identifiers in the conversion to Python AST.

## MatcherAdapter {doc}
Adapts a matcher function to a locals mapping as required by eval().

## Expression {doc}
A compiled match expression as used by -k and -m.

    The expression can be evaluated against different matchers.
    

## Expression.compile {doc}
Compile a match expression.

        :param input: The input expression - one line.
        

## Expression.evaluate {doc}
Evaluate the match expression.

        :param matcher:
            Given an identifier, should return whether it matches or not.
            Should be prepared to handle arbitrary strings as input.

        :returns: Whether the expression matches or not.
        
