---
style: plain
---

## Node {doc}

    A single node in the migration graph. Contains direct links to adjacent
    nodes in either direction.
    

## DummyNode {doc}

    A node that doesn't correspond to a migration file on disk.
    (A squashed migration that was removed, for example.)

    After the migration graph is processed, all dummy nodes should be removed.
    If there are any left, a nonexistent dependency error is raised.
    

## MigrationGraph {doc}

    Represent the digraph of all migrations in a project.

    Each migration is a node, and each dependency is an edge. There are
    no implicit dependencies between numbered migrations - the numbering is
    merely a convention to aid file listing. Every new numbered migration
    has a declared dependency to the previous number, meaning that VCS
    branch merges can be detected and resolved.

    Migrations files can be marked as replacing another set of migrations -
    this is to support the "squash" feature. The graph handler isn't responsible
    for these; instead, the code to load them in here should examine the
    migration files and if the replaced migrations are all either unapplied
    or not present, it should ignore the replaced ones, load in just the
    replacing migration, and repoint any dependencies that pointed to the
    replaced migrations to point to the replacing one.

    A node should be a tuple: (app_path, migration_name). The tree special-cases
    things within an app - namely, root nodes and leaf nodes ignore dependencies
    to other apps.
    

## MigrationGraph.add_dependency {doc}

        This may create dummy nodes if they don't yet exist. If
        `skip_validation=True`, validate_consistency() should be called
        afterwards.
        

## MigrationGraph.remove_replaced_nodes {doc}

        Remove each of the `replaced` nodes (when they exist). Any
        dependencies that were referencing them are changed to reference the
        `replacement` node instead.
        

## MigrationGraph.remove_replaced_nodes#assign:replaced {lead}
Cast list of replaced keys to set to speed up lookup later.

## MigrationGraph.remove_replaced_nodes#for:replaced_key in replaced/if:replaced_node/for:child in replaced_node.children/if:child.key not in replaced {lead}
We don't want to create dependencies between the replaced
node and the replacement node as this would lead to
self-referencing on the replacement node at a later iteration.

## MigrationGraph.remove_replaced_nodes#for:replaced_key in replaced/if:replaced_node/for:parent in replaced_node.parents/if:parent.key not in replaced {lead}
Again, to avoid self-referencing.

## MigrationGraph.remove_replacement_node {doc}

        The inverse operation to `remove_replaced_nodes`. Almost. Remove the
        replacement node `replacement` and remap its child nodes to `replaced`
        - the list of nodes it would have replaced. Don't remap its parent
        nodes as they are expected to be correct already.
        

## MigrationGraph.remove_replacement_node#assign:replaced_nodes~2 {lead}
We're only interested in the latest replaced node, so filter out
replaced nodes that are parents of other replaced nodes.

## MigrationGraph.remove_replacement_node#for:parent in replacement_node.parents/call:parent.children.remove/arg:replacement_node {post}
NOTE: There is no need to remap parent dependencies as we can
assume the replaced nodes already have the correct ancestry.

## MigrationGraph.validate_consistency {doc}
Ensure there are no dummy nodes remaining in the graph.

## MigrationGraph.forwards_plan {doc}

        Given a node, return a list of which previous nodes (dependencies) must
        be applied, ending with the node itself. This is the list you would
        follow if applying the migrations to a database.
        

## MigrationGraph.backwards_plan {doc}

        Given a node, return a list of which dependent nodes (dependencies)
        must be unapplied, ending with the node itself. This is the list you
        would follow if removing the migrations from a database.
        

## MigrationGraph.iterative_dfs {doc}
Iterative depth-first search for finding dependencies.

## MigrationGraph.root_nodes {doc}

        Return all root nodes - that is, nodes with no dependencies inside
        their app. These are the starting point for an app.
        

## MigrationGraph.leaf_nodes {doc}

        Return all leaf nodes - that is, nodes with no dependents in their app.
        These are the "most current" version of an app's schema.
        Having more than one per app is technically an error, but one that
        gets handled further up, in the interactive command - it's usually the
        result of a VCS merge and needs some user input.
        

## MigrationGraph.ensure_not_cyclic#assign:todo {lead}
Algo from GvR:
https://neopythonic.blogspot.com/2009/01/detecting-cycles-in-directed-graph.html

## MigrationGraph.ensure_not_cyclic#while:todo/while:stack/for:child in self.node_map[top].children/assign:node {lead}
Use child.key instead of child to speed up the frequent
hashing.

## MigrationGraph.make_state {doc}

        Given a migration node or nodes, return a complete ProjectState for it.
        If at_end is False, return the state before the migration has run.
        If nodes is not provided, return the overall most current project state.
        
