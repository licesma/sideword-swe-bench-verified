---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## OPTION_RGX {lead}
Allow stopping after the first semicolon/hash encountered,
so that an option can be continued with the reasons
why it is active or disabled.

## ALL_KEYWORDS {lead}
sorted is necessary because sets are unordered collections and ALL_KEYWORDS
string should not vary between executions
reverse is necessary in order to have the longest keywords first, so that, for example,
'disable' string should not be matched instead of 'disable-all'

## TOKEN_SPECIFICATION#item:("MESSAGE_STRING", r"[0-9A-Za-z\-\_]{2,}")/item:"MESSAGE_STRING" {trail}
Identifiers

## TOKEN_SPECIFICATION#item:("ASSIGN", r"=")/item:"ASSIGN" {trail}
Assignment operator

## PragmaParserError {doc}
A class for exceptions thrown by pragma_parser module.

## PragmaParserError.__init__ {doc}
:args message: explain the reason why the exception has been thrown
        :args token: token concerned by the exception.
        

## UnRecognizedOptionError {doc}
Thrown in case the of a valid but unrecognized option.

## InvalidPragmaError {doc}
Thrown in case the pragma is invalid.

## parse_pragma#for:mo in re.finditer(TOK_REGEX, pylint_pragma)/if:kind == "ASSIGN"/if:not assignment_required/if:action/raise:UnRecognizedOptionError {lead}
A keyword has been found previously but doesn't support assignment

## parse_pragma#for:mo in re.finditer(TOK_REGEX, pylint_pragma)/if:kind == "ASSIGN"/if:not assignment_required/if:previous_token/raise:UnRecognizedOptionError {lead}
Something found previously but not a known keyword

## parse_pragma#for:mo in re.finditer(TOK_REGEX, pylint_pragma)/if:kind == "ASSIGN"/if:not assignment_required/raise:InvalidPragmaError {lead}
Nothing at all detected before this assignment
