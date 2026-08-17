---
style: plain
---

## DatabaseCreation._maindb_connection {doc}

        This is analogous to other backends' `_nodb_connection` property,
        which allows access to an "administrative" connection which can
        be used to manage the test databases.
        For Oracle, the only connection that can be used for that purpose
        is the main (non-test) connection.
        

## DatabaseCreation._create_test_db#with:self._maindb_connection.cursor()/if:self._test_database_create()/try/except:Exception/if:'ORA-01543' not in str(e)/call:self.log {lead}
All errors except "tablespace already exists" cancel tests

## DatabaseCreation._create_test_db#with:self._maindb_connection.cursor()/if:self._test_database_create()/try/except:Exception/if:autoclobber or confirm == 'yes'/try~1/except:DatabaseError/if:'ORA-29857' in str(e)/else/call:self.log {lead}
Ran into a database error that isn't about leftover objects in the tablespace

## DatabaseCreation._create_test_db#with:self._maindb_connection.cursor()/if:self._test_user_create()/try/except:Exception/if:'ORA-01920' not in str(e)/call:self.log {lead}
All errors except "user already exists" cancel tests

## DatabaseCreation._create_test_db#call:self._maindb_connection.close {trail}
done with main user -- test user and tablespaces created

## DatabaseCreation._switch_to_test_user {doc}

        Switch to the user that's used for creating the test database.

        Oracle doesn't have the concept of separate databases under the same
        user, so a separate user is used; see _create_test_db(). The main user
        is also needed for cleanup when testing is completed, so save its
        credentials in the SAVED_USER/SAVED_PASSWORD key in the settings dict.
        

## DatabaseCreation.set_as_test_mirror {doc}

        Set this database up to be used in testing as a mirror of a primary
        database whose settings are given.
        

## DatabaseCreation._handle_objects_preventing_db_destruction#call:self.log {lead}
There are objects in the test tablespace which prevent dropping it
The easy fix is to drop the test user -- but are we allowed to do so?

## DatabaseCreation._destroy_test_db {doc}

        Destroy a test database, prompting the user for confirmation if the
        database already exists. Return the name of the test database created.
        

## DatabaseCreation._execute_test_db_creation#assign:acceptable_ora_err {lead}
Ignore "tablespace already exists" error when keepdb is on.

## DatabaseCreation._create_test_user#assign:acceptable_ora_err {lead}
Ignore "user already exists" error when keepdb is on

## DatabaseCreation._create_test_user#if:not success and self._test_settings_get('PASSWORD') is None {lead}
If the password was randomly generated, change the user accordingly.

## DatabaseCreation._create_test_user#for:object_type in ('VIEW', 'MATERIALIZED VIEW') {lead}
Most test suites can be run without "create view" and
"create materialized view" privileges. But some need it.

## DatabaseCreation._execute_allow_fail_statements {doc}

        Execute statements which are allowed to fail silently if the Oracle
        error code given by `acceptable_ora_err` is raised. Return True if the
        statements execute without an exception, or False otherwise.
        

## DatabaseCreation._execute_allow_fail_statements#try/assign:allow_quiet_fail {lead}
Statement can fail when acceptable_ora_err is not None

## DatabaseCreation._test_settings_get {doc}

        Return a value from the test settings dict, or a given default, or a
        prefixed entry from the main settings dict.
        

## DatabaseCreation._test_database_passwd#if:password is None and self._test_user_create()/assign:password {lead}
Oracle passwords are limited to 30 chars and can't contain symbols.

## DatabaseCreation._get_test_db_name {doc}

        Return the 'production' DB name to get the test DB creation machinery
        to work. This isn't a great deal in this case because DB names as
        handled by Django don't have real counterparts in Oracle.
        
