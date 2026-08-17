---
style: plain
---

## <module> {doc}

Classes that represent database functions.


## Cast {doc}

    Coerce an expression to a new field type.
    

## Cast.as_postgresql#return {lead}
CAST would be valid too, but the :: shortcut syntax is more readable.

## Coalesce {doc}

    Chooses, from left to right, the first non-null expression and returns it.
    

## Coalesce.as_oracle#if:self.output_field.get_internal_type() == 'TextField' {lead}
we can't mix TextField (NCLOB) and CharField (NVARCHAR), so convert
all fields to NCLOB when we expect NCLOB

## ConcatPair {doc}

    A helper class that concatenates two arguments together. This is used
    by `Concat` because not all backend databases support more than two
    arguments.
    

## ConcatPair.as_mysql#return {lead}
Use CONCAT_WS with an empty separator so that NULLs are ignored.

## ConcatPair.coalesce#assign:c {lead}
null on either side results in null for expression, wrap with coalesce

## Concat {doc}

    Concatenates text fields together. Backends that result in an entire
    null expression when any arguments are null will wrap each argument in
    coalesce functions to ensure we always get a non-null result.
    

## Concat._paired#if:len(expressions) == 2 {lead}
wrap pairs of expressions in successive concat functions
exp = [a, b, c, d]
-> ConcatPair(a, ConcatPair(b, ConcatPair(c, d))))

## Greatest {doc}

    Chooses the maximum expression and returns it.

    If any expression is null the return value is database-specific:
    On Postgres, the maximum not-null expression is returned.
    On MySQL, Oracle, and SQLite, if any expression is null, null is returned.
    

## Greatest.as_sqlite {doc}
Use the MAX function on SQLite.

## Least {doc}

    Chooses the minimum expression and returns it.

    If any expression is null the return value is database-specific:
    On Postgres, the minimum not-null expression is returned.
    On MySQL, Oracle, and SQLite, if any expression is null, null is returned.
    

## Least.as_sqlite {doc}
Use the MIN function on SQLite.

## Length {doc}
Returns the number of characters in the expression

## Now.as_postgresql#return {lead}
Postgres' CURRENT_TIMESTAMP means "the time at the start of the
transaction". We use STATEMENT_TIMESTAMP to be cross-compatible with
other databases.

## Substr.__init__ {doc}

        expression: the name of a field, or an expression returning a string
        pos: an integer > 0, or an expression returning an integer
        length: an optional number of characters to return
        
