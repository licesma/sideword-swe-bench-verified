---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## RecommendationChecker._check_use_maxsplit_arg {doc}
Add message when accessing first or last elements of a str.split() or str.rsplit().

## RecommendationChecker._check_use_maxsplit_arg#if:not ( isinstance(node.func, nodes.Attribute) and node.func.attrname in {"split", "rsplit"} and isinstance(utils.safe_infer(node.func), astroid.BoundMethod) ) {lead}
Check if call is split() or rsplit()

## RecommendationChecker._check_use_maxsplit_arg#try~2/call:utils.get_argument_from_call {lead}
Ignore if maxsplit arg has been set

## RecommendationChecker._check_use_maxsplit_arg#if:isinstance(node.parent, nodes.Subscript)/if:isinstance(node.parent.slice, nodes.Name) {lead}
Check for cases where variable (Name) subscripts may be mutated within a loop

## RecommendationChecker._check_use_maxsplit_arg#if:isinstance(node.parent, nodes.Subscript)/if:isinstance(node.parent.slice, nodes.Name)/assign:scope {lead}
Check if loop present within the scope of the node

## RecommendationChecker._check_use_maxsplit_arg#if:isinstance(node.parent, nodes.Subscript)/if:isinstance(node.parent.slice, nodes.Name)/for:loop_node in scope.nodes_of_class((nodes.For, nodes.While))/for:assignment_node in loop_node.nodes_of_class(nodes.AugAssign) {lead}
Check if var is mutated within loop (Assign/AugAssign)

## RecommendationChecker._check_consider_using_enumerate {doc}
Emit a convention whenever range and len are used for indexing.

## RecommendationChecker._check_consider_using_enumerate#param:self {post}
Verify that we have a `range([start], len(...), [stop])` call and
that the object which is iterated is used as a subscript in the
body of the for.

## RecommendationChecker._check_consider_using_enumerate#if:not isinstance(node.iter, nodes.Call) {lead}
Is it a proper range call?

## RecommendationChecker._check_consider_using_enumerate#if:not isinstance(node.iter.args[-1], nodes.Call) {lead}
Is it a proper len call?

## RecommendationChecker._check_consider_using_enumerate#assign:scope {lead}
If we're defining __iter__ on self, enumerate won't work

## RecommendationChecker._check_consider_using_enumerate#for:child in node.body {lead}
Verify that the body of the for loop uses a subscript
with the object that was iterated. This uses some heuristics
in order to make sure that the same object is used in the
for body.

## RecommendationChecker._check_consider_using_enumerate#for:child in node.body/for:subscript in child.nodes_of_class(nodes.Subscript)/if:subscript.value.scope() != node.scope()/continue {lead}
Ignore this subscript if it's not in the same
scope. This means that in the body of the for
loop, another scope was created, where the same
name for the iterating object was used.

## RecommendationChecker._check_consider_using_dict_items {doc}
Add message when accessing dict values by index lookup.

## RecommendationChecker._check_consider_using_dict_items#param:self {post}
Verify that we have a .keys() call and
that the object which is iterated is used as a subscript in the
body of the for.

## RecommendationChecker._check_consider_using_dict_items#for:child in node.body {lead}
Verify that the body of the for loop uses a subscript
with the object that was iterated. This uses some heuristics
in order to make sure that the same object is used in the
for body.

## RecommendationChecker._check_consider_using_dict_items#for:child in node.body/for:subscript in child.nodes_of_class(nodes.Subscript)/if:last_definition_lineno > node.lineno/continue {lead}
Ignore this subscript if it has been redefined after
the for loop. This checks for the line number using .lookup()
to get the line number where the iterating object was last
defined and compare that to the for loop's line number

## RecommendationChecker._check_consider_using_dict_items#for:child in node.body/for:subscript in child.nodes_of_class(nodes.Subscript)/if:isinstance(subscript.parent, nodes.Assign) and subscript in subscript.parent.targets or isinstance(subscript.parent, nodes.AugAssign) and subscript == subscript.parent.target/return {lead}
Ignore this subscript if it is the target of an assignment
Early termination as dict index lookup is necessary

## RecommendationChecker._check_consider_using_dict_items_comprehension {doc}
Add message when accessing dict values by index lookup.

## RecommendationChecker._check_use_sequence_for_iteration {doc}
Check if code iterates over an in-place defined set.

## RecommendationChecker.visit_const#if:self._py36_plus/if:node.pytype() == "builtins.str" and not isinstance( node.parent, nodes.JoinedStr ) {lead}
f-strings require Python 3.6

## RecommendationChecker._detect_replacable_format_call {doc}
Check whether a string is used in a call to format() or '%' and whether it
        can be replaced by an f-string.
        

## RecommendationChecker._detect_replacable_format_call#if:isinstance(node.parent, nodes.Attribute) and node.parent.attrname == "format"/if:not isinstance(node.parent.parent, nodes.Call) {lead}
Don't warn on referencing / assigning .format without calling it

## RecommendationChecker._detect_replacable_format_call#if:isinstance(node.parent, nodes.Attribute) and node.parent.attrname == "format"/if:node.parent.parent.args/for:arg in node.parent.parent.args/if:isinstance(arg, nodes.Starred) {lead}
If star expressions with more than 1 element are being used

## RecommendationChecker._detect_replacable_format_call#if:isinstance(node.parent, nodes.Attribute) and node.parent.attrname == "format"/if:node.parent.parent.args/for:arg in node.parent.parent.args/if:"\\" in arg.as_string() {lead}
Backslashes can't be in f-string expressions

## RecommendationChecker._detect_replacable_format_call#if:isinstance(node.parent, nodes.Attribute) and node.parent.attrname == "format"/if:node.parent.parent.args/elif:node.parent.parent.keywords/for:keyword in node.parent.parent.keywords/if:keyword_args.count(keyword.arg) > 1 {lead}
If keyword is used multiple times

## RecommendationChecker._detect_replacable_format_call#if:isinstance(node.parent, nodes.Attribute) and node.parent.attrname == "format"/if:node.parent.parent.args/elif:node.parent.parent.keywords/for:keyword in node.parent.parent.keywords/if:isinstance(keyword, nodes.Dict) {lead}
If lists of more than one element are being unpacked

## RecommendationChecker._detect_replacable_format_call#if:isinstance(node.parent, nodes.Attribute) and node.parent.attrname == "format"/call:self.add_message {lead}
If all tests pass, then raise message

## RecommendationChecker._detect_replacable_format_call#if:isinstance(node.parent, nodes.Attribute) and node.parent.attrname == "format"/elif:isinstance(node.parent, nodes.BinOp) and node.parent.op == "%"/if:"\\" in node.parent.right.as_string() {lead}
Backslashes can't be in f-string expressions

## RecommendationChecker._detect_replacable_format_call#if:isinstance(node.parent, nodes.Attribute) and node.parent.attrname == "format"/elif:isinstance(node.parent, nodes.BinOp) and node.parent.op == "%"/if:isinstance(inferred_right, nodes.Dict) {lead}
If dicts or lists of length > 1 are used

## RecommendationChecker._detect_replacable_format_call#if:isinstance(node.parent, nodes.Attribute) and node.parent.attrname == "format"/elif:isinstance(node.parent, nodes.BinOp) and node.parent.op == "%"/call:self.add_message {lead}
If all tests pass, then raise message
