---
style: plain
---

## <module> {doc}

Constants specific to the SQL storage portion of the ORM.


## QUERY_TERMS {lead}
Valid query types (a set is used for speedy lookups). These are (currently)
considered SQL-specific; other storage systems may choose to use different
lookup types.

## GET_ITERATOR_CHUNK_SIZE {lead}
Size of each "chunk" for get_iterator calls.
Larger values are slightly faster at the expense of more storage space.

## MULTI {lead~1}
Namedtuples for sql.* internal use.

## MULTI {lead~2}
How many results to expect from a cursor.execute call

## INNER {lead}
SQL join types.
