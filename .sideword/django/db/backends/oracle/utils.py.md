---
style: plain
---

## <module>#if:int(Database.version.split('.', 1)[0]) >= 5 and (int(Database.version.split('.', 2)[1]) >= 1 or not hasattr(Database, 'UNICODE')) {lead}
Check whether cx_Oracle was compiled with the WITH_UNICODE option if cx_Oracle is pre-5.1. This will
also be True for cx_Oracle 5.1 and in Python 3.0. See #19606

## InsertIdVar {doc}

    A late-binding cursor variable that can be passed to Cursor.execute
    as a parameter, in order to receive the id of the row created by an
    insert statement.
    

## Oracle_datetime {doc}

    A datetime object, with an additional class attribute
    to tell cx_Oracle to save the microseconds too.
    
