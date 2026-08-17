---
style: plain
---

## <module> {doc}
Database cache backend.

## Options {doc}
A class that will quack like a Django model _meta class.

    This allows cache operations to be controlled by the router
    

## DatabaseCache.get {lead}
This class uses cursors provided by the database connection. This means
it reads expiration values as aware or naive datetimes, depending on the
value of USE_TZ and whether the database supports time zones. The ORM's
conversion and adaptation infrastructure is then used to avoid comparing
aware and naive datetimes accidentally.

## DatabaseCache._base_set#with:connection.cursor()/if:six.PY3 {lead}
The DB column is expecting a string, so make sure the value is a
string, not bytes. Refs #19274.

## DatabaseCache._base_set#with:connection.cursor()/try/with:transaction.atomic(using=db) {lead}
Note: typecasting for datetimes is needed by some 3rd party
database backends. All core backends work without typecasting,
so be careful about changes here - test suite will NOT pick
regressions.

## DatabaseCache._base_set#with:connection.cursor()/try/except:DatabaseError/return {lead}
To be threadsafe, updates/inserts are allowed to fail silently
