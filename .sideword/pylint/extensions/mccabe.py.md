---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Module to add McCabe checker class for pylint.

## PathGraphingAstVisitor.visitFunctionDef#if:self.graph is not None/assign:pathnode {lead}
closure

## PathGraphingAstVisitor._subgraph {doc}
Create the subgraphs representing any `if` and `for` statements.

## PathGraphingAstVisitor._subgraph#if:self.graph is None/assign:self.graph {lead}
global loop

## PathGraphingAstVisitor._subgraph_parse {doc}
Parse the body and any `else` block of `if` and `for` statements.

## McCabeMethodChecker {doc}
Checks McCabe complexity cyclomatic threshold in methods and functions
    to validate a too complex code.
    

## McCabeMethodChecker.visit_module {doc}
Visit an astroid.Module node to check too complex rating and
        add message if is greater than max_complexity stored from options.
        
