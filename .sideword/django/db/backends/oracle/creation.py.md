---
style: plain
---

## DatabaseCreation._maindb_connection {doc}

        This is analogous to other backends' `_nodb_connection` property,
        which allows access to an "administrative" connection which can
        be used to manage the test databases.
        For Oracle, the only connection that can be used for that purpose
        is the main (non-test) connection.
        

## DatabaseCreation._create_test_db#if:self._test_database_create()/try/except:Exception/if:keepdb {lead}
if we want to keep the db, then no need to do any of the below,
just return and skip it all.

## DatabaseCreation._create_test_db#if:self._test_database_create()/try/except:Exception/if:autoclobber or confirm == 'yes'/try~1/except:DatabaseError/if:'ORA-29857' in str(e)/else/call:sys.stderr.write {lead}
Ran into a database error that isn't about leftover objects in the tablespace

## DatabaseCreation._create_test_db#call:self._maindb_connection.close {trail}
done with main user -- test user and tablespaces created

## DatabaseCreation._switch_to_test_user {doc}

        Oracle doesn't have the concept of separate databases under the same user.
        Thus, we use a separate user (see _create_test_db). This method is used
        to switch to that user. We will need the main user again for clean-up when
        we end testing, so we keep its credentials in SAVED_USER/SAVED_PASSWORD
        entries in the settings dict.
        

## DatabaseCreation.set_as_test_mirror {doc}

        Set this database up to be used in testing as a mirror of a primary database
        whose settings are given
        

## DatabaseCreation._handle_objects_preventing_db_destruction#call:print~1 {lead}
There are objects in the test tablespace which prevent dropping it
The easy fix is to drop the test user -- but are we allowed to do so?

## DatabaseCreation._destroy_test_db {doc}

        Destroy a test database, prompting the user for confirmation if the
        database already exists. Returns the name of the test database created.
        

## DatabaseCreation._destroy_test_db#call:time.sleep/arg:1 {trail}
To avoid "database is being accessed by other users" errors.

## DatabaseCreation._execute_test_db_creation#assign:acceptable_ora_err {lead}
Ignore "tablespace already exists" error when keepdb is on.

## DatabaseCreation._create_test_user#assign:acceptable_ora_err {lead}
Ignore "user already exists" error when keepdb is on

## DatabaseCreation._create_test_user#if:not success and self._test_settings_get('PASSWORD') is None {lead}
If the password was randomly generated, change the user accordingly.

## DatabaseCreation._create_test_user#assign:extra {lead}
Most test-suites can be run without the create-view privilege. But some need it.

## DatabaseCreation._execute_allow_fail_statements {doc}

        Execute statements which are allowed to fail silently if the Oracle
        error code given by `acceptable_ora_err` is raised. Return True if the
        statements execute without an exception, or False otherwise.
        

## DatabaseCreation._execute_allow_fail_statements#try/assign:allow_quiet_fail {lead}
Statement can fail when acceptable_ora_err is not None

## DatabaseCreation._test_settings_get {doc}

        Return a value from the test settings dict,
        or a given default,
        or a prefixed entry from the main settings dict
        

## DatabaseCreation._test_database_passwd#if:password is None and self._test_user_create()/assign:password {lead}
Oracle passwords are limited to 30 chars and can't contain symbols.

## DatabaseCreation._get_test_db_name {doc}

        We need to return the 'production' DB name to get the test DB creation
        machinery to work. This isn't a great deal in this case because DB
        names as handled by Django haven't real counterparts in Oracle.
        
