---
style: plain
---

## <module> {lead}
----------------------------------------------------------------------
ctokens.py

Token specifications for symbols in ANSI C and C++.  This file is
meant to be used as a library in other tokenizers.
----------------------------------------------------------------------

## tokens {lead}
Reserved words

## tokens#item:'ID' {lead}
Literals (identifier, integer constant, float constant, string constant, char const)

## tokens#item:'PLUS' {lead}
Operators (+,-,*,/,%,|,&,~,^,<<,>>, ||, &&, !, <, <=, >, >=, ==, !=)

## tokens#item:'EQUALS' {lead}
Assignment (=, *=, /=, %=, +=, -=, <<=, >>=, &=, ^=, |=)

## tokens#item:'INCREMENT' {lead}
Increment/decrement (++,--)

## tokens#item:'ARROW' {lead}
Structure dereference (->)

## tokens#item:'TERNARY' {lead}
Ternary operator (?)

## tokens#item:'LPAREN' {lead}
Delimeters ( ) [ ] { } , . ; :

## tokens#item:'ELLIPSIS' {lead}
Ellipsis (...)

## t_PLUS {lead}
Operators

## t_EQUALS {lead}
Assignment operators

## t_INCREMENT {lead}
Increment/decrement

## t_ARROW {lead}
->

## t_TERNARY {lead}
?

## t_LPAREN {lead}
Delimeters

## t_ID {lead}
Identifiers

## t_INTEGER {lead}
Integer literal

## t_FLOAT {lead}
Floating literal

## t_STRING {lead}
String literal

## t_CHARACTER {lead}
Character constant 'c' or L'c'

## t_COMMENT {lead}
Comment (C-Style)

## t_COMMENT {doc}
/\*(.|\n)*?\*/

## t_CPPCOMMENT {lead}
Comment (C++-Style)

## t_CPPCOMMENT {doc}
//.*\n
