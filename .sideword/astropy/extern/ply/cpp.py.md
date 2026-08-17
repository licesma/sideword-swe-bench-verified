---
style: plain
---

## <module>#import:__future__ {lead}
-----------------------------------------------------------------------------
cpp.py

Author:  David Beazley (http://www.dabeaz.com)
Copyright (C) 2007
All rights reserved

This module implements an ANSI-C style lexical preprocessor for PLY.
-----------------------------------------------------------------------------

## <module>#if:sys.version_info.major < 3 {lead}
Some Python 3 compatibility shims

## tokens {lead}
-----------------------------------------------------------------------------
Default preprocessor lexer definitions.   These tokens are enough to get
a basic preprocessor working.   Other modules may import these if they want
-----------------------------------------------------------------------------

## t_CPP_WS {lead}
Whitespace

## t_CPP_ID {lead}
Identifier

## CPP_INTEGER {lead}
Integer literal

## CPP_INTEGER {doc}
(((((0x)|(0X))[0-9a-fA-F]+)|(\d+))([uU][lL]|[lL][uU]|[uU]|[lL])?)

## t_CPP_FLOAT {lead}
Floating literal

## t_CPP_STRING {lead}
String literal

## t_CPP_CHAR {lead}
Character constant 'c' or L'c'

## t_CPP_COMMENT1 {lead}
Comment

## t_CPP_COMMENT1#assign:t.type {lead}
replace with one space or a number of '\n'

## t_CPP_COMMENT2 {lead}
Line comment

## t_CPP_COMMENT2#assign:t.type {lead}
replace with '/n'

## _trigraph_pat {lead}
-----------------------------------------------------------------------------
trigraph()

Given an input string, this function replaces all trigraph sequences.
The following mapping is used:

    ??=    #
    ??/    \
    ??'    ^
    ??(    [
    ??)    ]
    ??!    |
    ??<    {
    ??>    }
    ??-    ~
-----------------------------------------------------------------------------

## Macro {lead}
------------------------------------------------------------------
Macro object

This object holds information about preprocessor macros

   .name      - Macro name (string)
   .value     - Macro value (a list of tokens)
   .arglist   - List of argument names
   .variadic  - Boolean indicating whether or not variadic macro
   .vararg    - Name of the variadic parameter

When a macro is created, the macro replacement token sequence is
pre-scanned and used to create patch lists that are later used
during macro expansion
------------------------------------------------------------------

## Preprocessor {lead}
------------------------------------------------------------------
Preprocessor object

Object representing a preprocessor.  Contains macro definitions,
include directories, and other information
------------------------------------------------------------------

## Preprocessor.__init__#call:self.lexprobe {lead}
Probe the lexer for selected tokens

## Preprocessor.tokenize {lead}
-----------------------------------------------------------------------------
tokenize()

Utility function. Given a string of text, tokenize into a list of tokens
-----------------------------------------------------------------------------

## Preprocessor.error {lead}
---------------------------------------------------------------------
error()

Report a preprocessor error/warning of some kind
----------------------------------------------------------------------

## Preprocessor.lexprobe {lead}
----------------------------------------------------------------------
lexprobe()

This method probes the preprocessor lexer object to discover
the token types of symbols that are important to the preprocessor.
If this works right, the preprocessor will simply "work"
with any suitable lexer regardless of how tokens have been named.
----------------------------------------------------------------------

## Preprocessor.lexprobe#call:self.lexer.input~1 {lead}
Determine the token type for identifiers

## Preprocessor.lexprobe#call:self.lexer.input~2 {lead}
Determine the token type for integers

## Preprocessor.lexprobe#call:self.lexer.input~3 {lead}
Determine the token type for strings enclosed in double quotes

## Preprocessor.lexprobe#call:self.lexer.input~4 {lead}
Determine the token type for whitespace--if any

## Preprocessor.lexprobe#call:self.lexer.input~5 {lead}
Determine the token type for newlines

## Preprocessor.lexprobe#assign:chars {lead}
Check for other characters used by the preprocessor

## Preprocessor.add_path {lead}
----------------------------------------------------------------------
add_path()

Adds a search path to the preprocessor.
----------------------------------------------------------------------

## Preprocessor.group_lines {lead}
----------------------------------------------------------------------
group_lines()

Given an input string, this function splits it into lines.  Trailing whitespace
is removed.   Any line ending with \ is grouped with the next line.  This
function forms the lowest level of the preprocessor---grouping into text into
a line-by-line format.
----------------------------------------------------------------------

## Preprocessor.tokenstrip {lead}
----------------------------------------------------------------------
tokenstrip()

Remove leading/trailing whitespace tokens from a token list
----------------------------------------------------------------------

## Preprocessor.collect_args {lead}
----------------------------------------------------------------------
collect_args()

Collects comma separated arguments from a list of tokens.   The arguments
must be enclosed in parenthesis.  Returns a tuple (tokencount,args,positions)
where tokencount is the number of tokens consumed, args is a list of arguments,
and positions is a list of integers containing the starting index of each
argument.  Each argument is represented by a list of tokens.

When collecting arguments, leading and trailing whitespace is removed
from each argument.

This function properly handles nested parenthesis and commas---these do not
define new arguments.
----------------------------------------------------------------------

## Preprocessor.collect_args#assign:i~1 {lead}
Search for the opening '('.

## Preprocessor.collect_args#call:self.error {lead}
Missing end argument

## Preprocessor.macro_prescan {lead}
----------------------------------------------------------------------
macro_prescan()

Examine the macro value (token sequence) and identify patch points
This is used to speed up macro expansion later on---we'll know
right away where to apply patches to the value to form the expansion
----------------------------------------------------------------------

## Preprocessor.macro_prescan#assign:macro.patch {trail}
Standard macro arguments

## Preprocessor.macro_prescan#assign:macro.str_patch {trail}
String conversion expansion

## Preprocessor.macro_prescan#assign:macro.var_comma_patch {trail}
Variadic macro comma patch

## Preprocessor.macro_prescan#while:i < len(macro.value)/if:macro.value[i].type == self.t_ID and macro.value[i].value in macro.arglist/if:i > 0 and macro.value[i-1].value == '#' {lead}
Conversion of argument to a string

## Preprocessor.macro_prescan#while:i < len(macro.value)/if:macro.value[i].type == self.t_ID and macro.value[i].value in macro.arglist/if:i > 0 and macro.value[i-1].value == '#'/elif:i > 0 and macro.value[i-1].value == '##' {lead}
Concatenation

## Preprocessor.macro_prescan#while:i < len(macro.value)/if:macro.value[i].type == self.t_ID and macro.value[i].value in macro.arglist/if:i > 0 and macro.value[i-1].value == '#'/else {lead}
Standard expansion

## Preprocessor.macro_expand_args {lead}
----------------------------------------------------------------------
macro_expand_args()

Given a Macro and list of arguments (each a token list), this method
returns an expanded version of a macro.  The return value is a token sequence
representing the replacement macro tokens
----------------------------------------------------------------------

## Preprocessor.macro_expand_args#assign:rep {lead}
Make a copy of the macro token sequence

## Preprocessor.macro_expand_args#assign:str_expansion {lead}
Make string expansion patches.  These do not alter the length of the replacement sequence

## Preprocessor.macro_expand_args#assign:comma_patch {lead}
Make the variadic macro comma patch.  If the variadic macro argument is empty, we get rid

## Preprocessor.macro_expand_args#assign:expanded {lead}
Make all other patches.   The order of these matters.  It is assumed that the patch list
has been sorted in reverse order of patch location since replacements will cause the
size of the replacement sequence to expand from the patch point.

## Preprocessor.macro_expand_args#for:ptype, argnum, i in macro.patch/if:ptype == 'c' {lead}
Concatenation.   Argument is left unexpanded

## Preprocessor.macro_expand_args#for:ptype, argnum, i in macro.patch/if:ptype == 'c'/elif:ptype == 'e' {lead}
Normal expansion.  Argument is macro expanded first

## Preprocessor.macro_expand_args#if:comma_patch {lead}
Get rid of removed comma if necessary

## Preprocessor.expand_macros {lead}
----------------------------------------------------------------------
expand_macros()

Given a list of tokens, this function performs macro expansion.
The expanded argument is a dictionary that contains macros already
expanded.  This is used to prevent infinite recursion.
----------------------------------------------------------------------

## Preprocessor.expand_macros#while:i < len(tokens)/if:t.type == self.t_ID/if:t.value in self.macros and t.value not in expanded/assign:expanded[t.value] {lead}
Yes, we found a macro match

## Preprocessor.expand_macros#while:i < len(tokens)/if:t.type == self.t_ID/if:t.value in self.macros and t.value not in expanded/if:not m.arglist/assign:ex {lead}
A simple macro

## Preprocessor.expand_macros#while:i < len(tokens)/if:t.type == self.t_ID/if:t.value in self.macros and t.value not in expanded/if:not m.arglist/else/assign:j {lead}
A macro with arguments

## Preprocessor.expand_macros#while:i < len(tokens)/if:t.type == self.t_ID/if:t.value in self.macros and t.value not in expanded/if:not m.arglist/else/if:j < len(tokens) and tokens[j].value == '('/if:not m.variadic and len(args) != len(m.arglist)/else/assign:rep~1 {lead}
Get macro replacement text

## Preprocessor.expand_macros#while:i < len(tokens)/if:t.type == self.t_ID/if:t.value in self.macros and t.value not in expanded/if:not m.arglist/else/if:j < len(tokens) and tokens[j].value == '('/else/assign:i {lead}
This is not a macro. It is just a word which
equals to name of the macro. Hence, go to the
next token.

## Preprocessor.evalexpr {lead}
----------------------------------------------------------------------
evalexpr()

Evaluate an expression token sequence for the purposes of evaluating
integral expressions.
----------------------------------------------------------------------

## Preprocessor.evalexpr#assign:i {lead}
tokens = tokenize(line)
Search for defined macros

## Preprocessor.evalexpr#for:i,t in enumerate(tokens)/if:t.type == self.t_ID/elif:t.type == self.t_INTEGER/assign:tokens[i].value {lead}
Strip off any trailing suffixes

## Preprocessor.parsegen {lead}
----------------------------------------------------------------------
parsegen()

Parse an input string/
----------------------------------------------------------------------

## Preprocessor.parsegen#assign:t {lead}
Replace trigraph sequences

## Preprocessor.parsegen#for:x in lines/for:i,tok in enumerate(x)/if:tok.type not in self.t_WS/break {post}
Preprocessor directive

## Preprocessor.parsegen#for:x in lines/if:tok.value == '#'/for:tok in x {lead}
insert necessary whitespace instead of eaten tokens

## Preprocessor.parsegen#for:x in lines/if:tok.value == '#'/if:name == 'define'/elif:name == 'elif'/if:ifstack/if:ifstack[-1][0] {trail}
We only pay attention if outer "if" allows this

## Preprocessor.parsegen#for:x in lines/if:tok.value == '#'/if:name == 'define'/elif:name == 'elif'/if:ifstack/if:ifstack[-1][0]/if:enable {trail}
If already true, we flip enable False

## Preprocessor.parsegen#for:x in lines/if:tok.value == '#'/if:name == 'define'/elif:name == 'elif'/if:ifstack/if:ifstack[-1][0]/if:enable/elif:not iftrigger {trail}
If False, but not triggered yet, we'll check expression

## Preprocessor.parsegen#for:x in lines/if:tok.value == '#'/if:name == 'define'/else/pass {lead}
Unknown preprocessor directive

## Preprocessor.parsegen#for:x in lines/if:tok.value == '#'/else/if:enable {lead}
Normal text

## Preprocessor.include {lead}
----------------------------------------------------------------------
include()

Implementation of file-inclusion
----------------------------------------------------------------------

## Preprocessor.include#if:not tokens {lead}
Try to extract the filename and then process an include file

## Preprocessor.include#if:tokens/if:tokens[0].value == '<'/assign:i {lead}
Include <...>

## Preprocessor.define {lead}
----------------------------------------------------------------------
define()

Define a new macro
----------------------------------------------------------------------

## Preprocessor.define#try/if:not mtype/elif:mtype.type in self.t_WS/assign:m {lead}
A normal macro

## Preprocessor.define#try/if:not mtype/elif:mtype.value == '('/assign:tokcount, args, positions {lead}
A macro with arguments

## Preprocessor.define#try/if:not mtype/elif:mtype.value == '('/for:a in args/if:astr == "..."/elif:astr[-3:] == "..." and a[0].type == self.t_ID/if:a[0].value[-3:] == '...' {lead}
If, for some reason, "." is part of the identifier, strip off the name for the purposes
of macro expansion

## Preprocessor.undef {lead}
----------------------------------------------------------------------
undef()

Undefine a macro
----------------------------------------------------------------------

## Preprocessor.parse {lead}
----------------------------------------------------------------------
parse()

Parse input text.
----------------------------------------------------------------------

## Preprocessor.token {lead}
----------------------------------------------------------------------
token()

Method to return individual tokens
----------------------------------------------------------------------

## <module>#if:__name__ == '__main__'/import:sys {lead}
Run a preprocessor
