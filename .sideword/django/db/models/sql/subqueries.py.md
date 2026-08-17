---
style: plain
---

## <module> {doc}

Query subclasses which provide extra functionality beyond simple data retrieval.


## DeleteQuery {doc}
A DELETE SQL query.

## DeleteQuery.delete_batch {doc}

        Set up and execute delete queries for all the objects in pk_list.

        More than one physical query may be executed if there are a
        lot of values in pk_list.
        

## DeleteQuery.delete_batch#assign:num_deleted {lead}
number of objects deleted

## UpdateQuery {doc}
An UPDATE SQL query.

## UpdateQuery._setup_query {doc}

        Run on initialization and at the end of chaining. Any attributes that
        would normally be set in __init__() should go here instead.
        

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

        Add (name, value) to an update query for an ancestor model.

        Update are coalesced so that only one update query per ancestor is run.
        

## UpdateQuery.get_related_updates {doc}

        Return a list of query objects: one for each update required to an
        ancestor model. Each query will have the same filtering conditions as
        the current query but will only update a single table.
        

## AggregateQuery {doc}

    Take another query as a parameter to the FROM clause and only select the
    elements in the provided list.
    
