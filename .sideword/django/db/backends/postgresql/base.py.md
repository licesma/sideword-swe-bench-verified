---
style: plain
---

## <module> {doc}

PostgreSQL database backend for Django.

Requires psycopg 2: https://www.psycopg.org/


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

## DatabaseWrapper._named_cursor_idx {lead}
PostgreSQL backend-specific attributes.

## DatabaseWrapper.get_connection_params#if:settings_dict['NAME'] == '' and not settings_dict.get('OPTIONS', {}).get('service') {lead}
None may be used to connect to the default 'postgres' db

## DatabaseWrapper.get_connection_params#if:settings_dict['NAME']/elif:settings_dict['NAME'] is None/call:settings_dict.get('OPTIONS', {}).pop {lead}
Connect to the default 'postgres' db.

## DatabaseWrapper.get_new_connection#assign:options {lead}
self.isolation_level must be set:
- after connecting to the database in order to obtain the database's
  default when no value is explicitly specified in options.
- before calling _set_autocommit() because if autocommit is on, that
  will set connection.isolation_level to ISOLATION_LEVEL_AUTOCOMMIT.

## DatabaseWrapper.get_new_connection#try/else/if:self.isolation_level != connection.isolation_level {lead}
Set the isolation level to the value from OPTIONS.

## DatabaseWrapper.get_new_connection#call:psycopg2.extras.register_default_jsonb {lead}
Register dummy loads() to avoid a round trip from psycopg2's decode
to json.dumps() to json.loads(), when using a custom decoder in
JSONField.

## DatabaseWrapper.init_connection_state#if:timezone_changed/if:not self.get_autocommit() {lead}
Commit after setting the time zone (see #17062)

## DatabaseWrapper.create_cursor#if:name/assign:cursor {lead}
In autocommit mode, the cursor will be used outside of a
transaction, hence use a holdable cursor.

## DatabaseWrapper.chunked_cursor#try {lead}
Get the current async task
Note that right now this is behind @async_unsafe, so this is
unreachable, but in future we'll start loosening this restriction.
For now, it's here so that every use of "threading" is
also async-compatible.

## DatabaseWrapper.chunked_cursor#if:current_task {lead}
Current task can be none even if the current_task call didn't error

## DatabaseWrapper.chunked_cursor#return {lead}
Use that and the thread ident to get a unique name

## DatabaseWrapper.chunked_cursor#return/arg:name {lead}
Avoid reusing name in other threads / tasks

## DatabaseWrapper.check_constraints {doc}

        Check constraints by setting them to immediate. Return them to deferred
        afterward.
        

## DatabaseWrapper.is_usable#try/with:self.connection.cursor() {lead}
Use a psycopg cursor directly, bypassing Django's utilities.
