---
style: plain
---

## DatabaseCreation._execute_create_test_db#try/if:keepdb and self._database_exists(cursor, parameters['dbname'])/return {lead}
If the database should be kept and it already exists, don't
try to create a new one.

## DatabaseCreation._execute_create_test_db#try/except:Exception/if:getattr(e.__cause__, 'pgcode', '') != errorcodes.DUPLICATE_DATABASE/call:self.log {lead}
All errors except "database already exists" cancel tests.

## DatabaseCreation._execute_create_test_db#try/except:Exception/if:getattr(e.__cause__, 'pgcode', '') != errorcodes.DUPLICATE_DATABASE/elif:not keepdb/raise {lead}
If the database should be kept, ignore "database already
exists".

## DatabaseCreation._clone_test_db#call:self.connection.close {lead}
CREATE DATABASE ... WITH TEMPLATE ... requires closing connections
to the template database.
