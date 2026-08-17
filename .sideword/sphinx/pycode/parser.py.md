---
style: plain
---

## <module> {doc}

    sphinx.pycode.parser
    ~~~~~~~~~~~~~~~~~~~~

    Utilities parsing and analyzing Python code.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#import:sphinx.pycode.ast~1/item:ast {trail}
for py37 or older

## filter_whitespace#return/arg:'\f' {trail}
replace FF (form feed) with whitespace

## get_assign_targets {doc}
Get list of targets from Assign and AnnAssign node.

## get_lvar_names {doc}
Convert assignment-AST to variable names.

    This raises `TypeError` if the assignment does not create new variable::

        ary[0] = 'foo'
        dic["bar"] = 'baz'
        # => TypeError
    

## get_lvar_names#if:node_name in ('Index', 'Num', 'Slice', 'Str', 'Subscript')/elif:node_name == 'Attribute'/if:node.value.__class__.__name__ == 'Name' and self and node.value.id == self_id/return {lead}
instance variable

## dedent_docstring {doc}
Remove common leading indentation from docstring.

## dedent_docstring.dummy#pass {lead}
dummy function to mock `inspect.getdoc`.

## Token {doc}
Better token wrapper for tokenize module.

## TokenProcessor.get_line {doc}
Returns specified line.

## TokenProcessor.fetch_token {doc}
Fetch a next token from source code.

        Returns ``None`` if sequence finished.
        

## TokenProcessor.fetch_until {doc}
Fetch tokens until specified token appeared.

        .. note:: This also handles parenthesis well.
        

## AfterCommentParser {doc}
Python source code parser to pick up comment after assignment.

    This parser takes a python code starts with assignment statement,
    and returns the comments for variable if exists.
    

## AfterCommentParser.fetch_rvalue {doc}
Fetch right-hand value of assignment.

## AfterCommentParser.parse {doc}
Parse the code and obtain comment after assignment.

## AfterCommentParser.parse#while:not self.fetch_token().match([OP, '='], NEWLINE, COMMENT) {lead}
skip lvalue (or whole of AnnAssign)

## AfterCommentParser.parse#if:self.current == [OP, '='] {lead}
skip rvalue (if exists)

## VariableCommentPicker {doc}
Python source code parser to pick up variable comments.

## VariableCommentPicker.get_qualname_for {doc}
Get qualified name for given object as a list of string.

## VariableCommentPicker.get_qualname_for#if:self.current_function/if:self.current_classes and self.context[-1] == "__init__"/return {lead}
store variable comments inside __init__ method of classes

## VariableCommentPicker.add_overload_entry#import:sphinx.util.inspect {lead}
avoid circular import problem

## VariableCommentPicker.get_self {doc}
Returns the name of first argument if in function.

## VariableCommentPicker.get_line {doc}
Returns specified line.

## VariableCommentPicker.visit {doc}
Updates self.previous to .

## VariableCommentPicker.visit_Import {doc}
Handles Import node and record it to definition orders.

## VariableCommentPicker.visit_ImportFrom {doc}
Handles Import node and record it to definition orders.

## VariableCommentPicker.visit_Assign {doc}
Handles Assign node and pick up a variable comment.

## VariableCommentPicker.visit_Assign#try/except:TypeError/return {trail}
this assignment is not new definition!

## VariableCommentPicker.visit_Assign#if:hasattr(node, 'annotation') and node.annotation {lead}
record annotation

## VariableCommentPicker.visit_Assign#assign:parser {lead}
check comments after assignment

## VariableCommentPicker.visit_Assign#if:indent_re.match(current_line[:node.col_offset]) {lead}
check comments before assignment

## VariableCommentPicker.visit_Assign#for:varname in varnames {lead}
not commented (record deforders only)

## VariableCommentPicker.visit_AnnAssign {trail}
Note: ast.AnnAssign not found in py35

## VariableCommentPicker.visit_AnnAssign {doc}
Handles AnnAssign node and pick up a variable comment.

## VariableCommentPicker.visit_Expr {doc}
Handles Expr node and pick up a comment if string.

## VariableCommentPicker.visit_Expr#if:isinstance(self.previous, ASSIGN_NODES) and isinstance(node.value, ast.Str)/try/except:TypeError/pass {trail}
this assignment is not new definition!

## VariableCommentPicker.visit_Try {doc}
Handles Try node and processes body and else-clause.

        .. note:: pycode parser ignores objects definition in except-clause.
        

## VariableCommentPicker.visit_ClassDef {doc}
Handles ClassDef node and set context.

## VariableCommentPicker.visit_FunctionDef {doc}
Handles FunctionDef node and set context.

## VariableCommentPicker.visit_FunctionDef#if:self.current_function is None/call:self.add_entry/arg:node.name {trail}
should be called before setting self.current_function

## VariableCommentPicker.visit_AsyncFunctionDef {doc}
Handles AsyncFunctionDef node and set context.

## DefinitionFinder {doc}
Python source code parser to detect location of functions,
    classes and methods.
    

## DefinitionFinder.add_definition {doc}
Add a location of definition.

## DefinitionFinder.add_definition#if:self.indents and self.indents[-1][0] == 'def' and entry[0] == 'def'/pass {lead}
ignore definition of inner function

## DefinitionFinder.parse {doc}
Parse the code to obtain location of definitions.

## DefinitionFinder.parse_definition {doc}
Parse AST of definition.

## DefinitionFinder.parse_definition#if:self.fetch_token().match(COMMENT, NEWLINE)/else/call:self.add_definition {lead}
one-liner

## DefinitionFinder.finalize_block {doc}
Finalize definition block.

## Parser {doc}
Python source code parser to pick up variable comments.

    This is a better wrapper for ``VariableCommentPicker``.
    

## Parser.parse {doc}
Parse the source code.

## Parser.parse_comments {doc}
Parse the code and pick up comments.

## Parser.parse_definition {doc}
Parse the location of definitions from the code.
