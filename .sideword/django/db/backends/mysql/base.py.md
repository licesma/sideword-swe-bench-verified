---
style: plain
---

## <module> {doc}

MySQL database backend for Django.

Requires mysqlclient: https://pypi.org/project/mysqlclient/


## <module>#import:.client {lead}
Some of these import MySQLdb, so import them after checking if it's installed.

## django_conversions {lead}
MySQLdb returns TIME columns as timedelta -- they are more like timedelta in
terms of actual behavior as they are signed and include days -- and Django
expects time.

## server_version_re {lead}
This should match the numerical portion of the version numbers (we can treat
versions like 5.0.24 and 5.0.24a as the same).

## CursorWrapper {doc}

    A thin wrapper around MySQLdb's normal cursor class that catches particular
    exception instances and reraises them with the correct types.

    Implemented as a wrapper, rather than a subclass, so that it isn't stuck
    to the particular underlying representation returned by Connection.cursor().
    

## CursorWrapper.codes_for_integrityerror#item:1048 {trail}
Column cannot be null

## CursorWrapper.codes_for_integrityerror#item:1690 {trail}
BIGINT UNSIGNED value is out of range

## CursorWrapper.codes_for_integrityerror#item:3819 {trail}
CHECK constraint is violated

## CursorWrapper.codes_for_integrityerror#item:4025 {trail}
CHECK constraint failed

## CursorWrapper.execute#try/return {lead}
args is None means no string interpolation

## CursorWrapper.execute#try/except:Database.OperationalError/if:e.args[0] in self.codes_for_integrityerror {lead}
Map some error codes to IntegrityError, since they seem to be
misclassified and Django would prefer the more logical place.

## CursorWrapper.executemany#try/except:Database.OperationalError/if:e.args[0] in self.codes_for_integrityerror {lead}
Map some error codes to IntegrityError, since they seem to be
misclassified and Django would prefer the more logical place.

## DatabaseWrapper.data_types {lead}
This dictionary maps Field objects to their associated MySQL column
types, as strings. Column-type strings can contain format strings; they'll
be interpolated against the values of Field.__dict__ before being output.
If a column type is set to None, it won't be included in the output.

## DatabaseWrapper._limited_data_types {lead}
For these data types:
- MySQL < 8.0.13 and MariaDB < 10.2.1 don't accept default values and
  implicitly treat them as nullable
- all versions of MySQL and MariaDB don't support full width database
  indexes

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

## DatabaseWrapper.get_connection_params#assign:options {lead}
Validate the transaction isolation level, if specified.

## DatabaseWrapper.get_new_connection#if:connection.encoders.get(bytes) is bytes {lead}
bytes encoder in mysqlclient doesn't work and was added only to
prevent KeyErrors in Django < 2.0. We can remove this workaround when
mysqlclient 2.1 becomes the minimal mysqlclient supported by Django.
See https://github.com/PyMySQL/mysqlclient/issues/489

## DatabaseWrapper.init_connection_state#if:self.features.is_sql_auto_is_null_enabled/call:assignments.append {lead}
SQL_AUTO_IS_NULL controls whether an AUTO_INCREMENT column on
a recently inserted row will return when the field is tested
for NULL. Disabling this brings this aspect of MySQL in line
with SQL standards.

## DatabaseWrapper.disable_constraint_checking {doc}

        Disable foreign key checks, primarily for use in adding rows with
        forward references. Always return True to indicate constraint checks
        need to be re-enabled.
        

## DatabaseWrapper.enable_constraint_checking {doc}

        Re-enable foreign key checks after they have been disabled.
        

## DatabaseWrapper.enable_constraint_checking#assign:self.needs_rollback, needs_rollback {lead}
Override needs_rollback in case constraint_checks_disabled is
nested inside transaction.atomic.

## DatabaseWrapper.check_constraints {doc}

        Check each table name in `table_names` for rows with invalid foreign
        key references. This method is intended to be used in conjunction with
        `disable_constraint_checking()` and `enable_constraint_checking()`, to
        determine if rows with invalid references were entered while constraint
        checks were off.
        

## DatabaseWrapper.data_type_check_constraints#if:self.features.supports_column_check_constraints/if:self.mysql_is_mariadb and self.mysql_version < (10, 4, 3)/assign:check_constraints['JSONField'] {lead}
MariaDB < 10.4.3 doesn't automatically use the JSON_VALID as
a check constraint.

## DatabaseWrapper.mysql_server_data#with:self.temporary_connection()/call:cursor.execute {lead}
Select some server variables and test if the time zone
definitions are installed. CONVERT_TZ returns NULL if 'UTC'
timezone isn't loaded into the mysql.time_zone table.
