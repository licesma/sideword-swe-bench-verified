---
style: plain
---

## Command.handle#assign:db {lead}
Get the database we're operating from

## Command.show_list {doc}

        Show a list of all migrations on the system, or only those of
        some named apps.
        

## Command.show_list#assign:loader {lead}
Load migrations from disk/DB

## Command.show_list#if:app_names {lead}
If we were passed a list of apps, validate it

## Command.show_list#if:app_names/else {lead}
Otherwise, show all apps in alphabetic order

## Command.show_list#for:app_name in app_names {lead}
For each app, print its migrations in order from oldest (roots) to
newest (leaves).

## Command.show_list#for:app_name in app_names/for:node in graph.leaf_nodes(app_name)/for:plan_node in graph.forwards_plan(node)/if:plan_node not in shown and plan_node[0] == app_name/assign:title {lead}
Give it a nice title if it's a squashed one

## Command.show_list#for:app_name in app_names/for:node in graph.leaf_nodes(app_name)/for:plan_node in graph.forwards_plan(node)/if:plan_node not in shown and plan_node[0] == app_name/if:applied_migration {lead}
Mark it as applied/unapplied

## Command.show_list#for:app_name in app_names/if:not shown {lead}
If we didn't print anything, then a small message

## Command.show_plan {doc}

        Show all known migrations (or only those of the specified app_names)
        in the order they will be applied.
        

## Command.show_plan#assign:loader {lead}
Load migrations from disk/DB

## Command.show_plan#for:target in targets {lead}
Generate the plan

## Command.show_plan.print_deps {lead}
Output
