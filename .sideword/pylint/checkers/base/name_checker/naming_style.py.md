---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## NamingStyle {doc}
It may seem counter-intuitive that single naming style has multiple "accepted"
    forms of regular expressions, but we need to special-case stuff like dunder names in method names.
    

## SnakeCaseStyle {doc}
Regex rules for snake_case naming style.

## CamelCaseStyle {doc}
Regex rules for camelCase naming style.

## PascalCaseStyle {doc}
Regex rules for PascalCase naming style.

## UpperCaseStyle {doc}
Regex rules for UPPER_CASE naming style.

## KNOWN_NAME_TYPES_WITH_STYLE {lead}
Name types that have a style option

## KNOWN_NAME_TYPES {lead}
Name types that have a 'rgx' option

## _create_naming_options#for:name_type in sorted(KNOWN_NAME_TYPES)/if:name_type in KNOWN_NAME_TYPES_WITH_STYLE~2 {lead}
Add style option for names that support it
