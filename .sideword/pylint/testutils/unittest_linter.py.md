---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## UnittestLinter {doc}
A fake linter class to capture checker messages.

## UnittestLinter.add_message#param:node {lead}
TODO: Make node non optional

## UnittestLinter.add_message {doc}
Add a MessageTest to the _messages attribute of the linter class.

## UnittestLinter.add_message#if:confidence is None {lead}
If confidence is None we set it to UNDEFINED as well in PyLinter

## UnittestLinter.add_message#if:node {lead}
Look up "location" data of node if not yet supplied
