---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Checks for various exception related errors.

## _annotated_unpack_infer {doc}
Recursively generate nodes inferred by the given statement.

    If the inferred value is a list or a tuple, recurse on the elements.
    Returns an iterator which yields tuples in the format
    ('original node', 'inferred node').
    

## _is_raising {doc}
Return whether the given statement node raises an exception.

## BaseVisitor {doc}
Base class for visitors defined in this module.

## BaseVisitor.visit_default {doc}
Default implementation for all the nodes.

## ExceptionRaiseRefVisitor {doc}
Visit references (anything that is not an AST leaf).

## ExceptionRaiseLeafVisitor {doc}
Visitor for handling leaf kinds of a raise value.

## ExceptionRaiseLeafVisitor.visit_exceptioninstance {lead}
Exception instances have a particular class type

## ExceptionsChecker {doc}
Exception related checks.

## ExceptionsChecker._check_misplaced_bare_raise#assign:scope {lead}
Filter out if it's present in __exit__.

## ExceptionsChecker._check_misplaced_bare_raise#assign:ignores {lead}
Stop when a new scope is generated or when the raise
statement is found inside a TryFinally.

## ExceptionsChecker._check_bad_exception_context {doc}
Verify that the exception context is properly set.

        An exception context can be only `None` or an exception.
        

## ExceptionsChecker._check_raise_missing_from#if:node.exc is None/return {lead}
This is a plain `raise`, raising the previously-caught exception. No need for a
cause.

## ExceptionsChecker._check_raise_missing_from#assign:containing_except_node {lead}
We'd like to check whether we're inside an `except` clause:

## ExceptionsChecker._check_raise_missing_from#if:containing_except_node.name is None {lead}
We found a surrounding `except`! We're almost done proving there's a
`raise-missing-from` here. The only thing we need to protect against is that maybe
the `raise` is raising the exception that was caught, possibly with some shenanigans
like `exc.with_traceback(whatever)`. We won't analyze these, we'll just assume
there's a violation on two simple cases: `raise SomeException(whatever)` and `raise
SomeException`.

## ExceptionsChecker._check_raise_missing_from#if:containing_except_node.name is None/call:self.add_message {lead}
The `except` doesn't have an `as exception:` part, meaning there's no way that
the `raise` is raising the same exception.

## ExceptionsChecker._check_raise_missing_from#if:containing_except_node.name is None/elif:isinstance(node.exc, nodes.Call) and isinstance(node.exc.func, nodes.Name)/call:self.add_message {lead}
We have a `raise SomeException(whatever)`.

## ExceptionsChecker._check_raise_missing_from#if:containing_except_node.name is None/elif:isinstance(node.exc, nodes.Name) and node.exc.name != containing_except_node.name.name/call:self.add_message {lead}
We have a `raise SomeException`.

## ExceptionsChecker._check_catching_non_exception#if:isinstance(exc, nodes.Tuple)/assign:inferred {lead}
Check if it is a tuple of exceptions.

## ExceptionsChecker._check_catching_non_exception#if:isinstance(exc, nodes.Tuple)/if:any(node is astroid.Uninferable for node in inferred)/return {lead}
Don't emit if we don't know every component.

## ExceptionsChecker._check_catching_non_exception#if:not isinstance(exc, nodes.ClassDef)/if:isinstance(exc, nodes.Const) and exc.value is None {lead}
Don't emit the warning if the inferred stmt
is None, but the exception handler is something else,
maybe it was redefined.

## ExceptionsChecker._check_catching_non_exception#if:not isinstance(exc, nodes.ClassDef)/if:isinstance(exc, nodes.Const) and exc.value is None/if:( isinstance(handler.type, nodes.Const) and handler.type.value is None ) or handler.type.parent_of(exc)/call:self.add_message {lead}
If the exception handler catches None or
the exception component, which is None, is
defined by the entire exception handler, then
emit a warning.

## ExceptionsChecker._check_try_except_raise.gather_exceptions_from_handler#if:handler.type/if:isinstance(exceptions_in_handler, nodes.Tuple)/else/return {lead}
Break when we cannot infer anything reliably.

## ExceptionsChecker._check_try_except_raise#assign:exceptions_in_bare_handler {post}
check that subsequent handler is not parent of handler which had bare raise.
since utils.safe_infer can fail for bare except, check it before.
also break early if bare except is followed by bare except.

## ExceptionsChecker._check_try_except_raise#for:handler in node.handlers/if:bare_raise/if:exceptions_in_bare_handler is None/break {lead}
It can be `None` when the inference failed

## ExceptionsChecker._check_try_except_raise#for:handler in node.handlers/if:_is_raising([handler.body[0]]) {lead}
`raise` as the first operator inside the except handler

## ExceptionsChecker._check_try_except_raise#for:handler in node.handlers/if:_is_raising([handler.body[0]])/if:handler.body[0].exc is None {lead}
flags when there is a bare raise

## ExceptionsChecker.visit_binop#if:isinstance(node.parent, nodes.ExceptHandler)/assign:suggestion {lead}
except (V | A)

## ExceptionsChecker.visit_compare#if:isinstance(node.parent, nodes.ExceptHandler)/assign:suggestion {lead}
except (V < A)

## ExceptionsChecker.visit_tryexcept {doc}
Check for empty except.

## ExceptionsChecker.visit_tryexcept#for:index, handler in enumerate(node.handlers)/if:handler.type is None/if:index < (nb_handlers - 1) {lead}
check if an "except:" is followed by some other
except
