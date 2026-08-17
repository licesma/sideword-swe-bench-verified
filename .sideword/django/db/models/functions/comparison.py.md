---
style: plain
---

## <module> {doc}
Database functions that do comparisons or type conversions.

## Cast {doc}
Coerce an expression to a new field type.

## Cast.as_sqlite#if:db_type in {'datetime', 'time'}/assign:template {lead}
Use strftime as datetime/time don't keep fractional seconds.

## Cast.as_mysql#if:output_type == 'FloatField' {lead}
MySQL doesn't support explicit cast to float.

## Cast.as_mysql#if:output_type == 'FloatField'/elif:output_type == 'JSONField' and connection.mysql_is_mariadb {lead}
MariaDB doesn't support explicit cast to JSON.

## Cast.as_postgresql#return {lead}
CAST would be valid too, but the :: shortcut syntax is more readable.
'expressions' is wrapped in parentheses in case it's a complex
expression.

## Cast.as_oracle#if:self.output_field.get_internal_type() == 'JSONField'/assign:template {lead}
Oracle doesn't support explicit cast to JSON.

## Coalesce {doc}
Return, from left to right, the first non-null expression.

## Coalesce.as_oracle#if:self.output_field.get_internal_type() == 'TextField' {lead}
Oracle prohibits mixing TextField (NCLOB) and CharField (NVARCHAR2),
so convert all fields to NCLOB when that type is expected.

## Collate.collation_re {lead}
Inspired from https://www.postgresql.org/docs/current/sql-syntax-lexical.html#SQL-SYNTAX-IDENTIFIERS

## Greatest {doc}

    Return the maximum expression.

    If any expression is null the return value is database-specific:
    On PostgreSQL, the maximum not-null expression is returned.
    On MySQL, Oracle, and SQLite, if any expression is null, null is returned.
    

## Greatest.as_sqlite {doc}
Use the MAX function on SQLite.

## Least {doc}

    Return the minimum expression.

    If any expression is null the return value is database-specific:
    On PostgreSQL, return the minimum not-null expression.
    On MySQL, Oracle, and SQLite, if any expression is null, return null.
    

## Least.as_sqlite {doc}
Use the MIN function on SQLite.
