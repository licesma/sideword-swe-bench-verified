---
style: plain
---

## <module> {doc}

    sphinx.roles
    ~~~~~~~~~~~~

    Handlers for additional ReST roles.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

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
    

## XRefRole._fix_parens#if:not has_explicit_title/if:title.endswith('()')/assign:title {lead}
remove parentheses

## XRefRole._fix_parens#if:not has_explicit_title/if:env.config.add_function_parentheses/assign:title {lead}
add them back to all occurrences if configured

## XRefRole._fix_parens#if:target.endswith('()') {lead}
remove parentheses from the target too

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

## indexmarkup_role {doc}
Role for PEP/RFC references that generate an index entry.

## emph_literal_role#for:part in parts/if:matched/if:backslashes % 2 == 1 {trail}
escaped

## emph_literal_role#for:part in parts/if:matched/if:backslashes % 2 == 1/elif:part[-1] == '{' {trail}
rparen

## emph_literal_role#for:part in parts/if:matched/if:backslashes % 2 == 1/elif:part[-1] == '{'/if:len(stack) >= 2 and stack[-2] == "{"/assign:stack[-1] {lead}
nested

## emph_literal_role#for:part in parts/if:matched/if:backslashes % 2 == 1/elif:part[-1] == '{'/if:len(stack) >= 2 and stack[-2] == "{"/else/call:stack.append~1 {lead}
start emphasis

## emph_literal_role#for:part in parts/if:matched/if:backslashes % 2 == 1/else {trail}
lparen

## emph_literal_role#for:part in parts/if:matched/if:backslashes % 2 == 1/else/if:len(stack) == 3 and stack[1] == "{" and len(stack[2]) > 0/if:stack[0] {lead}
emphasized word found

## emph_literal_role#for:part in parts/if:matched/if:backslashes % 2 == 1/else/if:len(stack) == 3 and stack[1] == "{" and len(stack[2]) > 0/else/call:stack.append {lead}
emphasized word not found; the rparen is not a special symbol

## emph_literal_role#if:''.join(stack)/assign:text {lead}
remaining is treated as Text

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

## index_role#assign:env {lead}
create new reference target

## index_role#assign:has_explicit_title, title, target {lead}
split text and target in role content

## index_role#if:has_explicit_title {lead}
if an explicit target is given, we can process it as a full entry

## index_role#if:has_explicit_title/else {lead}
otherwise we just create a "single" entry

## index_role#if:has_explicit_title/else/assign:main {lead}
but allow giving main entry

## Index.run#if:self.has_explicit_title/assign:title {lead}
if an explicit target is given, process it as a full entry

## Index.run#if:self.has_explicit_title/else/if:self.target.startswith('!') {lead}
otherwise we just create a single entry

## specific_docroles#key:download {lead}
links to download references

## specific_docroles#key:any {lead}
links to anything
