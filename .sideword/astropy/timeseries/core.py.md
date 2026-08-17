---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## autocheck_required_columns {doc}

    This is a decorator that ensures that the table contains specific
    methods indicated by the _required_columns attribute. The aim is to
    decorate all methods that might affect the columns in the table and check
    for consistency after the methods have been run.
    

## BaseTimeSeries._required_columns_relax {lead}
If _required_column_relax is True, we don't require the columns to be
present but we do require them to be the correct ones IF present. Note
that this is a temporary state - as soon as the required columns
are all present, we toggle this to False
