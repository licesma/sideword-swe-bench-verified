---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Check source code is ascii only or has an encoding declaration (PEP 263).

## ByIdManagedMessagesChecker {doc}
Checks for messages that are enabled or disabled by id instead of symbol.

## ByIdManagedMessagesChecker.process_module {doc}
Inspect the source file to find messages activated or deactivated by id.

## EncodingChecker {doc}
BaseChecker for encoding issues.

    Checks for:
    * warning notes in the code like FIXME, XXX
    * encoding issues.
    

## EncodingChecker.name {lead}
configuration section name

## EncodingChecker.process_module {doc}
Inspect the source file to find encoding problem.

## EncodingChecker.process_tokens {doc}
Inspect the source to find fixme problems.

## EncodingChecker.process_tokens#for:comment in comments/assign:comment_text {trail}
trim '#' and white-spaces

## EncodingChecker.process_tokens#for:comment in comments/assign:disable_option_match {lead}
handle pylint disable clauses

## EncodingChecker.process_tokens#for:comment in comments/if:disable_option_match/try/try/except:PragmaParserError/pass {lead}
Printing useful information dealing with this error is done in the lint package

## EncodingChecker.process_tokens#for:comment in comments/assign:match {lead}
emit warnings if necessary
