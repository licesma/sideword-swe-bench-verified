---
style: sphinx
---

## MyAstroidChecker {lead}
Checkers should always inherit from `BaseChecker`.

## MyAstroidChecker {doc}
Add class member attributes to the class local's dictionary.

## MyAstroidChecker.name {lead}
The name defines a custom section of the config for this checker.

## MyAstroidChecker.msgs {lead}
This class variable declares the messages (i.e. the warnings and errors)
that the checker can emit.

## MyAstroidChecker.msgs#key:W0001 {lead}
Each message has a code, a message that the user will see,
a unique symbol that identifies the message,
and a detailed help message
that will be included in the documentation.

## MyAstroidChecker.options {lead}
This class variable declares the options
that are configurable by the user.

## MyAstroidChecker.options#item:( "store-locals-indicator", { "default": "properties", "help": ( "The expression name that indicates that the locals should " "be stored" ), }, ) {lead}
Each option definition has a name which is used on the command line
and in config files, and a dictionary of arguments
(similar to argparse.ArgumentParser.add_argument).

## MyAstroidChecker.visit_call {doc}
Called when a :class:`.nodes.Call` node is visited.

        See :mod:`astroid` for the description of available nodes.
        

## register {doc}
This required method auto registers the checker during initialization.

    :param linter: The linter to register the checker to.
    
