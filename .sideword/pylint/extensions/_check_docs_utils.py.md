---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Utility methods for docstring checking.

## space_indentation {doc}
The number of leading spaces in a string.

    :param str s: input string

    :rtype: int
    :return: number of leading spaces
    

## get_setters_property_name {doc}
Get the name of the property that the given node is a setter for.

    :param node: The node to get the property name for.
    :type node: str

    :rtype: str or None
    :returns: The name of the property that the node is a setter for,
        or None if one could not be found.
    

## get_setters_property {doc}
Get the property node for the given setter node.

    :param node: The node to get the property for.
    :type node: nodes.FunctionDef

    :rtype: nodes.FunctionDef or None
    :returns: The node relating to the property of the given setter node,
        or None if one could not be found.
    

## returns_something {doc}
Check if a return node returns a value other than None.

    :param return_node: The return node to check.
    :type return_node: astroid.Return

    :rtype: bool
    :return: True if the return node returns a value other than None,
        False otherwise.
    

## possible_exc_types {doc}
Gets all the possible raised exception types for the given raise node.

    .. note::

        Caught exception types are ignored.


    :param node: The raise node to find exception types for.

    :returns: A list of exception types possibly raised by :param:`node`.
    

## possible_exc_types#if:isinstance(node.exc, nodes.Name)/else/if:isinstance(target, nodes.ClassDef)/elif:isinstance(target, nodes.FunctionDef)/for:ret in target.nodes_of_class(nodes.Return)/if:ret.frame(future=True) != target/continue {lead}
return from inner function - ignore it

## Docstring.__init__ {lead}
These methods are designed to be overridden

## Docstring.matching_sections {doc}
Returns the number of matching docstring sections.

## SphinxDocstring.matching_sections {doc}
Returns the number of matching docstring sections.

## SphinxDocstring.has_property_returns#return {lead}
The summary line is the return doc,
so the first line must not be a known directive.

## SphinxDocstring.match_param_docs#for:match in re.finditer(self.re_param_in_docstring, self.doc)/assign:name~2 {lead}
Remove escape characters necessary for asterisks

## EpytextDocstring {doc}
Epytext is similar to Sphinx.

    See the docs:
        http://epydoc.sourceforge.net/epytext.html
        http://epydoc.sourceforge.net/fields.html#fields

    It's used in PyCharm:
        https://www.jetbrains.com/help/pycharm/2016.1/creating-documentation-comments.html#d848203e314
        https://www.jetbrains.com/help/pycharm/2016.1/using-docstrings-to-specify-types.html
    

## EpytextDocstring.has_property_returns#if:self.has_property_type() {lead}
If this is a property docstring, the summary is the return doc.

## EpytextDocstring.has_property_returns#if:self.has_property_type()/return {lead}
The summary line is the return doc,
so the first line must not be a known directive.

## GoogleDocstring.matching_sections {doc}
Returns the number of matching docstring sections.

## GoogleDocstring.has_property_returns#assign:first_line {lead}
The summary line is the return doc,
so the first line must not be a known directive.

## GoogleDocstring.match_param_docs#for:entry in entries/assign:param_name~2 {lead}
Remove escape characters necessary for asterisks

## GoogleDocstring._is_section_header#return {lead}
Google parsing does not need to detect section headers,
because it works off of indentation level only

## GoogleDocstring._parse_section#for:line in section_match.group(2).splitlines()/if:is_first {lead}
The first line after the header defines the minimum
indentation.

## GoogleDocstring._parse_section#for:line in section_match.group(2).splitlines()/if:indentation == min_indentation/if:entry {lead}
Lines with minimum indentation must contain the beginning
of a new parameter documentation.

## NumpyDocstring.match_param_docs {doc}
Matches parameter documentation section to parameter documentation rules.

## NumpyDocstring.match_param_docs#for:entry in entries/assign:re_only_desc {lead}
check if parameter has description only
