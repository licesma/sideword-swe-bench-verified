---
style: plain
---

## <module> {doc}

Code to manage the creation and SQL rendering of 'where' constraints.


## AND {lead}
Connection types

## WhereNode {doc}

    An SQL WHERE clause.

    The class is tied to the Query class that created it (in order to create
    the correct SQL).

    A child is usually an expression producing boolean values. Most likely the
    expression is a Lookup instance.

    However, a child could also be any class with as_sql() and either
    relabeled_clone() method or relabel_aliases() and clone() methods and
    contains_aggregate attribute.
    

## WhereNode.split_having {doc}

        Return two possibly None nodes: one for those parts of self that
        should be included in the WHERE clause and one for those parts of
        self that must be included in the HAVING clause.
        

## WhereNode.split_having#assign:may_need_split {lead}
If the effective connector is OR and this node contains an aggregate,
then we need to push the whole branch to HAVING clause.

## WhereNode.as_sql {doc}

        Return the SQL version of the where clause and the value to be
        substituted in. Return '', [] if this node matches everything,
        None, [] if this node is empty, and raise EmptyResultSet if this
        node can't match anything.
        

## WhereNode.as_sql#for:child in self.children/if:empty_needed == 0 {lead}
Check if this node matches nothing or everything.
First check the amount of full nodes and empty nodes
to make this node empty/full.
Now, check if this node is full/empty using the
counts.

## WhereNode.as_sql#if:sql_string/if:self.negated/assign:sql_string {lead}
Some backends (Oracle at least) need parentheses
around the inner SQL in the negated case, even if the
inner SQL contains just a single expression.

## WhereNode.relabel_aliases {doc}

        Relabel the alias values of any children. 'change_map' is a dictionary
        mapping old (current) alias values to the new values.
        

## WhereNode.relabel_aliases#for:pos, child in enumerate(self.children)/if:hasattr(child, 'relabel_aliases')/call:child.relabel_aliases {lead}
For example another WhereNode

## WhereNode.clone {doc}

        Create a clone of the tree. Must only be called on root nodes (nodes
        with empty subtree_parents). Childs must be either (Constraint, lookup,
        value) tuples, or objects supporting .clone().
        

## WhereNode.select_format#if:not compiler.connection.features.supports_boolean_expr_in_select_clause {lead}
Wrap filters with a CASE WHEN expression if a database backend
(e.g. Oracle) doesn't support boolean expression in SELECT or GROUP
BY list.

## NothingNode {doc}
A node that matches nothing.

## ExtraWhere.contains_aggregate {lead}
The contents are a black box - assume no aggregates are used.

## SubqueryConstraint.contains_aggregate {lead}
Even if aggregates would be used in a subquery, the outer query isn't
interested about those.
