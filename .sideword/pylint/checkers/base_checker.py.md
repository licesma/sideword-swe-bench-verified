---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## BaseChecker.name {lead}
checker name (you may reuse an existing one)

## BaseChecker.options {lead}
ordered list of options to control the checker behaviour

## BaseChecker.msgs {lead}
messages issued by this checker

## BaseChecker.reports {lead}
reports issued by this checker

## BaseChecker.enabled {lead}
mark this checker as enabled or not.

## BaseChecker.__init__ {doc}
Checker instances should have the linter as argument.

## BaseChecker.__gt__ {doc}
Sorting of checkers.

## BaseChecker.__eq__ {doc}
Permit to assert Checkers are equal.

## BaseChecker.__hash__ {doc}
Make Checker hashable.

## BaseChecker.__str__ {doc}
This might be incomplete because multiple classes inheriting BaseChecker
        can have the same name.

        See: MessageHandlerMixIn.get_full_documentation()
        

## BaseChecker.get_full_documentation#if:module~1/assign:result {lead}
Provide anchor to link against

## BaseChecker.get_full_documentation#if:doc/assign:result~1 {lead}
Provide anchor to link against

## BaseChecker.get_full_documentation#assign:options_list {lead}
options might be an empty generator and not be False when cast to boolean

## BaseChecker.check_consistency {doc}
Check the consistency of msgid.

        msg ids for a checker should be a string of len 4, where the two first
        characters are the checker id and the two last the msg id in this
        checker.

        :raises InvalidMessageError: If the checker id in the messages are not
        always the same.
        

## BaseChecker.create_message_definition_from_tuple#with:warnings.catch_warnings()/if:isinstance(self, (BaseTokenChecker, BaseRawFileChecker))/elif:implements(self, (IRawChecker, ITokenChecker)) {lead}
TODO: 3.0: Remove deprecated if-statement

## BaseChecker.open {doc}
Called before visiting project (i.e. set of modules).

## BaseChecker.close {doc}
Called after visiting project (i.e set of modules).

## BaseTokenChecker {doc}
Base class for checkers that want to have access to the token stream.

## BaseTokenChecker.process_tokens {doc}
Should be overridden by subclasses.

## BaseRawFileChecker {doc}
Base class for checkers which need to parse the raw file.

## BaseRawFileChecker.process_module {doc}
Process a module.

        The module's content is accessible via ``astroid.stream``
        
