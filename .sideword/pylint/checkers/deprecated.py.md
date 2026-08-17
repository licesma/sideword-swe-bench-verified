---
style: google
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Checker mixin for deprecated functionality.

## DeprecatedMixin {doc}
A mixin implementing logic for checking deprecated symbols.

    A class implementing mixin must define "deprecated-method" Message.
    

## DeprecatedMixin.visit_call {doc}
Called when a :class:`nodes.Call` node is visited.

## DeprecatedMixin.visit_call#for:inferred in infer_all(node.func)/call:self.check_deprecated_method {lead}
Calling entry point for deprecation check logic.

## DeprecatedMixin.visit_import {doc}
Triggered when an import statement is seen.

## DeprecatedMixin.visit_import#for:name in (name for name, _ in node.names)/if:"." in name/assign:mod_name, class_name {lead}
Checking deprecation for import module with class

## DeprecatedMixin.deprecated_decorators {doc}
Callback returning the deprecated decorators.

        Returns:
            collections.abc.Container of deprecated decorator names.
        

## DeprecatedMixin.visit_decorators {doc}
Triggered when a decorator statement is seen.

## DeprecatedMixin.visit_importfrom {doc}
Triggered when a from statement is seen.

## DeprecatedMixin.deprecated_methods {doc}
Callback returning the deprecated methods/functions.

        Returns:
            collections.abc.Container of deprecated function/method names.
        

## DeprecatedMixin.deprecated_arguments {doc}
Callback returning the deprecated arguments of method/function.

        Args:
            method (str): name of function/method checked for deprecated arguments

        Returns:
            collections.abc.Iterable in form:
                ((POSITION1, PARAM1), (POSITION2: PARAM2) ...)
            where
                * POSITIONX - position of deprecated argument PARAMX in function definition.
                  If argument is keyword-only, POSITIONX should be None.
                * PARAMX - name of the deprecated argument.
            E.g. suppose function:

            .. code-block:: python
                def bar(arg1, arg2, arg3, arg4, arg5='spam')

            with deprecated arguments `arg2` and `arg4`. `deprecated_arguments` should return:

            .. code-block:: python
                ((1, 'arg2'), (3, 'arg4'))
        

## DeprecatedMixin.deprecated_modules {doc}
Callback returning the deprecated modules.

        Returns:
            collections.abc.Container of deprecated module names.
        

## DeprecatedMixin.deprecated_classes {doc}
Callback returning the deprecated classes of module.

        Args:
            module (str): name of module checked for deprecated classes

        Returns:
            collections.abc.Container of deprecated class names.
        

## DeprecatedMixin.check_deprecated_module {doc}
Checks if the module is deprecated.

## DeprecatedMixin.check_deprecated_method {doc}
Executes the checker for the given node.

        This method should be called from the checker implementing this mixin.
        

## DeprecatedMixin.check_deprecated_method#if:not isinstance(inferred, ACCEPTABLE_NODES) {lead}
Reject nodes which aren't of interest to us.

## DeprecatedMixin.check_deprecated_method#if:isinstance(node.func, nodes.Attribute)/else/return {lead}
Not interested in other nodes.

## DeprecatedMixin.check_deprecated_method#if:hasattr(inferred.parent, "qname") and inferred.parent.qname()/assign:qnames {lead}
Handling the situation when deprecated function is
alias to existing function.

## DeprecatedMixin.check_deprecated_method#for:position, arg_name in chain(*deprecated_arguments)/if:arg_name in kwargs/call:self.add_message {lead}
function was called with deprecated argument as keyword argument

## DeprecatedMixin.check_deprecated_method#for:position, arg_name in chain(*deprecated_arguments)/if:arg_name in kwargs/elif:position is not None and position < num_of_args/call:self.add_message {lead}
function was called with deprecated argument as positional argument

## DeprecatedMixin.check_deprecated_class {doc}
Checks if the class is deprecated.

## DeprecatedMixin.check_deprecated_class_in_call {doc}
Checks if call the deprecated class.
