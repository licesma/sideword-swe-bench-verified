---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## CodeStyleChecker {doc}
Checkers that can improve code consistency.

    As such they don't necessarily provide a performance benefit and
    are often times opinionated.

    Before adding another checker here, consider this:
    1. Does the checker provide a clear benefit,
       i.e. detect a common issue or improve performance
       => it should probably be part of the core checker classes
    2. Is it something that would improve code consistency,
       maybe because it's slightly better with regard to performance
       and therefore preferred => this is the right place
    3. Everything else should go into another extension
    

## CodeStyleChecker._check_dict_consider_namedtuple_dataclass {doc}
Check if dictionary values can be replaced by Namedtuple or Dataclass.

## CodeStyleChecker._check_dict_consider_namedtuple_dataclass#if:not ( isinstance(node.parent, (nodes.Assign, nodes.AnnAssign)) and isinstance(node.parent.parent, nodes.Module) or isinstance(node.parent, nodes.AnnAssign) and isinstance(node.parent.target, nodes.AssignName) and utils.is_assign_name_annotated_with(node.parent.target, "Final") )/return {lead}
If dict is not part of an 'Assign' or 'AnnAssign' node in
a module context OR 'AnnAssign' with 'Final' annotation, skip check.

## CodeStyleChecker._check_dict_consider_namedtuple_dataclass#if:len(node.items) > 1 and all( isinstance(dict_value, nodes.Dict) for _, dict_value in node.items ) {lead}
All dict_values are itself dict nodes

## CodeStyleChecker._check_dict_consider_namedtuple_dataclass#if:len(node.items) > 1 and all( isinstance(dict_value, nodes.Dict) for _, dict_value in node.items )/assign:keys_checked {lead}
Makes sure all keys are 'Const' string nodes

## CodeStyleChecker._check_dict_consider_namedtuple_dataclass#if:len(node.items) > 1 and all( isinstance(dict_value, nodes.Dict) for _, dict_value in node.items )/assign:key_tuples {lead}
Makes sure all subdicts have at least 1 common key

## CodeStyleChecker._check_dict_consider_namedtuple_dataclass#if:len(node.items) > 1 and all( isinstance(dict_value, (nodes.List, nodes.Tuple)) for _, dict_value in node.items ) {lead}
All dict_values are itself either list or tuple nodes

## CodeStyleChecker._check_dict_consider_namedtuple_dataclass#if:len(node.items) > 1 and all( isinstance(dict_value, (nodes.List, nodes.Tuple)) for _, dict_value in node.items )/assign:list_length {lead}
Make sure all sublists have the same length > 0

## CodeStyleChecker._check_dict_consider_namedtuple_dataclass#if:len(node.items) > 1 and all( isinstance(dict_value, (nodes.List, nodes.Tuple)) for _, dict_value in node.items )/for:_, dict_value in node.items {lead}
Make sure at least one list entry isn't a dict

## CodeStyleChecker._check_consider_using_assignment_expr#assign:node_name {lead}
Check if `node.test` contains a `Name` node

## CodeStyleChecker._check_consider_using_assignment_expr#assign:prev_sibling {lead}
Make sure the previous node is an assignment to the same name
used in `node.test`. Furthermore, ignore if assignment spans multiple lines.

## CodeStyleChecker._check_consider_using_assignment_expr#if:CodeStyleChecker._check_prev_sibling_to_if_stmt( prev_sibling, node_name.name )/if:CodeStyleChecker._check_ignore_assignment_expr_suggestion( node, node_name.name ) {lead}
Check if match statement would be a better fit.
I.e. multiple ifs that test the same name.

## CodeStyleChecker._check_consider_using_assignment_expr#if:CodeStyleChecker._check_prev_sibling_to_if_stmt( prev_sibling, node_name.name )/assign:test_str {lead}
Build suggestion string. Check length of suggestion
does not exceed max-line-length-suggestions

## CodeStyleChecker._check_prev_sibling_to_if_stmt {doc}
Check if previous sibling is an assignment with the same name.

        Ignore statements which span multiple lines.
        

## CodeStyleChecker._check_ignore_assignment_expr_suggestion {doc}
Return True if suggestion for assignment expr should be ignored.

        E.g., in cases where a match statement would be a better fit
        (multiple conditions).
        

## CodeStyleChecker._check_ignore_assignment_expr_suggestion#if:isinstance(node.test, nodes.Compare)/if:len(node.orelse) == 1 and isinstance(node.orelse[0], nodes.If)/assign:next_if_node {lead}
elif block

## CodeStyleChecker._check_ignore_assignment_expr_suggestion#if:isinstance(node.test, nodes.Compare)/if:len(node.orelse) == 1 and isinstance(node.orelse[0], nodes.If)/elif:isinstance(next_sibling, nodes.If)/assign:next_if_node {lead}
separate if block
