---
style: plain
---

## SQLCompiler.select {lead}
The select, klass_info, and annotations are needed by QuerySet.iterator()
these are set as a side-effect of executing the query. Note that we calculate
separately a list of extra select columns needed for grammatical correctness
of the query, but these columns are not included in self.select.

## SQLCompiler.pre_sql_setup {doc}

        Does any necessary class setup immediately prior to producing SQL. This
        is for things that can't necessarily be done in __init__ because we
        might not have all the pieces in place at that time.
        

## SQLCompiler.get_group_by {doc}

        Returns a list of 2-tuples of form (sql, params).

        The logic of what exactly the GROUP BY clause contains is hard
        to describe in other words than "if it passes the test suite,
        then it is correct".
        

## SQLCompiler.get_group_by#param:self {post}
Some examples:
    SomeModel.objects.annotate(Count('somecol'))
    GROUP BY: all fields of the model

   SomeModel.objects.values('name').annotate(Count('somecol'))
   GROUP BY: name

   SomeModel.objects.annotate(Count('somecol')).values('name')
   GROUP BY: all cols of the model

   SomeModel.objects.values('name', 'pk').annotate(Count('somecol')).values('pk')
   GROUP BY: name, pk

   SomeModel.objects.values('name').annotate(Count('somecol')).values('pk')
   GROUP BY: name, pk

In fact, the self.query.group_by is the minimal set to GROUP BY. It
can't be ever restricted to a smaller set, but additional columns in
HAVING, ORDER BY, and SELECT clauses are added to it. Unfortunately
the end result is that it is impossible to force the query to have
a chosen GROUP BY clause - you can almost do this by using the form:
    .values(*wanted_cols).annotate(AnAggregate())
but any later annotations, extra selects, values calls that
refer some column outside of the wanted_cols, order_by, or even
filter calls can alter the GROUP BY clause.

## SQLCompiler.get_group_by#if:self.query.group_by is None {lead}
The query.group_by is either None (no GROUP BY at all), True
(group by select fields), or a list of expressions to be added
to the group by.

## SQLCompiler.get_group_by#if:self.query.group_by is not True/for:expr in self.query.group_by {lead}
If the group by is set to a list (by .values() call most likely),
then we need to add everything in it to the GROUP BY clause.
Backwards compatibility hack for setting query.group_by. Remove
when  we have public API way of forcing the GROUP BY clause.
Converts string references to expressions.

## SQLCompiler.get_group_by#for:expr, _, _ in select {lead}
Note that even if the group_by is set, it is only the minimal
set to group by. So, we need to add cols in select, order_by, and
having into the select in any case.

## SQLCompiler.get_group_by#for:expr, (sql, params, is_ref) in order_by/if:is_ref {lead}
We can skip References to select clause, as all expressions in
the select clause are already part of the group by.

## SQLCompiler.collapse_group_by#if:self.connection.features.allows_group_by_pk {lead}
If the DB can group by primary key, then group by the primary key of
query's main model. Note that for PostgreSQL the GROUP BY clause must
include the primary key of every table, but for MySQL it is enough to
have the main table's primary key.

## SQLCompiler.collapse_group_by#if:self.connection.features.allows_group_by_pk/assign:pk {lead}
The logic here is: if the main model's primary key is in the
query, then set new_expressions to that field. If that happens,
then also add having expressions to group by.

## SQLCompiler.collapse_group_by#if:self.connection.features.allows_group_by_pk/for:expr in expressions/if:getattr(expr, 'target', None) == self.query.model._meta.pk and getattr(expr, 'alias', None) == self.query.tables[0] {lead}
Is this a reference to query's base table primary key? If the
expression isn't a Col-like, then skip the expression.

## SQLCompiler.collapse_group_by#if:self.connection.features.allows_group_by_pk/if:pk/assign:expressions {lead}
MySQLism: Columns in HAVING clause must be added to the GROUP BY.

## SQLCompiler.collapse_group_by#if:self.connection.features.allows_group_by_pk/elif:self.connection.features.allows_group_by_selected_pks/assign:pks {lead}
Filter out all expressions associated with a table's primary key
present in the grouped columns. This is done by identifying all
tables that have their primary key included in the grouped
columns and removing non-primary key columns referring to them.

## SQLCompiler.get_select {doc}

        Returns three values:
        - a list of 3-tuples of (expression, (sql, params), alias)
        - a klass_info structure,
        - a dictionary of annotations

        The (sql, params) is what the expression will produce, and alias is the
        "AS alias" for the column (possibly None).

        The klass_info structure contains the following information:
        - Which model to instantiate
        - Which columns for that model are present in the query (by
          position of the select clause).
        - related_klass_infos: [f, klass_info] to descent into

        The annotations is a dictionary of {'attname': column position} values.
        

## SQLCompiler.get_select#for:col in self.query.select {lead}
self.query.select is a special case. These columns never go to
any model.

## SQLCompiler.get_select#for:col, alias in select/try/except:EmptyResultSet/assign:sql, params {lead}
Select a predicate that's always False.

## SQLCompiler.get_order_by {doc}

        Returns a list of 2-tuples of form (expr, (sql, params, is_ref)) for the
        ORDER BY clause.

        The order_by clause can alter the select clause (for example it
        can add aliases to clauses that do not yet have one, or it can
        add totally new select clauses).
        

## SQLCompiler.get_order_by#for:pos, field in enumerate(ordering)/if:field == '?' {trail}
random

## SQLCompiler.get_order_by#for:pos, field in enumerate(ordering)/if:col in self.query.annotation_select/call:order_by.append {lead}
Reference to expression in SELECT clause

## SQLCompiler.get_order_by#for:pos, field in enumerate(ordering)/if:col in self.query.annotations/call:order_by.append {lead}
References to an expression which is masked out of the SELECT clause

## SQLCompiler.get_order_by#for:pos, field in enumerate(ordering)/if:'.' in field/assign:table, col {lead}
This came in through an extra(order_by=...) addition. Pass it
on verbatim.

## SQLCompiler.get_order_by#for:pos, field in enumerate(ordering)/if:not self.query._extra or col not in self.query._extra/call:order_by.extend {lead}
'col' is of the form 'field' or 'field1__field2' or
'-field1__field2__field', etc.

## SQLCompiler.get_order_by#for:expr, is_ref in order_by/assign:without_ordering {lead}
Don't add the same column twice, but the order direction is
not taken into account so we strip it. When this entire method
is refactored into expressions, then we can check each part as we
generate it.

## SQLCompiler.quote_name_unless_alias {doc}

        A wrapper around connection.ops.quote_name that doesn't quote aliases
        for table names. This avoids problems with some SQL dialects that treat
        quoted strings specially (e.g. PostgreSQL).
        

## SQLCompiler.as_sql {doc}

        Creates the SQL for this query. Returns the SQL string and list of
        parameters.

        If 'with_limits' is False, any limit/offset information is not included
        in the query.
        

## SQLCompiler.as_sql#try/assign:from_, f_params {lead}
This must come after 'select', 'ordering', and 'distinct' -- see
docstring of get_from_clause() for details.

## SQLCompiler.as_sql#try/if:self.query.select_for_update and self.connection.features.has_select_for_update/if:nowait and not self.connection.features.has_select_for_update_nowait {lead}
If it's a NOWAIT/SKIP LOCKED query but the backend doesn't
support it, raise a DatabaseError to prevent a possible
deadlock.

## SQLCompiler.as_sql#try/finally/call:self.query.reset_refcounts {lead}
Finally do cleanup - get rid of the joins we created above.

## SQLCompiler.get_default_columns {doc}

        Computes the default columns for selecting every field in the base
        model. Will sometimes be called to pull in related models (e.g. via
        select_related), in which case "opts" and "start_alias" will be given
        to provide a starting point for the traversal.

        Returns a list of strings, quoted appropriately for use in SQL
        directly, as well as a set of aliases used in the select statement (if
        'as_pairs' is True, returns a list of (alias, col_name) pairs instead
        of strings as the first component and None as the second component).
        

## SQLCompiler.get_default_columns#assign:seen_models {lead}
The 'seen_models' is used to optimize checking the needed parent
alias for a given field. This also includes None -> start_alias to
be used by local fields.

## SQLCompiler.get_default_columns#for:field in opts.concrete_fields/if:model == opts.model {lead}
A proxy model will have a different model and concrete_model. We
will assign None if the field belongs to this model.

## SQLCompiler.get_default_columns#for:field in opts.concrete_fields/if:from_parent and model is not None and issubclass( from_parent._meta.concrete_model, model._meta.concrete_model)/continue {lead}
Avoid loading data for already loaded parents.
We end up here in the case select_related() resolution
proceeds from parent model to child model. In that case the
parent model data is already present in the SELECT clause,
and we want to avoid reloading the same data again.

## SQLCompiler.get_distinct {doc}

        Returns a quoted list of fields to use in DISTINCT ON part of the query.

        Note that this method can alter the tables in the query, and thus it
        must be called before get_from_clause().
        

## SQLCompiler.find_ordering_name {doc}

        Returns the table alias (the name might be ambiguous, the alias will
        not be) and column name for ordering by the given 'name' parameter.
        The 'name' is of the form 'field1__field2__...__fieldN'.
        

## SQLCompiler.find_ordering_name#if:field.is_relation and opts.ordering and getattr(field, 'attname', None) != name {lead}
If we get to this point and the field is a relation to another model,
append the default ordering for that model unless the attribute name
of the field is specified.

## SQLCompiler.find_ordering_name#if:field.is_relation and opts.ordering and getattr(field, 'attname', None) != name/if:not already_seen {lead}
Firstly, avoid infinite loops.

## SQLCompiler._setup_joins {doc}

        A helper method for get_order_by and get_distinct.

        Note that get_ordering and get_distinct must produce same target
        columns on same input, as the prefixes of get_ordering and get_distinct
        must match. Executing SQL where this is not true is an error.
        

## SQLCompiler.get_from_clause {doc}

        Returns a list of strings that are joined together to go after the
        "FROM" part of the query, as well as a list any extra parameters that
        need to be included. Sub-classes, can override this to create a
        from-clause via a "select".

        This should only be called after any SQL construction methods that
        might change the tables we need. This means the select columns,
        ordering and distinct must be done first.
        

## SQLCompiler.get_from_clause#for:alias in self.query.tables/try/except:KeyError/continue {lead}
Extra tables can end up in self.tables, but not in the
alias_map if they aren't in a join. That's OK. We skip them.

## SQLCompiler.get_from_clause#for:t in self.query.extra_tables/if:alias not in self.query.alias_map or self.query.alias_refcount[alias] == 1 {lead}
Only add the alias if it's not already present (the table_alias()
call increments the refcount, so an alias refcount of one means
this is the only reference).

## SQLCompiler.get_related_selections {doc}

        Fill in the information needed for a select_related query. The current
        depth is measured as the number of connections away from the root model
        (for example, cur_depth=1 means we are looking at models with direct
        connections to the root model).
        

## SQLCompiler.get_related_selections#if:not restricted and self.query.max_depth and cur_depth > self.query.max_depth/return {lead}
We've recursed far enough; bail out.

## SQLCompiler.get_related_selections#assign:fields_found {lead}
Setup for the case when only particular related fields should be
included in the related selection.

## SQLCompiler.get_related_selections#for:f in opts.fields/if:restricted/if:not f.is_relation/if:next or f.name in requested {lead}
If a non-related field is used like a relation,
or if a single non-relational field is given.

## SQLCompiler.deferred_to_columns {doc}

        Converts the self.deferred_loading data structure to mapping of table
        names to sets of column names which are to be loaded. Returns the
        dictionary.
        

## SQLCompiler.results_iter {doc}

        Returns an iterator over the results from executing this query.
        

## SQLCompiler.has_results {doc}

        Backends (e.g. NoSQL) can override this in order to use optimized
        versions of "query has any results."
        

## SQLCompiler.has_results#call:self.query.add_extra {lead}
This is always executed on a query clone, so we can modify self.query

## SQLCompiler.execute_sql {doc}

        Run the query against the database and returns the result(s). The
        return value is a single data item if result_type is SINGLE, or an
        iterator over the results if the result_type is MULTI.

        result_type is either MULTI (use fetchmany() to retrieve all rows),
        SINGLE (only retrieve a single row), or None. In this last case, the
        cursor is returned if any query is executed, since it's used by
        subclasses such as InsertQuery). It's possible, however, that no query
        is needed, as the filters describe an empty set. In that case, None is
        returned, to avoid any unnecessary database interaction.
        

## SQLCompiler.execute_sql#if:result_type == CURSOR/return {lead}
Caller didn't specify a result_type, so just give them back the
cursor to process (and close).

## SQLCompiler.execute_sql#if:result_type == SINGLE/try/finally/call:cursor.close {lead}
done with the cursor

## SQLCompiler.execute_sql#if:not self.connection.features.can_use_chunked_reads/try/return {lead}
If we are using non-chunked reads, we return the same data
structure as normally, but ensure it is all read into memory
before going any further.

## SQLCompiler.execute_sql#if:not self.connection.features.can_use_chunked_reads/try/finally/call:cursor.close {lead}
done with the cursor

## SQLInsertCompiler.field_as_sql {doc}

        Take a field and a value intended to be saved on that field, and
        return placeholder SQL and accompanying params. Checks for raw values,
        expressions and fields with get_placeholder() defined in that order.

        When field is None, the value is considered raw and is used as the
        placeholder, with no corresponding parameters returned.
        

## SQLInsertCompiler.field_as_sql#if:field is None/assign:sql, params {lead}
A field value of None means the value is raw.

## SQLInsertCompiler.field_as_sql#if:field is None/elif:hasattr(val, 'as_sql')/assign:sql, params {lead}
This is an expression, let's compile it.

## SQLInsertCompiler.field_as_sql#if:field is None/elif:hasattr(field, 'get_placeholder')/assign:sql, params {lead}
Some fields (e.g. geo fields) need special munging before
they can be inserted.

## SQLInsertCompiler.field_as_sql#if:field is None/else/assign:sql, params {lead}
Return the common case for the placeholder

## SQLInsertCompiler.field_as_sql#assign:params {lead}
The following hook is only used by Oracle Spatial, which sometimes
needs to yield 'NULL' and [] as its placeholder and params instead
of '%s' and [None]. The 'NULL' placeholder is produced earlier by
OracleOperations.get_geom_placeholder(). The following line removes
the corresponding None parameter. See ticket #10888.

## SQLInsertCompiler.prepare_value {doc}

        Prepare a value to be used in a query by resolving it if it is an
        expression and otherwise calling the field's get_db_prep_save().
        

## SQLInsertCompiler.prepare_value#if:hasattr(value, 'resolve_expression')/if:value.contains_column_references {lead}
Don't allow values containing Col expressions. They refer to
existing columns on a row, but in the case of insert the row
doesn't exist yet.

## SQLInsertCompiler.pre_save_val {doc}

        Get the given field's value off the given obj. pre_save() is used for
        things like auto_now on DateTimeField. Skip it if this is a raw query.
        

## SQLInsertCompiler.assemble_as_sql {doc}

        Take a sequence of N fields and a sequence of M rows of values,
        generate placeholder SQL and parameters for each field and value, and
        return a pair containing:
         * a sequence of M rows of N SQL placeholder strings, and
         * a sequence of M rows of corresponding parameter values.

        Each placeholder string may contain any number of '%s' interpolation
        strings, and each parameter row will contain exactly as many params
        as the total number of '%s's in the corresponding placeholder row.
        

## SQLInsertCompiler.assemble_as_sql#assign:rows_of_fields_as_sql {lead}
list of (sql, [params]) tuples for each object to be saved
Shape: [n_objs][n_fields][2]

## SQLInsertCompiler.assemble_as_sql#assign:sql_and_param_pair_rows {lead}
tuple like ([sqls], [[params]s]) for each object to be saved
Shape: [n_objs][2][n_fields]

## SQLInsertCompiler.assemble_as_sql#assign:placeholder_rows, param_rows {lead}
Extract separate lists for placeholders and params.
Each of these has shape [n_objs][n_fields]

## SQLInsertCompiler.assemble_as_sql#assign:param_rows {lead}
Params for each field are still lists, and need to be flattened.

## SQLInsertCompiler.as_sql#assign:qn {lead}
We don't need quote_name_unless_alias() here, since these are all
going to be column names (so we can avoid the extra overhead).

## SQLInsertCompiler.as_sql#if:has_fields/else/assign:value_rows {lead}
An empty object.

## SQLInsertCompiler.as_sql#assign:can_bulk {lead}
Currently the backends just accept values when generating bulk
queries and generate their own placeholders. Doing that isn't
necessary and it should be possible to use placeholders and
expressions in bulk inserts too.

## SQLInsertCompiler.as_sql#if:self.return_id and self.connection.features.can_return_id_from_insert/if:r_fmt {lead}
Skip empty r_fmt to allow subclasses to customize behavior for
3rd party backends. Refs #19096.

## SQLDeleteCompiler.as_sql {doc}

        Creates the SQL for this query. Returns the SQL string and list of
        parameters.
        

## SQLUpdateCompiler.as_sql {doc}

        Creates the SQL for this query. Returns the SQL string and list of
        parameters.
        

## SQLUpdateCompiler.as_sql#for:field, model, val in self.query.values/if:hasattr(field, 'get_placeholder') {lead}
Getting the placeholder for the field.

## SQLUpdateCompiler.execute_sql {doc}

        Execute the specified update. Returns the number of rows affected by
        the primary update query. The "primary update query" is the first
        non-empty query that is executed. Row counts for any subsequent,
        related queries are not available.
        

## SQLUpdateCompiler.pre_sql_setup {doc}

        If the update depends on results from other tables, we need to do some
        munging of the "where" conditions to match the format required for
        (portable) SQL updates. That is done here.

        Further, if we are going to be running multiple updates, we pull out
        the id values to update at this point so that they don't change as a
        result of the progressive updates.
        

## SQLUpdateCompiler.pre_sql_setup#call:self.query.get_initial_alias {lead}
Ensure base table is in the query

## SQLUpdateCompiler.pre_sql_setup#assign:self.query.where {lead}
Now we adjust the current query: reset the where clause and get rid
of all the tables we don't need (since they're in the sub-select).

## SQLUpdateCompiler.pre_sql_setup#if:self.query.related_updates or must_pre_select/assign:idents {lead}
Either we're using the idents in multiple update queries (so
don't want them to change), or the db backend doesn't support
selecting from the updating table (e.g. MySQL).

## SQLUpdateCompiler.pre_sql_setup#if:self.query.related_updates or must_pre_select/else/call:self.query.add_filter {lead}
The fast path. Filters and updates in one query.

## SQLAggregateCompiler.as_sql {doc}

        Creates the SQL for this query. Returns the SQL string and list of
        parameters.
        

## cursor_iter {doc}

    Yields blocks of rows from a cursor and ensures the cursor is closed when
    done.
    
