---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## BadNames {doc}
TypedDict to store counts of node types with bad names.

## CodeTypeCount {doc}
TypedDict to store counts of lines of code types.

## DuplicatedLines {doc}
TypedDict to store counts of lines of duplicated code.

## NodeCount {doc}
TypedDict to store counts of different types of nodes.

## UndocumentedNodes {doc}
TypedDict to store counts of undocumented node types.

## ModuleStats {doc}
TypedDict to store counts of types of messages and statements.

## LinterStats {doc}
Class used to linter stats.

## LinterStats.init_single_module {doc}
Use through PyLinter.set_current_module so PyLinter.current_name is consistent.

## LinterStats.get_bad_names {doc}
Get a bad names node count.

## LinterStats.increase_bad_name {doc}
Increase a bad names node count.

## LinterStats.reset_bad_names {doc}
Resets the bad_names attribute.

## LinterStats.get_code_count {doc}
Get a code type count.

## LinterStats.reset_code_count {doc}
Resets the code_type_count attribute.

## LinterStats.reset_duplicated_lines {doc}
Resets the duplicated_lines attribute.

## LinterStats.get_node_count {doc}
Get a node count while handling some extra conditions.

## LinterStats.reset_node_count {doc}
Resets the node count attribute.

## LinterStats.get_undocumented {doc}
Get a undocumented node count.

## LinterStats.reset_undocumented {doc}
Resets the undocumented attribute.

## LinterStats.get_global_message_count {doc}
Get a global message count.

## LinterStats.get_module_message_count {doc}
Get a module message count.

## LinterStats.increase_single_message_count {doc}
Increase the message type count of an individual message type.

## LinterStats.increase_single_module_message_count {doc}
Increase the message type count of an individual message type of a module.

## LinterStats.reset_message_count {doc}
Resets the message type count of the stats object.

## merge_stats {doc}
Used to merge multiple stats objects into a new one when pylint is run in parallel mode.
