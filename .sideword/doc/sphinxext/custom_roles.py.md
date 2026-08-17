---
style: plain
---

## QueryReference {doc}

    Wraps a reference or pending reference to add a query string.

    The query string is generated from the attributes added to this node.

    Also equivalent to a `~docutils.nodes.literal` node.
    

## QueryReference.to_query_string {doc}
Generate query string from node attributes.

## visit_query_reference_node {doc}

    Resolve *node* into query strings on its ``reference`` children.

    Then act as if this is a `~docutils.nodes.literal`.
    

## depart_query_reference_node {doc}

    Act as if this is a `~docutils.nodes.literal`.
    

## rcparam_role#assign:title {lead}
Generate a pending cross-reference so that Sphinx will ensure this link
isn't broken at some point in the future.

## rcparam_role#if:text in rcParamsDefault and text != "backend" {lead}
The default backend would be printed as "agg", but that's not correct (as
the default is actually determined by fallback).
