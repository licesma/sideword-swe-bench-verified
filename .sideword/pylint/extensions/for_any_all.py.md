---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Check for use of for loops that only check for a condition.

## ConsiderUsingAnyOrAllChecker.visit_for#if:len(node.body) != 1 {trail}
Only If node with no Else

## ConsiderUsingAnyOrAllChecker.visit_for#if:not len(if_children) == 2 {trail}
The If node has only a comparison and return

## ConsiderUsingAnyOrAllChecker.visit_for#assign:node_after_loop {lead}
Check for terminating boolean return right after the loop

## ConsiderUsingAnyOrAllChecker._build_suggested_string {doc}
When a nodes.For node can be rewritten as an any/all statement, return a suggestion for that statement
        final_return_bool is the boolean literal returned after the for loop if all conditions fail.
        

## ConsiderUsingAnyOrAllChecker._build_suggested_string#if:isinstance(test_node, nodes.UnaryOp) and test_node.op == "not"/assign:test_node {lead}
The condition is negated. Advance the node to the operand and modify the suggestion
