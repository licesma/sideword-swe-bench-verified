---
style: plain
---

## <module> {doc}

Oracle database backend for Django.

Requires cx_Oracle: https://oracle.github.io/python-cx_Oracle/


## _setup_environment#if:platform.system().upper().startswith('CYGWIN') {lead}
Cygwin requires some special voodoo to set the environment variables
properly so that Oracle will see them.

## <module>#call:_setup_environment/arg:[ ('NLS_LANG', '.AL32UTF8'), ('ORA_NCHAR_LITERAL_REPLACE', 'TRUE'), ]/item:('NLS_LANG', '.AL32UTF8') {lead}
Oracle takes client-side character set encoding from the environment.

## <module>#call:_setup_environment/arg:[ ('NLS_LANG', '.AL32UTF8'), ('ORA_NCHAR_LITERAL_REPLACE', 'TRUE'), ]/item:('ORA_NCHAR_LITERAL_REPLACE', 'TRUE') {lead}
This prevents Unicode from getting mangled by getting encoded into the
potentially non-Unicode database character set.

## <module>#import:.client {lead}
Some of these import cx_Oracle, so import them after checking if it's installed.

## wrap_oracle_errors#try/except:Database.DatabaseError/assign:x {lead}
cx_Oracle raises a cx_Oracle.DatabaseError exception with the
following attributes and values:
 code = 2091
 message = 'ORA-02091: transaction rolled back
           'ORA-02291: integrity constraint (TEST_DJANGOTEST.SYS
              _C00102056) violated - parent key not found'
           or:
           'ORA-00001: unique constraint (DJANGOTEST.DEFERRABLE_
              PINK_CONSTRAINT) violated
Convert that case to Django's IntegrityError exception.

## _UninitializedOperatorsDescriptor.__get__#if:instance is None {lead}
If connection.operators is looked up before a connection has been
created, transparently initialize connection.operators to avert an
AttributeError.

## _UninitializedOperatorsDescriptor.__get__#call:instance.cursor().close {lead}
Creating a cursor will initialize the operators.

## DatabaseWrapper.data_types {lead}
This dictionary maps Field objects to their associated Oracle column
types, as strings. Column-type strings can contain format strings; they'll
be interpolated against the values of Field.__dict__ before being output.
If a column type is set to None, it won't be included in the output.

Any format strings starting with "qn_" are quoted before being used in the
output (the "qn_" prefix is stripped before the lookup is performed.

## DatabaseWrapper._limited_data_types {lead}
Oracle doesn't support a database index on these columns.

## DatabaseWrapper.pattern_esc {lead}
The patterns below are used to generate SQL pattern lookup clauses when
the right-hand side of the lookup isn't a raw string (it might be an expression
or the result of a bilateral transformation).
In those cases, special characters for LIKE operators (e.g. \, %, _)
should be escaped on the database side.

Note: we use str.format() here for readability as '%' is used as a wildcard for
the LIKE operator.

## DatabaseWrapper.client_class {lead}
Classes instantiated in __init__().

## DatabaseWrapper.init_connection_state#call:cursor.execute~1 {lead}
Set the territory first. The territory overrides NLS_DATE_FORMAT
and NLS_TIMESTAMP_FORMAT to the territory default. When all of
these are set in single statement it isn't clear what is supposed
to happen.

## DatabaseWrapper.init_connection_state#call:cursor.execute~2 {lead}
Set Oracle date to ANSI date format.  This only needs to execute
once when we create a new connection. We also set the Territory
to 'AMERICA' which forces Sunday to evaluate to a '1' in
TO_CHAR().

## DatabaseWrapper.init_connection_state#if:'operators' not in self.__dict__/assign:cursor {lead}
Ticket #14149: Check whether our LIKE implementation will
work for this connection or we need to fall back on LIKEC.
This check is performed only once per DatabaseWrapper
instance per thread, since subsequent connections will use
the same settings.

## DatabaseWrapper.init_connection_state#if:not self.get_autocommit() {lead}
Ensure all changes are preserved even when AUTOCOMMIT is False.

## DatabaseWrapper._savepoint_commit {lead}
Oracle doesn't support releasing savepoints. But we fake them when query
logging is enabled to keep query counts consistent with other backends.

## DatabaseWrapper.check_constraints {doc}

        Check constraints by setting them to immediate. Return them to deferred
        afterward.
        

## OracleParam {doc}

    Wrapper object for formatting parameters for Oracle. If the string
    representation of the value is large enough (greater than 4000 characters)
    the input size needs to be set as CLOB. Alternatively, if the parameter
    has an `input_size` attribute, then the value of the `input_size` attribute
    will be used instead. Otherwise, no input size will be set for the
    parameter when executing the query.
    

## OracleParam.__init__#if:settings.USE_TZ and (isinstance(param, datetime.datetime) and not isinstance(param, Oracle_datetime)) {lead}
With raw SQL queries, datetimes can reach this function
without being converted by DateTimeField.get_db_prep_value.

## OracleParam.__init__#if:param is True {lead}
Oracle doesn't recognize True and False correctly.

## OracleParam.__init__#if:hasattr(param, 'bind_parameter')/else/assign:self.force_bytes {lead}
To transmit to the database, we need Unicode if supported
To get size right, we must consider bytes.

## OracleParam.__init__#if:hasattr(param, 'bind_parameter')/else/if:isinstance(self.force_bytes, str)/assign:string_size {lead}
We could optimize by only converting up to 4000 bytes here

## OracleParam.input_size {lead}
If parameter has `input_size` attribute, use that.

## OracleParam.__init__#if:hasattr(param, 'input_size')/elif:string_size > 4000/assign:self.input_size {lead}
Mark any string param greater than 4000 characters as a CLOB.

## VariableWrapper {doc}

    An adapter class for cursor variables that prevents the wrapped object
    from being converted into a string when used to instantiate an OracleParam.
    This can be used generally for any other object that should be passed into
    Cursor.execute as-is.
    

## FormatStylePlaceholderCursor {doc}

    Django uses "format" (e.g. '%s') style placeholders, but Oracle uses ":var"
    style. This fixes it -- but note that if you want to use a literal "%s" in
    a query, you'll need to use "%%s".
    

## FormatStylePlaceholderCursor._output_type_handler {doc}

        Called for each db column fetched from cursors. Return numbers as the
        appropriate Python type.
        

## FormatStylePlaceholderCursor._output_type_handler#if:defaultType == Database.NUMBER/if:scale == -127/if:precision == 0/assign:outconverter {lead}
NUMBER column: decimal-precision floating point.
This will normally be an integer from a sequence,
but it could be a decimal value.

## FormatStylePlaceholderCursor._output_type_handler#if:defaultType == Database.NUMBER/if:scale == -127/if:precision == 0/else/assign:outconverter {lead}
FLOAT column: binary-precision floating point.
This comes from FloatField columns.

## FormatStylePlaceholderCursor._output_type_handler#if:defaultType == Database.NUMBER/if:scale == -127/elif:precision > 0/assign:outconverter {lead}
NUMBER(p,s) column: decimal-precision fixed point.
This comes from IntegerField and DecimalField columns.

## FormatStylePlaceholderCursor._output_type_handler#if:defaultType == Database.NUMBER/if:scale == -127/else/assign:outconverter {lead}
No type information. This normally comes from a
mathematical expression in the SELECT list. Guess int
or Decimal based on whether it has a decimal point.

## FormatStylePlaceholderCursor._guess_input_sizes#if:hasattr(params_list[0], 'keys') {lead}
Try dict handling; if that fails, treat as sequence

## FormatStylePlaceholderCursor._guess_input_sizes#if:hasattr(params_list[0], 'keys')/else/assign:sizes {lead}
It's not a list of dicts; it's a list of sequences

## FormatStylePlaceholderCursor._param_generator#if:hasattr(params, 'items') {lead}
Try dict handling; if that fails, treat as sequence

## FormatStylePlaceholderCursor._fix_for_params#if:query.endswith(';') or query.endswith('/') {lead}
cx_Oracle wants no trailing ';' for SQL statements.  For PL/SQL, it
it does want a trailing ';' but not a trailing '/'.  However, these
characters must be included in the original query in case the query
is being passed to SQL*Plus.

## FormatStylePlaceholderCursor._fix_for_params#if:params is None/elif:hasattr(params, 'keys')/assign:args {lead}
Handle params as dict

## FormatStylePlaceholderCursor._fix_for_params#if:params is None/elif:unify_by_values and params/assign:params_dict {lead}
Handle params as a dict with unified query parameters by their
values. It can be used only in single query execute() because
executemany() shares the formatted query with each of the params
list. e.g. for input params = [0.75, 2, 0.75, 'sth', 0.75]
params_dict = {0.75: ':arg0', 2: ':arg1', 'sth': ':arg2'}
args = [':arg0', ':arg1', ':arg0', ':arg2', ':arg0']
params = {':arg0': 0.75, ':arg1': 2, ':arg2': 'sth'}

## FormatStylePlaceholderCursor._fix_for_params#if:params is None/else/assign:args {lead}
Handle params as sequence

## FormatStylePlaceholderCursor.executemany#if:not params/return {lead}
No params given, nothing to do

## FormatStylePlaceholderCursor.executemany#assign:params_iter {lead}
uniform treatment for sequences and iterables

## FormatStylePlaceholderCursor.executemany#assign:formatted {lead}
we build a list of formatted params; as we're going to traverse it
more than once, we can't make it lazy by using a generator

## FormatStylePlaceholderCursor.close#try/except:Database.InterfaceError/pass {lead}
already closed
