---
style: google
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Checker for use of Python logging.

## is_method_call {doc}
Determines if a BoundMethod node represents a method call.

    Args:
      func (astroid.BoundMethod): The BoundMethod AST node to check.
      types (Optional[String]): Optional sequence of caller type names to restrict check.
      methods (Optional[String]): Optional sequence of method names to restrict check.

    Returns:
      bool: true if the node represents a method call for the given type and
      method names, False otherwise.
    

## LoggingChecker {doc}
Checks use of the logging module.

## LoggingChecker.visit_module {doc}
Clears any state left in this checker from last module checked.

## LoggingChecker._logging_names {lead}
The code being checked can just as easily "import logging as foo",
so it is necessary to process the imports and store in this field
what name the logging module is actually given.

## LoggingChecker.visit_importfrom {doc}
Checks to see if a module uses a non-Python logging module.

## LoggingChecker.visit_import {doc}
Checks to see if this module uses Python's built-in logging.

## LoggingChecker.visit_call {doc}
Checks calls to logging methods.

## LoggingChecker._check_log_method {doc}
Checks calls to logging.log(level, format, *format_args).

## LoggingChecker._check_log_method#if:name == "log"/if:node.starargs or node.kwargs or len(node.args) < 2/return {lead}
Either a malformed call, star args, or double-star args. Beyond
the scope of this checker.

## LoggingChecker._check_log_method#if:name == "log"/elif:name in CHECKED_CONVENIENCE_FUNCTIONS/if:node.starargs or node.kwargs or not node.args/return {lead}
Either no args, star args, or double-star args. Beyond the
scope of this checker.

## LoggingChecker._helper_string {doc}
Create a string that lists the valid types of formatting for this node.

## LoggingChecker._is_operand_literal_str {doc}
Return True if the operand in argument is a literal string.

## LoggingChecker._check_call_func {doc}
Checks that function call is not format_string.format().

## LoggingChecker._check_format_string {doc}
Checks that format string tokens match the supplied arguments.

        Args:
          node (nodes.NodeNG): AST node to be checked.
          format_arg (int): Index of the format string in the node arguments.
        

## LoggingChecker._check_format_string#if:not num_args/return {lead}
If no args were supplied the string is not interpolated and can contain
formatting characters - it's used verbatim. Don't check any further.

## LoggingChecker._check_format_string#if:isinstance(format_string, str)/try/if:self._format_style == "old"/if:keyword_args/return {lead}
Keyword checking on logging strings is complicated by
special keywords - out of scope.

## is_complex_format_str {doc}
Return whether the node represents a string with complex formatting specs.

## is_complex_format_str#try/except:ValueError/return {lead}
This format string is invalid

## _count_supplied_tokens {doc}
Counts the number of tokens in an args list.

    The Python log functions allow for special keyword arguments: func,
    exc_info and extra. To handle these cases correctly, we only count
    arguments that aren't keywords.

    Args:
      args (list): AST nodes that are arguments for a log format string.

    Returns:
      int: Number of AST nodes that aren't keywords.
    
