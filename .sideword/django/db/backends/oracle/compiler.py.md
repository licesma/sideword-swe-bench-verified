---
style: plain
---

## SQLCompiler.as_sql {doc}

        Creates the SQL for this query. Returns the SQL string and list
        of parameters.  This is overridden from the original Query class
        to handle the additional SQL Oracle requires to emulate LIMIT
        and OFFSET.

        If 'with_limits' is False, any limit/offset information is not
        included in the query.
        

## SQLCompiler.as_sql#assign:do_offset {lead}
The `do_offset` flag indicates whether we need to construct
the SQL needed to use limit/offset with Oracle.

## SQLCompiler.as_sql#if:not do_offset/else/assign:high_where {lead}
Wrap the base query in an outer SELECT * with boundaries on
the "_RN" column.  This is the canonical way to emulate LIMIT
and OFFSET on Oracle.
