---
style: plain
---

## <module> {doc}

Create SQL statements for QuerySets.

The code in here encapsulates all of the SQL construction so that QuerySets
themselves do not have to (and could be backed by things other than SQL
databases). The abstraction barrier only works one way: this module has to know
all about the internals of models in order to get the information it needs.


## RawQuery {doc}
A single raw SQL query.

## RawQuery.__init__#assign:self.low_mark, self.high_mark {lead}
Mirror some properties of a normal query so that
the compiler can be used to process results.

## RawQuery.__init__#assign:self.low_mark, self.high_mark/item:0 {trail}
Used for offset/limit

## RawQuery.__iter__#call:self._execute_query {lead}
Always execute a new query for a new iterator.
This could be optimized with a cache at the expense of RAM.

## RawQuery.__iter__#if:not connections[self.using].features.can_use_chunked_reads/assign:result {lead}
If the database can't use chunked reads we need to make sure we
evaluate the entire query up front.

## RawQuery._execute_query#assign:params_type {lead}
Adapt parameters to the database, as much as possible considering
that the target type isn't known. See #17755.

## Query {doc}
A single SQL query.

## Query.alias_map {lead}
alias_map is the most important data structure regarding joins.
It's used for recording which joins exist in the query and what
types they are. The key is the alias of the joined table (possibly
the table name) and the value is a Join-like object (see
sql.datastructures.Join for more information).

## Query.alias_cols {lead}
Whether to provide alias to columns during reference resolving.

## Query.external_aliases {lead}
Sometimes the query contains references to aliases in outer queries (as
a result of split_exclude). Correct alias quoting needs to know these
aliases too.
Map external tables to whether they are aliased.

## Query.table_map {trail}
Maps table names to list of aliases.

## Query.select {lead}
SQL-related attributes
Select and related select clauses are expressions to use in the
SELECT clause of the query.
The select is used for cases where we want to set up the select
clause to contain other than default fields (values(), subqueries...)
Note that annotations go to annotations dictionary.

## Query.group_by {lead}
The group_by attribute can have one of the following forms:
 - None: no group by at all in the query
 - A tuple of expressions: group by (at least) those expressions.
   String refs are also allowed for now.
 - True: group by all select fields of the model
See compiler.get_group_by() for details.

## Query.__init__#assign:self.low_mark, self.high_mark/item:0 {trail}
Used for offset/limit

## Query.max_depth {lead}
Arbitrary limit for select_related to prevents infinite recursion.

## Query.values_select {lead}
Holds the selects defined by a call to values() or values_list()
excluding annotation_select and extra_select.

## Query.annotations {lead}
SQL annotation-related attributes

## Query.annotations {trail}
Maps alias -> Annotation Expression

## Query.combinator {lead}
Set combination attributes

## Query.extra {lead}
These are for extensions. The contents are more or less appended
verbatim to the appropriate clause.

## Query.extra {trail}
Maps col_alias -> (col_sql, params).

## Query.deferred_loading {lead}
A tuple that is a set of model field names and either True, if these
are the fields to defer, or False if these are the only fields to
load.

## Query.__str__ {doc}

        Return the query as a string of SQL with the parameter values
        substituted in (use sql_with_params() to see the unsubstituted string).

        Parameter values won't necessarily be quoted correctly, since that is
        done by the database interface at execution time.
        

## Query.sql_with_params {doc}

        Return the query as an SQL string and the parameters that will be
        substituted into the query.
        

## Query.__deepcopy__ {doc}
Limit the amount of work when a Query is deepcopied.

## Query.get_meta {doc}

        Return the Options instance (the model._meta) from which to start
        processing. Normally, this is self.model._meta, but it can be changed
        by subclasses.
        

## Query.clone {doc}

        Return a copy of the current Query. A lightweight alternative to
        to deepcopy().
        

## Query.clone#assign:obj.__dict__ {lead}
Copy references to everything.

## Query.clone#assign:obj.alias_refcount {lead}
Clone attributes that can't use shallow copy.

## Query.clone#assign:obj._annotation_select_cache {lead}
_annotation_select_cache cannot be copied, as doing so breaks the
(necessary) state in which both annotations and
_annotation_select_cache point to the same underlying objects.
It will get re-populated in the cloned queryset the next time it's
used.

## Query.clone#if:self.select_related is not False/assign:obj.select_related {lead}
Use deepcopy because select_related stores fields in nested
dicts.

## Query.clone#try {lead}
Clear the cached_property

## Query.chain {doc}

        Return a copy of the current Query that's ready for another operation.
        The klass argument changes the type of the Query, e.g. UpdateQuery.
        

## Query.rewrite_cols#assign:orig_exprs {lead}
We must make sure the inner query has the referred columns in it.
If we are aggregating over an annotation, then Django uses Ref()
instances to note this. However, if we are annotating over a column
of a related model, then it might be that column isn't part of the
SELECT clause of the inner query, and we must manually make sure
the column is selected. An example case is:
   .aggregate(Sum('author__awards'))
Resolving this expression results in a join to author, but there
is no guarantee the awards column of author is in the select clause
of the query. Thus we must manually add the column to the inner
query.

## Query.rewrite_cols#for:expr in orig_exprs/if:isinstance(expr, Ref) {lead}
FIXME: These conditions are fairly arbitrary. Identify a better
method of having expressions decide which code path they should
take.

## Query.rewrite_cols#for:expr in orig_exprs/if:isinstance(expr, Ref)/call:new_exprs.append {lead}
Its already a Ref to subquery (see resolve_ref() for
details)

## Query.rewrite_cols#for:expr in orig_exprs/if:isinstance(expr, Ref)/elif:isinstance(expr, (WhereNode, Lookup))/assign:new_expr, col_cnt {lead}
Decompose the subexpressions further. The code here is
copied from the else clause, but this condition must appear
before the contains_aggregate/is_summary condition below.

## Query.rewrite_cols#for:expr in orig_exprs/if:isinstance(expr, Ref)/else/for:col_alias, selected_annotation in self.annotation_select.items() {lead}
Reuse aliases of expressions already selected in subquery.

## Query.rewrite_cols#for:expr in orig_exprs/if:isinstance(expr, Ref)/else/for:col_alias, selected_annotation in self.annotation_select.items()/else/if:isinstance(expr, Col) or (expr.contains_aggregate and not expr.is_summary) {lead}
An expression that is not selected the subquery.

## Query.rewrite_cols#for:expr in orig_exprs/if:isinstance(expr, Ref)/else/for:col_alias, selected_annotation in self.annotation_select.items()/else/if:isinstance(expr, Col) or (expr.contains_aggregate and not expr.is_summary)/assign:col_cnt {lead}
Reference column or another aggregate. Select it
under a non-conflicting alias.

## Query.rewrite_cols#for:expr in orig_exprs/if:isinstance(expr, Ref)/else/for:col_alias, selected_annotation in self.annotation_select.items()/else/if:isinstance(expr, Col) or (expr.contains_aggregate and not expr.is_summary)/else/assign:new_expr, col_cnt {lead}
Some other expression not referencing database values
directly. Its subexpression might contain Cols.

## Query.get_aggregation {doc}

        Return the dictionary with the values of the existing aggregations.
        

## Query.get_aggregation#if:isinstance(self.group_by, tuple) or self.is_sliced or existing_annotations or self.distinct or self.combinator {lead}
Decide if we need to use a subquery.

Existing annotations would cause incorrect results as get_aggregation()
must produce just one result and thus must not use GROUP BY. But we
aren't smart enough to remove the existing annotations from the
query, so those would force us to use GROUP BY.

If the query has limit or distinct, or uses set operations, then
those operations must be done in a subquery so that the query
aggregates on the limit and/or distinct results instead of applying
the distinct and limit after the aggregation.

## Query.get_aggregation#if:isinstance(self.group_by, tuple) or self.is_sliced or existing_annotations or self.distinct or self.combinator/call:inner_query.clear_ordering {lead}
Queries with distinct_fields need ordering and when a limit is
applied we must take the slice from the ordered query. Otherwise
no need for ordering.

## Query.get_aggregation#if:isinstance(self.group_by, tuple) or self.is_sliced or existing_annotations or self.distinct or self.combinator/if:not inner_query.distinct/assign:has_existing_aggregate_annotations {lead}
If the inner query uses default select and it has some
aggregate annotations, then we must make sure the inner
query is grouped by the main model's primary key. However,
clearing the select clause can alter results if distinct is
used.

## Query.get_aggregation#if:isinstance(self.group_by, tuple) or self.is_sliced or existing_annotations or self.distinct or self.combinator/assign:col_cnt {lead}
Remove any aggregates marked for reduction from the subquery
and move them to the outer AggregateQuery.

## Query.get_aggregation#if:isinstance(self.group_by, tuple) or self.is_sliced or existing_annotations or self.distinct or self.combinator/for:alias, expression in list(inner_query.annotation_select.items())/call:inner_query.set_annotation_mask {lead}
Make sure the annotation_select wont use cached results.

## Query.get_aggregation#if:isinstance(self.group_by, tuple) or self.is_sliced or existing_annotations or self.distinct or self.combinator/if:inner_query.select == () and not inner_query.default_cols and not inner_query.annotation_select_mask/assign:inner_query.select {lead}
In case of Model.objects[0:3].count(), there would be no
field selected in the inner query, yet we must use a subquery.
So, make sure at least one field is selected.

## Query.get_count {doc}

        Perform a COUNT() query using the current filter constraints.
        

## Query.exists#if:not q.distinct/if:q.group_by is True/call:q.set_group_by {lead}
Disable GROUP BY aliases to avoid orphaning references to the
SELECT clause which is about to be cleared.

## Query.combine {doc}

        Merge the 'rhs' query into the current one (with any 'rhs' effects
        being applied *after* (that is, "to the right of") anything in the
        current query. 'rhs' is not modified during a call to this function.

        The 'connector' parameter describes how to connect filters from the
        'rhs' query.
        

## Query.combine#assign:change_map {lead}
Work out how to relabel the rhs aliases, if necessary.

## Query.combine#assign:reuse {lead}
Determine which existing joins can be reused. When combining the
query with AND we must recreate all joins for m2m filters. When
combining with OR we can reuse joins. The reason is that in AND
case a single row can't fulfill a condition like:
    revrel__col=1 & revrel__col=2
But, there might be two different related rows matching this
condition. In OR case a single True is enough, so single row is
enough, too.

Note that we will be creating duplicate joins for non-m2m joins in
the AND case. The results will be correct but this creates too many
joins. This is something that could be fixed later on.

## Query.combine#call:self.get_initial_alias {lead}
Base table must be present in the query - this is the same
table on both sides.

## Query.combine#assign:rhs_tables {lead}
Now, add the joins from rhs query into the new query (skipping base
table).

## Query.combine#for:alias in rhs_tables/assign:join~2 {lead}
If the left side of the join was already relabeled, use the
updated alias.

## Query.combine#for:alias in rhs_tables/call:reuse.discard {lead}
We can't reuse the same join again in the query. If we have two
distinct joins for the same connection in rhs query, then the
combined query must have two joins, too.

## Query.combine#for:alias in rhs_tables/if:not rhs.alias_refcount[alias]/call:self.unref_alias {lead}
The alias was unused in the rhs query. Unref it so that it
will be unused in the new query, too. We have to add and
unref the alias so that join promotion has information of
the join type for the unused alias.

## Query.combine#assign:self.subq_aliases {lead}
Combine subqueries aliases to ensure aliases relabelling properly
handle subqueries when combining where and select clauses.

## Query.combine#assign:w {lead}
Now relabel a copy of the rhs where-clause and add it to the current
one.

## Query.combine#if:rhs.select {lead}
Selection columns and extra extensions are those provided by 'rhs'.

## Query.combine#if:connector == OR/if:self.extra and rhs.extra {lead}
It would be nice to be able to handle this, but the queries don't
really make sense (or return consistent value sets). Not worth
the extra complexity when you can write a real query instead.

## Query.combine#assign:self.order_by {lead}
Ordering uses the 'rhs' ordering, unless it has none, in which case
the current ordering is used.

## Query.deferred_to_data {doc}

        Convert the self.deferred_loading data structure to an alternate data
        structure, describing the field that *will* be loaded. This is used to
        compute the columns to select from the database and also by the
        QuerySet class to work out which fields are being initialized on each
        model. Models that have all their fields included aren't mentioned in
        the result, only those that have field restrictions in place.

        The "target" parameter is the instance that is populated (in place).
        The "callback" is a function that is called whenever a (model, field)
        pair need to be added to "target". It accepts three parameters:
        "target", and the model and list of fields being added for that model.
        

## Query.deferred_to_data#for:field_name in field_names/for:name in parts[:-1]/if:not is_reverse_o2o(source) {lead}
Even if we're "just passing through" this model, we must add
both the current model's pk and the related reference field
(if it's not a reverse relation) to the things we select.

## Query.deferred_to_data#if:defer/assign:workset {lead}
We need to load all fields for each model, except those that
appear in "seen" (for all models that appear in "seen"). The only
slight complexity here is handling fields that exist on parent
models.

## Query.deferred_to_data#if:defer/for:model, values in must_include.items()/if:model in workset {lead}
If we haven't included a model in workset, we don't add the
corresponding must_include fields for that model, since an
empty set means "include all fields". That's why there's no
"else" branch here.

## Query.deferred_to_data#if:defer/else/for:model, values in must_include.items()/if:model in seen/else/assign:seen[model] {lead}
As we've passed through this model, but not explicitly
included any fields, we have to make sure it's mentioned
so that only the "must include" fields are pulled in.

## Query.deferred_to_data#if:defer/else/for:model in orig_opts.get_parent_list() {lead}
Now ensure that every model in the inheritance chain is mentioned
in the parent list. Again, it must be mentioned to ensure that
only "must include" fields are pulled in.

## Query.table_alias {doc}

        Return a table alias for the given table_name and whether this is a
        new alias or not.

        If 'create' is true, a new alias is always created. Otherwise, the
        most recently created alias for the table (if one exists) is reused.
        

## Query.table_alias#if:alias_list {lead}
Create a new alias for this table.

## Query.table_alias#if:alias_list/else/assign:alias {lead}
The first occurrence of a table uses the table name directly.

## Query.ref_alias {doc}
Increases the reference count for this alias.

## Query.unref_alias {doc}
Decreases the reference count for this alias.

## Query.promote_joins {doc}

        Promote recursively the join type of given aliases and its children to
        an outer join. If 'unconditional' is False, only promote the join if
        it is nullable or the parent join is an outer join.

        The children promotion is done to avoid join chains that contain a LOUTER
        b INNER c. So, if we have currently a INNER b INNER c and a->b is promoted,
        then we must also promote b->c automatically, or otherwise the promotion
        of a->b doesn't actually change anything in the query results.
        

## Query.promote_joins#while:aliases/if:self.alias_map[alias].join_type is None/continue {lead}
This is the base table (first FROM entry) - this table
isn't really joined at all in the query, so we should not
alter its join type.

## Query.promote_joins#while:aliases/assert:self.alias_map[alias].join_type is not None {lead}
Only the first alias (skipped above) should have None join_type

## Query.promote_joins#while:aliases/if:(self.alias_map[alias].nullable or parent_louter) and not already_louter/call:aliases.extend {lead}
Join type of 'alias' changed, so re-examine all aliases that
refer to this one.

## Query.demote_joins {doc}

        Change join type from LOUTER to INNER for all joins in aliases.

        Similarly to promote_joins(), this method must ensure no join chains
        containing first an outer, then an inner join are generated. If we
        are demoting b->c join in chain a LOUTER b LOUTER c then we must
        demote a->b automatically, or otherwise the demotion of b->c doesn't
        actually change anything in the query results. .
        

## Query.reset_refcounts {doc}

        Reset reference counts for aliases so that they match the value passed
        in `to_counts`.
        

## Query.change_aliases {doc}

        Change the aliases in change_map (which maps old-alias -> new-alias),
        relabelling any references to them in select columns and the where
        clause.
        

## Query.change_aliases#call:self.where.relabel_aliases {lead}
1. Update references in "select" (normal columns plus aliases),
"group by" and "where".

## Query.change_aliases#for:old_alias, new_alias in change_map.items() {lead}
2. Rename the alias in the internal table/alias datastructures.

## Query.change_aliases#assign:self.external_aliases {lead}
Table is aliased or it's being changed and thus is aliased.

## Query.bump_prefix {doc}

        Change the alias prefix to the next letter in the alphabet in a way
        that the outer query's aliases and this query's aliases will not
        conflict. Even tables that previously had no alias will get an alias
        after this call.
        

## Query.bump_prefix.prefix_gen {doc}

            Generate a sequence of characters in alphabetical order:
                -> 'A', 'B', 'C', ...

            When the alphabet is finished, the sequence will continue with the
            Cartesian product:
                -> 'AA', 'AB', 'AC', ...
            

## Query.bump_prefix#if:self.alias_prefix != outer_query.alias_prefix/return {lead}
No clashes between self and outer query should be possible.

## Query.bump_prefix#assign:local_recursion_limit {lead}
Explicitly avoid infinite loop. The constant divider is based on how
much depth recursive subquery references add to the stack. This value
might need to be adjusted when adding or removing function calls from
the code path in charge of performing these operations.

## Query.get_initial_alias {doc}

        Return the first alias for this query, after increasing its reference
        count.
        

## Query.count_active_tables {doc}

        Return the number of tables in this query with a non-zero reference
        count. After execution, the reference counts are zeroed, so tables
        added in compiler will not be seen by this method.
        

## Query.join {doc}

        Return an alias for the 'join', either reusing an existing alias for
        that join or creating a new one. 'join' is either a
        sql.datastructures.BaseTable or Join.

        The 'reuse' parameter can be either None which means all joins are
        reusable, or it can be a set containing the aliases that can be reused.

        A join is always created as LOUTER if the lhs alias is LOUTER to make
        sure chains like t1 LOUTER t2 INNER t3 aren't generated. All new
        joins are created as LOUTER if the join is nullable.
        

## Query.join#if:reuse_aliases/if:join.table_alias in reuse_aliases/else/assign:reuse_alias {lead}
Reuse the most recent alias of the joined table
(a many-to-many relation may be joined multiple times).

## Query.join#assign:alias, _ {lead}
No reuse is possible, so we need a new alias.

## Query.join_parent_model {doc}

        Make sure the given 'model' is joined in the query. If 'model' isn't
        a parent of 'opts' or if it is None this method is a no-op.

        The 'alias' is the root alias for starting the join, 'seen' is a dict
        of model -> alias of existing joins. It must also contain a mapping
        of None -> some alias. This will be returned in the no-op case.
        

## Query.join_parent_model#for:int_model in chain/if:not curr_opts.parents[int_model] {lead}
Proxy model have elements in base chain
with no parents, assign the new options
object and skip to the next base in that
case

## Query.add_annotation {doc}
Add a single annotation expression to the Query.

## Query.resolve_expression#call:clone.bump_prefix {lead}
Subqueries need to use a different set of aliases than the outer query.

## Query.resolve_expression#for:alias, table in query.alias_map.items() {lead}
Outer query's aliases are considered external.

## Query.as_sql#if:self.subquery and not connection.features.ignores_unnecessary_order_by_in_subqueries {lead}
Some backends (e.g. Oracle) raise an error when a subquery contains
unnecessary ORDER BY clause.

## Query.resolve_lookup_value#if:hasattr(value, 'resolve_expression')/elif:isinstance(value, (list, tuple))/assign:values {lead}
The items of the iterable may be expressions and therefore need
to be resolved independently.

## Query.resolve_lookup_value#if:hasattr(value, 'resolve_expression')/elif:isinstance(value, (list, tuple))/if:hasattr(type_, '_make') {trail}
namedtuple

## Query.solve_lookup_type {doc}

        Solve the lookup type from the lookup (e.g.: 'foobar__id__icontains').
        

## Query.check_query_object_type {doc}

        Check whether the object passed while querying is of the correct type.
        If not, raise a ValueError specifying the wrong object.
        

## Query.check_related_objects {doc}
Check the type of object passed to query relations.

## Query.check_related_objects#if:field.is_relation/if:isinstance(value, Query) and not value.has_select_fields and not check_rel_lookup_compatibility(value.model, opts, field) {lead}
Check that the field and the queryset use the same model in a
query like .filter(author=Author.objects.all()). For example, the
opts would be Author's (from the author field) and value.model
would be Author.objects.all() queryset's .model (Author also).
The field is the related field on the lhs side.

## Query.check_filterable {doc}
Raise an error if expression cannot be used in a WHERE clause.

## Query.build_lookup {doc}

        Try to extract transforms and lookup from given lhs.

        The lhs value is something that works like SQLExpression.
        The rhs value is what the lookup is going to compare against.
        The lookups is a list of names to extract using get_lookup()
        and get_transform().
        

## Query.build_lookup#assign:*transforms, lookup_name {lead}
__exact is the default lookup if one isn't given.

## Query.build_lookup#assign:lookup_class {lead}
First try get_lookup() so that the lookup takes precedence if the lhs
supports both transform and lookup for the name.

## Query.build_lookup#if:not lookup_class/assign:lhs {lead}
A lookup wasn't found. Try to interpret the name as a transform
and do an Exact lookup against it.

## Query.build_lookup#if:lookup.rhs is None and not lookup.can_use_none_as_rhs {lead}
Interpret '__exact=None' as the sql 'is NULL'; otherwise, reject all
uses of None as a query value unless the lookup supports it.

## Query.build_lookup#if:lookup_name == 'exact' and lookup.rhs == '' and connections[DEFAULT_DB_ALIAS].features.interprets_empty_strings_as_nulls {lead}
For Oracle '' is equivalent to null. The check must be done at this
stage because join promotion can't be done in the compiler. Using
DEFAULT_DB_ALIAS isn't nice but it's the best that can be done here.
A similar thing is done in is_nullable(), too.

## Query.try_transform {doc}

        Helper method for build_lookup(). Try to fetch and initialize
        a transform for name parameter from lhs.
        

## Query.build_filter {doc}

        Build a WhereNode for a single filter clause but don't add it
        to this Query. Query.add_q() will then add this filter to the where
        Node.

        The 'branch_negated' tells us if the current branch contains any
        negations. This will be used to determine if subqueries are needed.

        The 'current_negated' is used to determine if the current filter is
        negated or not and this will be used to determine if IS NULL filtering
        is needed.

        The difference between current_negated and branch_negated is that
        branch_negated is set on first negation, but current_negated is
        flipped for each negation.

        Note that add_filter will not do any negating itself, that is done
        upper in the code by add_q().

        The 'can_reuse' is a set of reusable joins for multijoins.

        The method will create a filter clause that can be added to the current
        query. However, if the filter isn't added to the query then the caller
        is responsible for unreffing the joins used.
        

## Query.build_filter#try/if:isinstance(value, Iterator) {lead}
Prevent iterator from being consumed by check_related_objects()

## Query._lookup_joins {lead}
split_exclude() needs to know which joins were generated for the
lookup parts

## Query.build_filter#call:used_joins.update {lead}
Update used_joins before trimming since they are reused to determine
which joins could be later promoted to INNER.

## Query.build_filter#if:join_info.final_field.is_relation/assign:num_lookups {lead}
No support for transforms for relational fields

## Query.build_filter#if:current_negated and (lookup_type != 'isnull' or condition.rhs is False) and condition.rhs is not None/if:lookup_type != 'isnull'/if:self.is_nullable(targets[0]) or self.alias_map[join_list[-1]].join_type == LOUTER {lead}
The condition added here will be SQL like this:
NOT (col IS NOT NULL), where the first NOT is added in
upper layers of code. The reason for addition is that if col
is null, then col != someval will result in SQL "unknown"
which isn't the same as in Python. The Python None handling
is wanted, and it can be gotten by
(col IS NULL OR col != someval)
  <=>
NOT (col IS NOT NULL AND col = someval).

## Query.build_filter#if:current_negated and (lookup_type != 'isnull' or condition.rhs is False) and condition.rhs is not None/if:lookup_type != 'isnull'/if:isinstance(value, Col) and self.is_nullable(value.target) {lead}
If someval is a nullable column, someval IS NOT NULL is
added.

## Query.add_q {doc}

        A preprocessor for the internal _add_q(). Responsible for doing final
        join promotion.
        

## Query.add_q#assign:existing_inner {lead}
For join promotion this case is doing an AND for the added q_object
and existing conditions. So, any existing inner join forces the join
type to remain inner. Existing outer joins can however be demoted.
(Consider case where rel_a is LOUTER and rel_a__col=1 is added - if
rel_a doesn't produce any rows, then the whole condition must fail.
So, demotion is OK.

## Query._add_q {doc}
Add a Q-object to the current filter.

## Query.build_filtered_relation_q {doc}
Add a FilteredRelation object to the current filter.

## Query.names_to_path {doc}

        Walk the list of names and turns them into PathInfo tuples. A single
        name in 'names' can generate multiple PathInfos (m2m, for example).

        'names' is the path of names to travel, 'opts' is the model Options we
        start the name resolving from, 'allow_many' is as for setup_joins().
        If fail_on_missing is set to True, then a name that can't be resolved
        will generate a FieldError.

        Return a list of PathInfo tuples. In addition return the final field
        (the last used join field) and target (which is a field guaranteed to
        contain the same value as the final field). Finally, return those names
        that weren't found (which are likely transforms and the final lookup).
        

## Query.names_to_path#for:pos, name in enumerate(names)/if:field is not None/if:field.is_relation and not field.related_model {lead}
Fields that contain one-to-many relations with a generic
model (like a GenericForeignKey) cannot generate reverse
relations and therefore cannot be used for reverse querying.

## Query.names_to_path#for:pos, name in enumerate(names)/if:field is not None/try/except:AttributeError/assign:model {lead}
QuerySet.annotate() may introduce fields that aren't
attached to a model.

## Query.names_to_path#for:pos, name in enumerate(names)/if:field is not None/else/assign:pos {lead}
We didn't find the current field, so move position back
one step.

## Query.names_to_path#for:pos, name in enumerate(names)/if:model is not opts.model {lead}
Check if we need any joins for concrete inheritance cases (the
field lives in parent, but we are currently in one of its
children)

## Query.names_to_path#for:pos, name in enumerate(names)/if:hasattr(field, 'get_path_info')/else/assign:final_field {lead}
Local non-relational field.

## Query.setup_joins {doc}

        Compute the necessary table joins for the passage through the fields
        given in 'names'. 'opts' is the Options class for the current model
        (which gives the table we are starting from), 'alias' is the alias for
        the table to start the joining from.

        The 'can_reuse' defines the reverse foreign key joins we can reuse. It
        can be None in which case all joins are reusable or a set of aliases
        that can be reused. Note that non-reverse foreign keys are always
        reusable when using setup_joins().

        If 'allow_many' is False, then any reverse foreign key seen will
        generate a MultiJoin exception.

        Return the final field involved in the joins, the target field (used
        for any 'where' constraint), the final 'opts' value, the joins, the
        field path traveled to generate the joins, and a transform function
        that takes a field and alias and is equivalent to `field.get_col(alias)`
        in the simple case but wraps field transforms if they were included in
        names.

        The target field is the field containing the concrete value. Final
        field can be something different, for example foreign key pointing to
        that value. Final field is needed for example in some value
        conversions (convert 'obj' in fk__id=obj to pk val using the foreign
        key field for example).
        

## Query.setup_joins#assign:joins/item:alias {post}
The transform can't be applied yet, as joins must be trimmed later.
To avoid making every caller of this method look up transforms
directly, compute transforms here and create a partial that converts
fields to the appropriate wrapped version.

## Query.setup_joins#assign:last_field_exception {lead}
Try resolving all the names as fields first. If there's an error,
treat trailing names as lookups until a field can be resolved.

## Query.setup_joins#for:pivot in range(len(names), 0, -1)/try/except:FieldError/if:pivot == 1/raise {lead}
The first item cannot be a lookup, so it's safe
to raise the field error here.

## Query.setup_joins#for:pivot in range(len(names), 0, -1)/try/else/assign:transforms {lead}
The transforms are the remaining items that couldn't be
resolved into fields.

## Query.setup_joins.transform#try/except:FieldError/if:isinstance(final_field, Field) and last_field_exception {lead}
FieldError is raised if the transform doesn't exist.

## Query.setup_joins#for:join in path {lead}
Then, add the path to the query's joins. Note that we can't trim
joins at this stage - we will need the information about join type
of the trimmed joins.

## Query.trim_joins {doc}

        The 'target' parameter is the final field being joined to, 'joins'
        is the full list of join aliases. The 'path' contain the PathInfos
        used to create the joins.

        Return the final target field and table alias and the new active
        joins.

        Always trim any direct join if the target column is already in the
        previous table. Can't trim reverse joins as it's unknown if there's
        anything on the other side of the join.
        

## Query.resolve_ref#if:annotation is not None/if:summarize/if:name not in self.annotation_select {lead}
Summarize currently means we are doing an aggregate() query
which is executed as a wrapped subquery if any of the
aggregate() elements reference an existing annotation. In
that case we need to return a Ref to the subquery's annotation.

## Query.resolve_ref#if:annotation is not None/else/assign:transform {lead}
Verify that the last lookup in name is a field or a transform:
transform_function() raises FieldError if not.

## Query.split_exclude {doc}

        When doing an exclude against any kind of N-to-many relation, we need
        to use a subquery. This method constructs the nested query, given the
        original exclude filter (filter_expr) and the portion up to the first
        N-to-many relation field.

        For example, if the origin filter is ~Q(child__name='foo'), filter_expr
        is ('child__name', 'foo') and can_reuse is a set of joins usable for
        filters in the original query.

        We will turn this into equivalent of:
            WHERE NOT EXISTS(
                SELECT 1
                FROM child
                WHERE name = 'foo' AND child.parent_id = parent.id
                LIMIT 1
            )
        

## Query.split_exclude#assign:query {lead}
Generate the inner query.

## Query.split_exclude#assign:trimmed_prefix, contains_louter {lead}
Try to have as simple as possible subquery -> trim leading joins from
the subquery.

## Query.split_exclude#if:alias in can_reuse/call:query.bump_prefix {lead}
Need to add a restriction so that outer query's filters are in effect for
the subquery, too.

## Query.split_exclude#if:alias in can_reuse/assign:lookup {lead}
Note that the query.select[0].alias is different from alias
due to bump_prefix above.

## Query.split_exclude#if:contains_louter/call:condition.add/arg:or_null_condition {post}
Note that the end result will be:
(outercol NOT IN innerq AND outercol IS NOT NULL) OR outercol IS NULL.
This might look crazy but due to how IN works, this seems to be
correct. If the IS NOT NULL check is removed then outercol NOT
IN will return UNKNOWN. If the IS NULL check is removed, then if
outercol IS NULL we will not match the row.

## Query.set_limits {doc}

        Adjust the limits on the rows retrieved. Use low/high to set these,
        as it makes it more Pythonic to read and write. When the SQL query is
        created, convert them to the appropriate offset and limit values.

        Apply any limits passed in here to the existing constraints. Add low
        to the current low value and clamp both to any existing high value.
        

## Query.clear_limits {doc}
Clear any existing limits.

## Query.can_filter {doc}

        Return True if adding filters to this instance is still possible.

        Typically, this means no limits or offsets have been put on the results.
        

## Query.clear_select_clause {doc}
Remove all fields from SELECT clause.

## Query.clear_select_fields {doc}

        Clear the list of fields to select (but not extra_select columns).
        Some queryset types completely replace any existing list of select
        columns.
        

## Query.add_distinct_fields {doc}

        Add and resolve the given fields to the query's "distinct on" clause.
        

## Query.add_fields {doc}

        Add the given (model) fields to the select set. Add the field names in
        the order specified.
        

## Query.add_fields#try/for:name in field_names/assign:join_info {lead}
Join promotion note - we must not remove any rows here, so
if there is no existing joins, use outer join.

## Query.add_fields#try/except:FieldError/if:LOOKUP_SEP in name/raise {lead}
For lookups spanning over relationships, show the error
from the model on which the lookup failed.

## Query.add_ordering {doc}

        Add items from the 'ordering' sequence to the query's "order by"
        clause. These items are either field names (not column names) --
        possibly with a direction prefix ('-' or '?') -- or OrderBy
        expressions.

        If 'ordering' is empty, clear all ordering from the query.
        

## Query.add_ordering#for:item in ordering/if:isinstance(item, str)/call:self.names_to_path {lead}
names_to_path() validates the lookup. A descriptive
FieldError will be raise if it's not.

## Query.clear_ordering {doc}

        Remove any ordering settings if the current query allows it without
        side effects, set 'force' to True to clear the ordering regardless.
        If 'clear_default' is True, there will be no ordering in the resulting
        query (not even the model's default).
        

## Query.set_group_by {doc}

        Expand the GROUP BY clause required by the query.

        This will usually be the set of all non-aggregate fields in the
        return data. If the database backend supports grouping by the
        primary key, and the query would be equivalent, the optimization
        will be made automatically.
        

## Query.set_group_by#if:allow_aliases {lead}
Column names from JOINs to check collisions with aliases.

## Query.set_group_by#if:allow_aliases/for:join in list(self.alias_map.values())[1:] {trail}
Skip base table.

## Query.add_select_related {doc}

        Set up the select_related data structure so that we only select
        certain related models (as opposed to all models, when
        self.select_related=True).
        

## Query.add_extra {doc}

        Add data to the various extra_* attributes for user-created additions
        to the query.
        

## Query.add_extra#if:select/assign:select_pairs {lead}
We need to pair any placeholder markers in the 'select'
dictionary with their parameters in 'select_params' so that
subsequent updates to the select dictionary also adjust the
parameters appropriately.

## Query.clear_deferred_loading {doc}
Remove any fields from the deferred loading set.

## Query.add_deferred_loading {doc}

        Add the given list of model field names to the set of fields to
        exclude from loading from the database when automatic column selection
        is done. Add the new field names to any existing field names that
        are deferred (or removed from any existing field names that are marked
        as the only ones for immediate loading).
        

## Query.add_deferred_loading#assign:existing, defer {lead}
Fields on related models are stored in the literal double-underscore
format, so that we can use a set datastructure. We do the foo__bar
splitting and handling when computing the SQL column names (as part of
get_columns()).

## Query.add_deferred_loading#if:defer/assign:self.deferred_loading {lead}
Add to existing deferred names.

## Query.add_deferred_loading#if:defer/else/if:new_existing := existing.difference(field_names) {lead}
Remove names from the set of any existing "immediate load" names.

## Query.add_immediate_loading {doc}

        Add the given list of model field names to the set of fields to
        retrieve when the SQL is executed ("immediate loading" fields). The
        field names replace any existing immediate loading field names. If
        there are field names already specified for deferred loading, remove
        those names from the new field_names before storing the new names
        for immediate loading. (That is, immediate loading overrides any
        existing immediate values, but respects existing deferrals.)
        

## Query.add_immediate_loading#if:defer/assign:self.deferred_loading {lead}
Remove any existing deferred names from the current set before
setting the new names.

## Query.add_immediate_loading#if:defer/else/assign:self.deferred_loading {lead}
Replace any existing "immediate load" field names.

## Query.get_loaded_field_names {doc}

        If any fields are marked to be deferred, return a dictionary mapping
        models to a set of names in those fields that will be loaded. If a
        model is not in the returned dictionary, none of its fields are
        deferred.

        If no fields are marked for deferral, return an empty dictionary.
        

## Query.get_loaded_field_names#try {lead}
We cache this because we call this function multiple times
(compiler.fill_related_selections, query.iterator)

## Query.get_loaded_field_names_cb {doc}
Callback used by get_deferred_field_names().

## Query.set_annotation_mask {doc}
Set the mask of annotations that will be returned by the SELECT.

## Query.set_extra_mask {doc}

        Set the mask of extra select items that will be returned by SELECT.
        Don't remove them from the Query since they might be used later.
        

## Query.set_values#if:fields/if:not self.extra and not self.annotations/assign:field_names {lead}
Shortcut - if there are no extra or annotations, then
the values() clause must be just field names.

## Query.set_values#if:self.group_by is True {lead}
Selected annotations must be known before setting the GROUP BY
clause.

## Query.set_values#if:self.group_by is True/call:self.set_group_by {lead}
Disable GROUP BY aliases to avoid orphaning references to the
SELECT clause which is about to be cleared.

## Query.set_values#if:self.group_by is True/elif:self.group_by/assign:group_by {lead}
Resolve GROUP BY annotation references if they are not part of
the selected fields anymore.

## Query.annotation_select {doc}

        Return the dictionary of aggregate columns that are not masked and
        should be used in the SELECT clause. Cache this result for performance.
        

## Query.trim_start {doc}

        Trim joins from the start of the join path. The candidates for trim
        are the PathInfos in names_with_path structure that are m2m joins.

        Also set the select column so the start matches the join.

        This method is meant to be used for generating the subquery joins &
        cols in split_exclude().

        Return a lookup usable for doing outerq.filter(lookup=self) and a
        boolean indicating if the joins in the prefix contain a LEFT OUTER join.
        _

## Query.trim_start#assign:lookup_tables {lead}
Trim and operate only on tables that were generated for
the lookup part of the query. That is, avoid trimming
joins generated for F() expressions.

## Query.trim_start#assign:join_field {lead}
The path.join_field is a Rel, lets get the other side's field

## Query.trim_start#assign:paths_in_prefix {lead}
Build the filter prefix.

## Query.trim_start#assign:first_join {lead}
Lets still see if we can trim the first join from the inner query
(that is, self). We can't do this for:
- LEFT JOINs because we would miss those rows that have nothing on
  the outer side,
- INNER JOINs from filtered relations because we would miss their
  filters.

## Query.trim_start#if:first_join.join_type != LOUTER and not first_join.filtered_relation/else/assign:select_fields {lead}
TODO: It might be possible to trim more joins from the start of the
inner query if it happens to have a longer join chain containing the
values in select_fields. Lets punt this one for now.

## Query.trim_start#for:table in self.alias_map {lead}
The found starting point is likely a Join instead of a BaseTable reference.
But the first entry in the query's FROM clause must not be a JOIN.

## Query.is_nullable {doc}

        Check if the given field should be treated as nullable.

        Some backends treat '' as null and Django treats such fields as
        nullable for those backends. In such situations field.null can be
        False even if we should treat the field as nullable.
        

## Query.is_nullable#return {lead}
We need to use DEFAULT_DB_ALIAS here, as QuerySet does not have
(nor should it have) knowledge of which connection is going to be
used. The proper fix would be to defer all decisions where
is_nullable() is needed to the compiler stage, but that is not easy
to do currently.

## get_order_dir {doc}

    Return the field name and direction for an order specification. For
    example, '-foo' is returned as ('foo', 'DESC').

    The 'default' param is used to indicate which way no prefix (or a '+'
    prefix) should sort. The '-' prefix always sorts the opposite way.
    

## add_to_dict {doc}

    Add "value" to the set of values for "key", whether or not "key" already
    exists.
    

## is_reverse_o2o {doc}

    Check if the given field is reverse-o2o. The field is expected to be some
    sort of relation field or related object.
    

## JoinPromoter {doc}

    A class to abstract away join promotion problems for complex filter
    conditions.
    

## JoinPromoter.votes {lead}
Maps of table alias to how many times it is seen as required for
inner and/or outer joins.

## JoinPromoter.add_votes {doc}

        Add single vote per item to self.votes. Parameter can be any
        iterable.
        

## JoinPromoter.update_join_types {doc}

        Change join types so that the generated query is as efficient as
        possible, but still correct. So, change as many joins as possible
        to INNER, but don't make OUTER joins INNER if that could remove
        results from the query.
        

## JoinPromoter.update_join_types#for:table, votes in self.votes.items() {lead}
The effective_connector is used so that NOT (a AND b) is treated
similarly to (a OR b) for join promotion.

## JoinPromoter.update_join_types#for:table, votes in self.votes.items()/if:self.effective_connector == 'OR' and votes < self.num_children {lead}
We must use outer joins in OR case when the join isn't contained
in all of the joins. Otherwise the INNER JOIN itself could remove
valid results. Consider the case where a model with rel_a and
rel_b relations is queried with rel_a__col=1 | rel_b__col=2. Now,
if rel_a join doesn't produce any results is null (for example
reverse foreign key or null value in direct foreign key), and
there is a matching row in rel_b with col=2, then an INNER join
to rel_a would remove a valid match from the query. So, we need
to promote any existing INNER to LOUTER (it is possible this
promotion in turn will be demoted later on).

## JoinPromoter.update_join_types#for:table, votes in self.votes.items()/if:self.effective_connector == 'AND' or ( self.effective_connector == 'OR' and votes == self.num_children) {lead}
If connector is AND and there is a filter that can match only
when there is a joinable row, then use INNER. For example, in
rel_a__col=1 & rel_b__col=2, if either of the rels produce NULL
as join output, then the col=1 or col=2 can't match (as
NULL=anything is always false).
For the OR case, if all children voted for a join to be inner,
then we can use INNER for the join. For example:
    (rel_a__col__icontains=Alex | rel_a__col__icontains=Russell)
then if rel_a doesn't produce any rows, the whole condition
can't match. Hence we can safely use INNER join.

## JoinPromoter.update_join_types#for:table, votes in self.votes.items()/if:self.effective_connector == 'AND' or ( self.effective_connector == 'OR' and votes == self.num_children) {post}
Finally, what happens in cases where we have:
   (rel_a__col=1|rel_b__col=2) & rel_a__col__gte=0
Now, we first generate the OR clause, and promote joins for it
in the first if branch above. Both rel_a and rel_b are promoted
to LOUTER joins. After that we do the AND case. The OR case
voted no inner joins but the rel_a__col__gte=0 votes inner join
for rel_a. We demote it back to INNER join (in AND case a single
vote is enough). The demotion is OK, if rel_a doesn't produce
rows, then the rel_a__col__gte=0 clause can't be true, and thus
the whole clause must be false. So, it is safe to use INNER
join.
Note that in this example we could just as well have the __gte
clause and the OR clause swapped. Or we could replace the __gte
clause with an OR clause containing rel_a__col=1|rel_a__col=2,
and again we could safely demote to INNER.
