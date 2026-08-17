---
style: plain
---

## READ_KWARG_TYPES {lead}
Specify allowed types for core write() keyword arguments.  Each entry
corresponds to the name of an argument and either a type (e.g. int) or a
list of types.  These get used in io.ascii.ui._validate_read_write_kwargs().
-  The commented-out kwargs are too flexible for a useful check
-  'list-list' is a special case for an iterable that is not a string.

## READ_KWARG_TYPES#key:guess {lead}
'table'

## READ_KWARG_TYPES#key:delimiter {lead}
'format'
'Reader'
'Inputter'
'Outputter'

## READ_KWARG_TYPES#key:data_start/item:int {trail}
CDS allows 'guess'

## READ_KWARG_TYPES#key:names {lead}
'data_Splitter'
'header_Splitter'

## WRITE_KWARG_TYPES {lead}
Specify allowed types for core write() keyword arguments.  Each entry
corresponds to the name of an argument and either a type (e.g. int) or a
list of types.  These get used in io.ascii.ui._validate_read_write_kwargs().
-  The commented-out kwargs are too flexible for a useful check
-  'list-list' is a special case for an iterable that is not a string.

## WRITE_KWARG_TYPES#key:format {lead}
'table'
'output'
