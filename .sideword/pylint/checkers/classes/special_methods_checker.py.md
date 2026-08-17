---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Special methods checker and helper function's module.

## _safe_infer_call_result {doc}
Safely infer the return value of a function.

    Returns None if inference failed or if there is some ambiguity (more than
    one node has been inferred). Otherwise, returns inferred value.
    

## _safe_infer_call_result#try~1/except:astroid.InferenceError/return {trail}
inference failed

## _safe_infer_call_result#try~1/except:StopIteration/return {trail}
no values inferred

## _safe_infer_call_result#try~2/return {trail}
there is ambiguity on the inferred node

## _safe_infer_call_result#try~2/except:astroid.InferenceError/return {trail}
there is some kind of ambiguity

## SpecialMethodsChecker {doc}
Checker which verifies that special methods
    are implemented correctly.
    

## SpecialMethodsChecker.visit_functiondef#if:inferred and node.name in self._protocol_map and not is_function_body_ellipsis(node) {lead}
Only want to check types that we are able to infer

## SpecialMethodsChecker._check_unexpected_method_signature#if:expected_params is None/return {lead}
This can support a variable number of parameters.

## SpecialMethodsChecker._check_unexpected_method_signature#if:not node.args.args and not node.args.vararg/return {lead}
Method has no parameter, will be caught
by no-method-argument.

## SpecialMethodsChecker._check_unexpected_method_signature#if:decorated_with(node, ["builtins.staticmethod"])/assign:all_args {lead}
We expect to not take in consideration self.

## SpecialMethodsChecker._check_unexpected_method_signature#assign:emit {trail}
If we don't know we choose a false negative

## SpecialMethodsChecker._check_unexpected_method_signature#if:isinstance(expected_params, tuple)/assign:emit {lead}
The expected number of parameters can be any value from this
tuple, although the user should implement the method
to take all of them in consideration.

## SpecialMethodsChecker._check_unexpected_method_signature#if:isinstance(expected_params, tuple)/else/assign:rest {lead}
If the number of mandatory parameters doesn't
suffice, the expected parameters for this
function will be deduced from the optional
parameters.

## SpecialMethodsChecker._is_iterator#if:node is astroid.Uninferable/return {lead}
Just ignore Uninferable objects.

## SpecialMethodsChecker._is_iterator#if:isinstance(node, astroid.bases.Generator)/return {lead}
Generators can be iterated.

## SpecialMethodsChecker._is_iterator#if:isinstance(node, nodes.ComprehensionScope) {lead}
TODO: 2.14: Should be covered by https://github.com/PyCQA/astroid/pull/1475

## SpecialMethodsChecker._is_iterator#if:isinstance(node, nodes.ComprehensionScope)/return {lead}
Comprehensions can be iterated.

## SpecialMethodsChecker._check_getnewargs_ex#if:not isinstance(inferred, nodes.Tuple)/return {lead}
If it's not an astroid.Tuple we can't analyze it further
