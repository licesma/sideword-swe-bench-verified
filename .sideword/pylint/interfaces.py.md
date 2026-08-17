---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Interfaces for Pylint objects.

## HIGH {lead}
Warning Certainties

## Interface {doc}
Base class for interfaces.

## implements {doc}
Does the given object (maybe an instance or class) implement the interface.

## implements#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated function

## IChecker {doc}
Base interface, to be used only for sub interfaces definition.

## IChecker.open {doc}
Called before visiting project (i.e. set of modules).

## IChecker.close {doc}
Called after visiting project (i.e. set of modules).

## IRawChecker {doc}
Interface for checker which need to parse the raw file.

## IRawChecker.process_module {doc}
Process a module.

        The module's content is accessible via ``astroid.stream``
        

## ITokenChecker {doc}
Interface for checkers that need access to the token list.

## ITokenChecker.process_tokens {doc}
Process a module.

        Tokens is a list of all source code tokens in the file.
        

## IAstroidChecker {doc}
Interface for checker which prefers receive events according to
    statement type.
    

## IReporter {doc}
Reporter collect messages and display results encapsulated in a layout.

## IReporter.handle_message {doc}
Handle the given message object.

## IReporter.display_reports {doc}
Display results encapsulated in the layout tree.
