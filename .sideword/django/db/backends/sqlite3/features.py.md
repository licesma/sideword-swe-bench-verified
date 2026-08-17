---
style: plain
---

## DatabaseFeatures.can_use_chunked_reads {lead}
SQLite cannot handle us only partially reading from a cursor's result set
and then writing the same rows to the database in another cursor. This
setting ensures we always read result sets fully into memory all in one
go.

## DatabaseFeatures.supports_stddev {doc}
Confirm support for STDDEV and related stats functions

        SQLite supports STDDEV as an extension package; so
        connection.ops.check_expression_support() can't unilaterally
        rule out support for STDDEV. We need to manually check
        whether the call works.
        
