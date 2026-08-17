---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Pylint plugin for checking in Sphinx, Google, or Numpy style docstrings.

## DocstringParameterChecker {doc}
Checker for Sphinx, Google, or Numpy style docstrings.

    * Check that all function, method and constructor parameters are mentioned
      in the params and types part of the docstring.  Constructor parameters
      can be documented in either the class docstring or ``__init__`` docstring,
      but not both.
    * Check that there are no naming inconsistencies between the signature and
      the documentation, i.e. also report documented parameters that are missing
      in the signature. This is important to find cases where parameters are
      renamed only in the code, not in the documentation.
    * Check that all explicitly raised exceptions in a function are documented
      in the function docstring. Caught exceptions are ignored.

    Activate this checker by adding the line::

        load-plugins=pylint.extensions.docparams

    to the ``MASTER`` section of your ``.pylintrc``.
    

## DocstringParameterChecker.msgs#key:W9012/item:"Please document the type returned by this method." {post}
we can't use the same old_name for two different warnings
{'old_names': [('W9007', 'missing-returns-doc')]},

## DocstringParameterChecker.msgs#key:W9014/item:"Please document the type yielded by this method." {post}
we can't use the same old_name for two different warnings
{'old_names': [('W9009', 'missing-yields-doc')]},

## DocstringParameterChecker.visit_functiondef {doc}
Called for function and method definitions (def).

        :param node: Node for a function or method definition in the AST
        :type node: :class:`astroid.scoped_nodes.Function`
        

## DocstringParameterChecker.visit_functiondef#assign:no_docstring_rgx {lead}
skip functions that match the 'no-docstring-rgx' config option

## DocstringParameterChecker.visit_functiondef#assign:lines {lead}
skip functions smaller than 'docstring-min-length'

## DocstringParameterChecker.check_functiondef_params#if:node.name in self.constructor_names/if:class_node is not None/assign:node_allow_no_param {lead}
__init__ or class docstrings can have no parameters documented
as long as the other documents them.

## DocstringParameterChecker.visit_raise#if:not func_node.doc_node/assign:property_ {lead}
If this is a property setter,
the property should have the docstring instead.

## DocstringParameterChecker.visit_raise#assign:found_excs_class_names {lead}
Extract just the class name, e.g. "error" from "re.error"

## DocstringParameterChecker._compare_missing_args {doc}
Compare the found argument names with the expected ones and
        generate a message if there are arguments missing.

        :param found_argument_names: argument names found in the docstring

        :param message_id: pylint message id

        :param not_needed_names: names that may be omitted

        :param expected_argument_names: Expected argument names

        :param warning_node: The node to be analyzed
        

## DocstringParameterChecker._compare_missing_args#assign:missing_argument_names {lead}
Handle variadic and keyword args without asterisks

## DocstringParameterChecker._compare_different_args {doc}
Compare the found argument names with the expected ones and
        generate a message if there are extra arguments found.

        :param found_argument_names: argument names found in the docstring

        :param message_id: pylint message id

        :param not_needed_names: names that may be omitted

        :param expected_argument_names: Expected argument names

        :param warning_node: The node to be analyzed
        

## DocstringParameterChecker._compare_different_args#assign:modified_expected_argument_names {lead}
Handle variadic and keyword args without asterisks

## DocstringParameterChecker._compare_ignored_args {doc}
Compare the found argument names with the ignored ones and
        generate a message if there are ignored arguments found.

        :param found_argument_names: argument names found in the docstring
        :type found_argument_names: set

        :param message_id: pylint message id
        :type message_id: str

        :param ignored_argument_names: Expected argument names
        :type ignored_argument_names: set

        :param warning_node: The node to be analyzed
        :type warning_node: :class:`astroid.scoped_nodes.Node`
        

## DocstringParameterChecker.check_arguments_in_docstring {doc}
Check that all parameters are consistent with the parameters mentioned
        in the parameter documentation (e.g. the Sphinx tags 'param' and 'type').

        * Undocumented parameters except 'self' are noticed.
        * Undocumented parameter types except for 'self' and the ``*<args>``
          and ``**<kwargs>`` parameters are noticed.
        * Parameters mentioned in the parameter documentation that don't or no
          longer exist in the function parameter list are noticed.
        * If the text "For the parameters, see" or "For the other parameters,
          see" (ignoring additional white-space) is mentioned in the docstring,
          missing parameter documentation is tolerated.
        * If there's no Sphinx style, Google style or NumPy style parameter
          documentation at all, i.e. ``:param`` is never mentioned etc., the
          checker assumes that the parameters are documented in another format
          and the absence is tolerated.

        :param doc: Docstring for the function, method or class.
        :type doc: :class:`Docstring`

        :param arguments_node: Arguments node for the function, method or
            class constructor.
        :type arguments_node: :class:`astroid.scoped_nodes.Arguments`

        :param warning_node: The node to assign the warnings to
        :type warning_node: :class:`astroid.scoped_nodes.Node`

        :param accept_no_param_doc: Whether to allow no parameters to be
            documented. If None then this value is read from the configuration.
        :type accept_no_param_doc: bool or None
        

## DocstringParameterChecker.check_arguments_in_docstring#if:not doc.doc {lead}
Tolerate missing param or type declarations if there is a link to
another method carrying the same name.

## DocstringParameterChecker.check_arguments_in_docstring#assign:expected_argument_names {lead}
Collect the function arguments.

## DocstringParameterChecker.check_arguments_in_docstring#if:not params_with_doc and not params_with_type and accept_no_param_doc {lead}
Tolerate no parameter documentation at all.

## DocstringParameterChecker.check_arguments_in_docstring#call:self._compare_ignored_args~1 {lead}
This is before the update of param_with_type because this must check only
the type documented in a docstring, not the one using pep484
See #4117 and #4593

## DocstringParameterChecker._add_raise_message {doc}
Adds a message on :param:`node` for the missing exception type.

        :param missing_excs: A list of missing exception types.
        :type missing_excs: set(str)

        :param node: The node show the message on.
        :type node: nodes.NodeNG
        
