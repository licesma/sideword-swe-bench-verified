---
style: plain
---

## ConcatPair {doc}

    Concatenate two arguments together. This is used by `Concat` because not
    all backend databases support more than two arguments.
    

## ConcatPair.as_mysql#return {lead}
Use CONCAT_WS with an empty separator so that NULLs are ignored.

## ConcatPair.coalesce#assign:c {lead}
null on either side results in null for expression, wrap with coalesce

## Concat {doc}

    Concatenate text fields together. Backends that result in an entire
    null expression when any arguments are null will wrap each argument in
    coalesce functions to ensure a non-null result.
    

## Concat._paired#if:len(expressions) == 2 {lead}
wrap pairs of expressions in successive concat functions
exp = [a, b, c, d]
-> ConcatPair(a, ConcatPair(b, ConcatPair(c, d))))

## Left.__init__ {doc}

        expression: the name of a field, or an expression returning a string
        length: the number of characters to return from the start of the string
        

## Length {doc}
Return the number of characters in the expression.

## Reverse.as_oracle#return {lead}
REVERSE in Oracle is undocumented and doesn't support multi-byte
strings. Use a special subquery instead.

## StrIndex {doc}

    Return a positive integer corresponding to the 1-indexed position of the
    first occurrence of a substring inside another string, or 0 if the
    substring is not found.
    

## Substr.__init__ {doc}

        expression: the name of a field, or an expression returning a string
        pos: an integer > 0, or an expression returning an integer
        length: an optional number of characters to return
        
