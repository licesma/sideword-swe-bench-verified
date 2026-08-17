---
style: plain
---

## _Parse {doc}
An instance of this class converts basic Mathematica expression to
    Python.

## _Parse.rules1#item:(r''' ( # group1 .* # any characters [^a-zA-Z] # a single character except alphabet ) Arc # detect 'Arc' ( # group2 [a-zA-Z] # a single alphabet .* # any characters ) ''', lambda m: m.group(1) + 'a' + m.group(2)) {lead}
'Arc' to 'a'

## _Parse.rules1#item:(r''' \AArc # detect 'Arc' at the top of the string ( # group1 [a-zA-Z] # a single alphabet .* # any characters ) ''', lambda m: 'a' + m.group(1)) {lead}
'Arc' (at the top) to 'a'

## _Parse.rules1#item:(r''' ( # group1 .* # any characters [])\d] # ], ) or a single number ) ( # group2 [(a-zA-Z] # ( or a single alphabet .* # any characters ) ''', lambda m: m.group(1) + '*' + m.group(2)) {lead}
Add omitted '*' character

## _Parse.rules1#item:(r''' ( # group1 .* # any characters [a-zA-Z] # a single alphabet ) \( # ( as a character (.*) # group2, any characters ''', lambda m: m.group(1) + '*(' + m.group(2)) {lead}
Add omitted '*' character (variable letter preceding)

## _Parse.rules2#item:(r''' ( # group1 .* # any characters [^a-zA-Z] # a single character except alphabet ) mod # detect 'mod' (.*) # group2, any characters ''', lambda m: m.group(1) + 'Mod' + m.group(2)) {lead}
'mod' to 'Mod'

## _Parse.rules2#item:(r''' \Amod # detect 'mod' at the top of the string (.*) # group1, any characters ''', lambda m: 'Mod' + m.group(1)) {lead}
'mod' (at the top) to 'Mod'

## _Parse._apply_rules#for:rule, action in rules/assign:pat/arg:rule {trail}
VERBOSE: for readable code

## _Parse.__call__#assign:s~1 {lead}
'^' to '**' and remove Whitespace(s)

## _Parse.__call__#assign:s~2 {lead}
'Arc' to 'a' and add omitted '*' character

## _Parse.__call__#assign:s~3 {lead}
convert to lower letters

## _Parse.__call__#assign:s~4 {lead}
'mod' to 'Mod'

## _Parse.__call__#assign:s~5 {lead}
'[', ']' to '(', ')', respectively

## parse {lead}
instantiate _Parse
