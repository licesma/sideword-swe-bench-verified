---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## NoSelfUseChecker.visit_name {doc}
Check if the name handle an access to a class member
        if so, register it
        

## NoSelfUseChecker._check_first_arg_for_type {doc}
Check the name of first argument.

## NoSelfUseChecker._check_first_arg_for_type#if:node.type == "staticmethod" {lead}
static method

## NoSelfUseChecker.leave_functiondef {doc}
On method node, check if this method couldn't be a function.

        ignore class, static and abstract methods, initializer,
        methods overridden from a parent class.
        
