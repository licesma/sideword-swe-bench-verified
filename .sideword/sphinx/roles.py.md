---
style: plain
---

## <module> {doc}
Handlers for additional ReST roles.

## generic_docroles#key:program {trail}
XXX should be an x-ref

## XRefRole {lead}
-- generic cross-reference role ----------------------------------------------

## XRefRole {doc}

    A generic cross-referencing role.  To create a callable that can be used as
    a role function, create an instance of this class.

    The general features of this role are:

    * Automatic creation of a reference and a content node.
    * Optional separation of title and target with `title <target>`.
    * The implementation is a class rather than a function to make
      customization easier.

    Customization can be done in two ways:

    * Supplying constructor parameters:
      * `fix_parens` to normalize parentheses (strip from target, and add to
        title if configured)
      * `lowercase` to lowercase the target
      * `nodeclass` and `innernodeclass` select the node classes for
        the reference and the content node

    * Subclassing and overwriting `process_link()` and/or `result_nodes()`.
    

## XRefRole.update_title_and_target#if:not self.has_explicit_title/if:title.endswith('()')/assign:title {lead}
remove parentheses

## XRefRole.update_title_and_target#if:not self.has_explicit_title/if:self.config.add_function_parentheses/assign:title {lead}
add them back to all occurrences if configured

## XRefRole.update_title_and_target#if:target.endswith('()') {lead}
remove parentheses from the target too

## XRefRole.has_explicit_title {trail}
treat as implicit

## XRefRole.create_xref_node#assign:options {lead}
create the reference node

## XRefRole.create_xref_node#assign:title, target {lead}
determine the target and title for the class

## XRefRole.process_link {lead}
methods that can be overwritten

## XRefRole.process_link {doc}
Called after parsing title and target text, and creating the
        reference node (given in *refnode*).  This method can alter the
        reference node and must return a new (or the same) ``(title, target)``
        tuple.
        

## XRefRole.result_nodes {doc}
Called before returning the finished nodes.  *node* is the reference
        node if one was created (*is_ref* is then true), else the content node.
        This method can add other nodes and must return a ``(nodes, messages)``
        tuple (the usual return value of a role function).
        

## AnyXRefRole.process_link#call:refnode.attributes.update {lead}
add all possible context info (i.e. std:program, py:module etc.)

## EmphasizedLiteral.parse#for:part in self.parens_re.split(text)/if:part == '\\\\' {trail}
escaped backslash

## EmphasizedLiteral.parse#for:part in self.parens_re.split(text)/if:part == '\\\\'/elif:part == '{'/if:len(stack) >= 2 and stack[-2] == "{" {trail}
nested

## EmphasizedLiteral.parse#for:part in self.parens_re.split(text)/if:part == '\\\\'/elif:part == '{'/if:len(stack) >= 2 and stack[-2] == "{"/else/call:stack.append~1 {lead}
start emphasis

## EmphasizedLiteral.parse#for:part in self.parens_re.split(text)/if:part == '\\\\'/elif:part == '}'/if:len(stack) == 3 and stack[1] == "{" and len(stack[2]) > 0/if:stack[0] {lead}
emphasized word found

## EmphasizedLiteral.parse#for:part in self.parens_re.split(text)/if:part == '\\\\'/elif:part == '}'/if:len(stack) == 3 and stack[1] == "{" and len(stack[2]) > 0/else/call:stack.append {lead}
emphasized word not found; the rparen is not a special symbol

## EmphasizedLiteral.parse#for:part in self.parens_re.split(text)/if:part == '\\\\'/elif:part == '\\{' {trail}
escaped left-brace

## EmphasizedLiteral.parse#for:part in self.parens_re.split(text)/if:part == '\\\\'/elif:part == '\\}' {trail}
escaped right-brace

## EmphasizedLiteral.parse#for:part in self.parens_re.split(text)/if:part == '\\\\'/else {trail}
others (containing escaped braces)

## EmphasizedLiteral.parse#if:''.join(stack)/assign:text {lead}
remaining is treated as Text

## code_role {lead}
Sphinx provides the `code-block` directive for highlighting code blocks.
Docutils provides the `code` role which in theory can be used similarly by
defining a custom role for a given programming language:

    .. .. role:: python(code)
         :language: python
         :class: highlight

In practice this does not produce correct highlighting because it uses a
separate highlighting mechanism that results in the "long" pygments class
names rather than "short" pygments class names produced by the Sphinx
`code-block` directive and for which this extension contains CSS rules.

In addition, even if that issue is fixed, because the highlighting
implementation in docutils, despite being based on pygments, differs from that
used by Sphinx, the output does not exactly match that produced by the Sphinx
`code-block` directive.

This issue is noted here: //github.com/sphinx-doc/sphinx/issues/5157

This overrides the docutils `code` role to perform highlighting in the same
way as the Sphinx `code-block` directive.

TODO: Change to use `SphinxRole` once SphinxRole is fixed to support options.

## specific_docroles#key:download {lead}
links to download references

## specific_docroles#key:any {lead}
links to anything

## setup#call:roles.register_canonical_role {lead}
Since docutils registers it as a canonical role, override it as a
canonical role as well.
