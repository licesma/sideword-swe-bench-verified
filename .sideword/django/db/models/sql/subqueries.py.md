---
style: plain
---

## <module> {doc}

Query subclasses which provide extra functionality beyond simple data retrieval.


## DeleteQuery {doc}

    Delete queries are done through this class, since they are more constrained
    than general queries.
    

## DeleteQuery.delete_batch {doc}

        Set up and execute delete queries for all the objects in pk_list.

        More than one physical query may be executed if there are a
        lot of values in pk_list.
        

## DeleteQuery.delete_batch#assign:num_deleted {lead}
number of objects deleted

## DeleteQuery.delete_qs {doc}

        Delete the queryset in one SQL query (if possible). For simple queries
        this is done by copying the query.query.where to self.query, for
        complex queries by using subquery.
        

## DeleteQuery.delete_qs#call:innerq.get_initial_alias {lead}
Make sure the inner query has at least one table in use.

## DeleteQuery.delete_qs#call:self.get_initial_alias {lead}
The same for our new query.

## DeleteQuery.delete_qs#if:not innerq_used_tables or innerq_used_tables == self.tables/assign:self.where {lead}
There is only the base table in use in the query.

## DeleteQuery.delete_qs#if:not innerq_used_tables or innerq_used_tables == self.tables/else/if:not connections[using].features.update_can_self_select/assign:values {lead}
We can't do the delete using subquery.

## UpdateQuery {doc}

    Represents an "update" SQL query.
    

## UpdateQuery._setup_query {doc}

        Runs on initialization and after cloning. Any attributes that would
        normally be set in __init__ should go in here, instead, so that they
        are also set up after a clone() call.
        

## UpdateQuery.add_update_values {doc}

        Convert a dictionary of field name to value mappings into an update
        query. This is the entry point for the public update() method on
        querysets.
        

## UpdateQuery.add_update_fields {doc}

        Append a sequence of (field, model, value) triples to the internal list
        that will be used to generate the UPDATE query. Might be more usefully
        called add_update_targets() to hint at the extra information here.
        

## UpdateQuery.add_update_fields#for:field, model, val in values_seq/if:hasattr(val, 'resolve_expression')/assign:val {lead}
Resolve expressions here so that annotations are no longer needed

## UpdateQuery.add_related_update {doc}

        Adds (name, value) to an update query for an ancestor model.

        Updates are coalesced so that we only run one update query per ancestor.
        

## UpdateQuery.get_related_updates {doc}

        Returns a list of query objects: one for each update required to an
        ancestor model. Each query will have the same filtering conditions as
        the current query but will only update a single table.
        

## InsertQuery.insert_values {doc}

        Set up the insert query from the 'insert_values' dictionary. The
        dictionary gives the model field names and their target values.

        If 'raw_values' is True, the values in the 'insert_values' dictionary
        are inserted directly into the query, rather than passed as SQL
        parameters. This provides a way to insert NULL and DEFAULT keywords
        into the query, for example.
        

## AggregateQuery {doc}

    An AggregateQuery takes another query as a parameter to the FROM
    clause and only selects the elements in the provided list.
    
