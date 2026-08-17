---
style: plain
---

## CursorWrapper.__exit__#try {lead}
Close instead of passing through to avoid backend-specific behavior
(#17671). Catch errors liberally because errors in cleanup code
aren't useful.

## CursorWrapper.callproc {lead}
The following methods cannot be implemented in __getattr__, because the
code must run when the method is invoked, not just when it is accessed.

## CursorWrapper.callproc#if:kparams is not None and not self.db.features.supports_callproc_kwargs {lead}
Keyword parameters for callproc aren't supported in PEP 249, but the
database driver may support them (e.g. cx_Oracle).

## CursorWrapper._execute#with:self.db.wrap_database_errors/if:params is None/return {lead}
params default might be backend specific.

## CursorDebugWrapper.execute {lead}
XXX callproc isn't instrumented at this time.

## CursorDebugWrapper.debug_sql#try/finally/try/except:TypeError/assign:times {lead}
params could be an iterator.

## typecast_date {lead}
\##############################################
Converters from database (string) to Python #
\##############################################

## typecast_date#return {trail}
return None if s is null

## typecast_time {trail}
does NOT store time zone information

## typecast_time#if:'.' in seconds {trail}
check whether seconds have a fractional part

## typecast_timestamp {trail}
does NOT store time zone information

## typecast_timestamp#if:not s {lead}
"2005-07-29 15:48:00.590358-05"
"2005-07-29 09:56:00-05"

## typecast_timestamp#if:'-' in t {lead}
Remove timezone information.

## typecast_timestamp#if:'.' in seconds {trail}
check whether seconds have a fractional part

## split_identifier {lead}
\##############################################
Converters from Python to database (string) #
\##############################################

## split_identifier {doc}

    Split an SQL identifier into a two element tuple of (namespace, name).

    The identifier could be a table, column, or sequence name might be prefixed
    by a namespace.
    

## truncate_name {doc}

    Shorten an SQL identifier to a repeatable mangled version with the given
    length.

    If a quote stripped name contains a namespace, e.g. USERNAME"."TABLE,
    truncate the table portion only.
    

## names_digest {doc}

    Generate a 32-bit digest of a set of arguments that can be used to shorten
    identifying names.
    

## format_number {doc}

    Format a number into a string with the requisite number of digits and
    decimal places.
    

## strip_quotes {doc}

    Strip quotes off of quoted table names to make them safe for use in index
    names, sequence names, etc. For example '"USER"."TABLE"' (an Oracle naming
    scheme) becomes 'USER"."TABLE'.
    
