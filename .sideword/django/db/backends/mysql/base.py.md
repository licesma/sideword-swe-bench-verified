---
style: plain
---

## <module> {doc}

MySQL database backend for Django.

Requires mysqlclient: https://pypi.python.org/pypi/mysqlclient/
MySQLdb is supported for Python 2 only: http://sourceforge.net/projects/mysql-python


## <module>#import:.client {lead}
Some of these import MySQLdb, so import them after checking if it's installed.

## version {lead}
We want version (1, 2, 1, 'final', 2) or later. We can't just use
lexicographic ordering in this check because then (1, 2, 1, 'gamma')
inadvertently passes the version test.

## adapt_datetime_warn_on_aware_datetime#if:settings.USE_TZ and timezone.is_aware(value) {lead}
Remove this function and rely on the default adapter in Django 2.0.

## adapt_datetime_warn_on_aware_datetime#if:settings.USE_TZ and timezone.is_aware(value)/assign:value {lead}
This doesn't account for the database connection's timezone,
which isn't known. (That's why this adapter is deprecated.)

## django_conversions {lead}
MySQLdb-1.2.1 returns TIME columns as timedelta -- they are more like
timedelta in terms of actual behavior as they are signed and include days --
and Django expects time, so we still need to override that. We also need to
add special handling for SafeText and SafeBytes as MySQLdb's type
checking is too tight to catch those (see Django ticket #6052).

## server_version_re {lead}
This should match the numerical portion of the version numbers (we can treat
versions like 5.0.24 and 5.0.24a as the same).

## CursorWrapper {lead}
MySQLdb-1.2.1 and newer automatically makes use of SHOW WARNINGS on
MySQL-4.1 and newer, so the MysqlDebugWrapper is unnecessary. Since the
point is to raise Warnings as exceptions, this can be done with the Python
warning module, and this is setup when the connection is created, and the
standard backend_utils.CursorDebugWrapper can be used. Also, using sql_mode
TRADITIONAL will automatically cause most warnings to be treated as errors.

## CursorWrapper {doc}

    A thin wrapper around MySQLdb's normal cursor class so that we can catch
    particular exception instances and reraise them with the right types.

    Implemented as a wrapper, rather than a subclass, so that we aren't stuck
    to the particular underlying representation returned by Connection.cursor().
    

## CursorWrapper.execute#try/return {lead}
args is None means no string interpolation

## CursorWrapper.execute#try/except:Database.OperationalError/if:e.args[0] in self.codes_for_integrityerror {lead}
Map some error codes to IntegrityError, since they seem to be
misclassified and Django would prefer the more logical place.

## CursorWrapper.executemany#try/except:Database.OperationalError/if:e.args[0] in self.codes_for_integrityerror {lead}
Map some error codes to IntegrityError, since they seem to be
misclassified and Django would prefer the more logical place.

## CursorWrapper.__exit__#call:self.close {lead}
Ticket #17671 - Close instead of passing thru to avoid backend
specific behavior.

## DatabaseWrapper._data_types {lead}
This dictionary maps Field objects to their associated MySQL column
types, as strings. Column-type strings can contain format strings; they'll
be interpolated against the values of Field.__dict__ before being output.
If a column type is set to None, it won't be included in the output.

## DatabaseWrapper.pattern_esc {lead}
The patterns below are used to generate SQL pattern lookup clauses when
the right-hand side of the lookup isn't a raw string (it might be an expression
or the result of a bilateral transformation).
In those cases, special characters for LIKE operators (e.g. \, *, _) should be
escaped on database side.

Note: we use str.format() here for readability as '%' is used as a wildcard for
the LIKE operator.

## DatabaseWrapper.client_class {lead}
Classes instantiated in __init__().

## DatabaseWrapper.get_connection_params#assign:kwargs['client_flag'] {lead}
We need the number of potentially affected rows after an
"UPDATE", not the number of changed rows.

## DatabaseWrapper.init_connection_state#if:self.features.is_sql_auto_is_null_enabled/with:self.cursor()/call:cursor.execute {lead}
SQL_AUTO_IS_NULL controls whether an AUTO_INCREMENT column on
a recently inserted row will return when the field is tested
for NULL. Disabling this brings this aspect of MySQL in line
with SQL standards.

## DatabaseWrapper.disable_constraint_checking {doc}

        Disables foreign key checks, primarily for use in adding rows with forward references. Always returns True,
        to indicate constraint checks need to be re-enabled.
        

## DatabaseWrapper.enable_constraint_checking {doc}

        Re-enable foreign key checks after they have been disabled.
        

## DatabaseWrapper.enable_constraint_checking#assign:self.needs_rollback, needs_rollback {lead}
Override needs_rollback in case constraint_checks_disabled is
nested inside transaction.atomic.

## DatabaseWrapper.check_constraints {doc}

        Checks each table name in `table_names` for rows with invalid foreign
        key references. This method is intended to be used in conjunction with
        `disable_constraint_checking()` and `enable_constraint_checking()`, to
        determine if rows with invalid references were entered while constraint
        checks were off.

        Raises an IntegrityError on the first invalid foreign key reference
        encountered (if any) and provides detailed information about the
        invalid reference in the error message.

        Backends can override this method if they can more directly apply
        constraint checking (e.g. via "SET CONSTRAINTS ALL IMMEDIATE")
        
