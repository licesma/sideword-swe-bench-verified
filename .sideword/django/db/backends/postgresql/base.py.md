---
style: plain
---

## <module> {doc}

PostgreSQL database backend for Django.

Requires psycopg 2: http://initd.org/projects/psycopg2


## <module>#import:.client {lead}
Some of these import psycopg2, so import them after checking if it's installed.

## INETARRAY_OID {lead}
Register support for inet[] manually so we don't have to handle the Inet()
object on load all the time.

## DatabaseWrapper.data_types {lead}
This dictionary maps Field objects to their associated PostgreSQL column
types, as strings. Column-type strings can contain format strings; they'll
be interpolated against the values of Field.__dict__ before being output.
If a column type is set to None, it won't be included in the output.

## DatabaseWrapper.pattern_esc {lead}
The patterns below are used to generate SQL pattern lookup clauses when
the right-hand side of the lookup isn't a raw string (it might be an expression
or the result of a bilateral transformation).
In those cases, special characters for LIKE operators (e.g. \, *, _) should be
escaped on database side.

Note: we use str.format() here for readability as '%' is used as a wildcard for
the LIKE operator.

## DatabaseWrapper.client_class {lead}
Classes instantiated in __init__().

## DatabaseWrapper.get_connection_params#if:settings_dict['NAME'] == '' {lead}
None may be used to connect to the default 'postgres' db

## DatabaseWrapper.get_new_connection#assign:options {lead}
self.isolation_level must be set:
- after connecting to the database in order to obtain the database's
  default when no value is explicitly specified in options.
- before calling _set_autocommit() because if autocommit is on, that
  will set connection.isolation_level to ISOLATION_LEVEL_AUTOCOMMIT.

## DatabaseWrapper.get_new_connection#try/else/if:self.isolation_level != connection.isolation_level {lead}
Set the isolation level to the value from OPTIONS.

## DatabaseWrapper.init_connection_state#if:timezone_changed/if:not self.get_autocommit() {lead}
Commit after setting the time zone (see #17062)

## DatabaseWrapper.check_constraints {doc}

        To check constraints, we set constraints to immediate. Then, when, we're done we must ensure they
        are returned to deferred.
        

## DatabaseWrapper.is_usable#try/call:self.connection.cursor().execute {lead}
Use a psycopg cursor directly, bypassing Django's utilities.
