---
style: plain
---

## <module> {doc}

Dummy database backend for Django.

Django uses this if the database ENGINE setting is empty (None or empty string).

Each of these API functions, except connection.close(), raises
ImproperlyConfigured.


## DatabaseWrapper._cursor {lead}
Override the base class implementations with null
implementations. Anything that tries to actually
do something raises complain; anything that tries
to rollback or undo something raises ignore.

## DatabaseWrapper.client_class {lead}
Classes instantiated in __init__().
