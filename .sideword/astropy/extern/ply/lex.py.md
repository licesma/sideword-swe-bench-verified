---
style: plain
---

## <module> {lead}
-----------------------------------------------------------------------------
ply: lex.py

Copyright (C) 2001-2017
David M. Beazley (Dabeaz LLC)
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

* Redistributions of source code must retain the above copyright notice,
  this list of conditions and the following disclaimer.
* Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
  and/or other materials provided with the distribution.
* Neither the name of the David Beazley or Dabeaz LLC may be used to
  endorse or promote products derived from this software without
 specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
-----------------------------------------------------------------------------

## <module>#try {lead}
This tuple contains known string types

## StringTypes {lead}
Python 2.6

## <module>#try/except:AttributeError/assign:StringTypes {lead}
Python 3.0

## _is_identifier {lead}
This regular expression is used to match valid token names

## LexError {lead}
Exception thrown when invalid token encountered and no default error
handler is defined.

## LexToken {lead}
Token class.  This class is used to represent the tokens produced.

## PlyLogger {lead}
This object is a stand-in for a logging object created by the
logging module.

## NullLogger {lead}
Null logger is used when no output is generated. Does nothing.

## Lexer {lead}
-----------------------------------------------------------------------------
                       === Lexing Engine ===

The following Lexer class implements the lexer runtime.   There are only
a few public methods and attributes:

   input()          -  Store a new string in the lexer
   token()          -  Get the next token
   clone()          -  Clone the lexer

   lineno           -  Current line number
   lexpos           -  Current position in the input string
-----------------------------------------------------------------------------

## Lexer.lexre {trail}
Master regular expression. This is a list of

## Lexer.lexre {post}
tuples (re, findex) where re is a compiled
regular expression and findex is a list
mapping regex group numbers to rules

## Lexer.lexretext {trail}
Current regular expression strings

## Lexer.lexstatere {trail}
Dictionary mapping lexer states to master regexs

## Lexer.lexstateretext {trail}
Dictionary mapping lexer states to regex strings

## Lexer.lexstaterenames {trail}
Dictionary mapping lexer states to symbol names

## Lexer.lexstate {trail}
Current lexer state

## Lexer.lexstatestack {trail}
Stack of lexer states

## Lexer.lexstateinfo {trail}
State information

## Lexer.lexstateignore {trail}
Dictionary of ignored characters for each state

## Lexer.lexstateerrorf {trail}
Dictionary of error functions for each state

## Lexer.lexstateeoff {trail}
Dictionary of eof functions for each state

## Lexer.lexreflags {trail}
Optional re compile flags

## Lexer.lexdata {trail}
Actual input data (as a string)

## Lexer.lexpos {trail}
Current position in input text

## Lexer.lexlen {trail}
Length of the input text

## Lexer.lexerrorf {trail}
Error rule (if any)

## Lexer.lexeoff {trail}
EOF rule (if any)

## Lexer.lextokens {trail}
List of valid tokens

## Lexer.lexignore {trail}
Ignored characters

## Lexer.lexliterals {trail}
Literal characters that can be passed through

## Lexer.lexmodule {trail}
Module

## Lexer.lineno {trail}
Current line number

## Lexer.lexoptimize {trail}
Optimized mode

## Lexer.clone#if:object {lead}
If the object parameter has been supplied, it means we are attaching the
lexer to a new object.  In this case, we have to rebind all methods in
the lexstatere and lexstateerrorf tables.

## Lexer.writetab {lead}
------------------------------------------------------------
writetab() - Write lexer information to a table file
------------------------------------------------------------

## Lexer.writetab#with:open(filename, 'w')/assign:tabre {lead}
Rewrite the lexstatere table, replacing function objects with function names 

## Lexer.readtab {lead}
------------------------------------------------------------
readtab() - Read lexer information from a tab file
------------------------------------------------------------

## Lexer.input {lead}
------------------------------------------------------------
input() - Push a new string into the lexer
------------------------------------------------------------

## Lexer.input#assign:c {lead}
Pull off the first character to see if s looks like a string

## Lexer.begin {lead}
------------------------------------------------------------
begin() - Changes the lexing state
------------------------------------------------------------

## Lexer.push_state {lead}
------------------------------------------------------------
push_state() - Changes the lexing state and saves old on stack
------------------------------------------------------------

## Lexer.pop_state {lead}
------------------------------------------------------------
pop_state() - Restores the previous state
------------------------------------------------------------

## Lexer.current_state {lead}
------------------------------------------------------------
current_state() - Returns the current lexing state
------------------------------------------------------------

## Lexer.skip {lead}
------------------------------------------------------------
skip() - Skip ahead n characters
------------------------------------------------------------

## Lexer.token {lead}
------------------------------------------------------------
opttoken() - Return the next token from the Lexer

Note: This function has been carefully implemented to be as fast
as possible.  Don't make changes unless you really know what
you are doing
------------------------------------------------------------

## Lexer.token#assign:lexpos {lead}
Make local copies of frequently referenced attributes

## Lexer.token#while:lexpos < lexlen/if:lexdata[lexpos] in lexignore {lead}
This code provides some short-circuit code for whitespace, tabs, and other ignored characters

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre {lead}
Look for a regular expression match

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre/assign:tok {lead}
Create a token for return

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre/if:not func/if:tok.type {lead}
If no token type was set, it's an ignored token

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre/assign:tok.lexer {lead}
If token is processed by a function, call it

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre/assign:tok.lexer {trail}
Set additional attributes useful in token rules

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre/if:not newtok {lead}
Every function must return a token, if nothing, we just move to next token

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre/if:not newtok/assign:lexpos {trail}
This is here in case user has updated lexpos.

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre/if:not newtok/assign:lexignore {trail}
This is here in case there was a state change

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre/if:not self.lexoptimize {lead}
Verify type of the token.  If not in the token map, raise an error

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre/else/if:lexdata[lexpos] in self.lexliterals {lead}
No match, see if in literals

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre/else/if:self.lexerrorf {lead}
No match. Call t_error() if defined.

## Lexer.token#while:lexpos < lexlen/for:lexre, lexindexfunc in self.lexre/else/if:self.lexerrorf/if:lexpos == self.lexpos/raise:LexError {lead}
Error method didn't change text position at all. This is an error.

## Lexer.__iter__ {lead}
Iterator interface

## _get_regex {lead~1}
-----------------------------------------------------------------------------
                          ==== Lex Builder ===

The functions and classes below are used to collect lexing information
and build a Lexer object from it.
-----------------------------------------------------------------------------

## _get_regex {lead~2}
-----------------------------------------------------------------------------
_get_regex(func)

Returns the regular expression assigned to a function either as a doc string
or as a .regex attribute attached by the @TOKEN decorator.
-----------------------------------------------------------------------------

## get_caller_module_dict {lead}
-----------------------------------------------------------------------------
get_caller_module_dict()

This function returns a dictionary containing all of the symbols defined within
a caller further down the call stack.  This is used to get the environment
associated with the yacc() call if none was provided.
-----------------------------------------------------------------------------

## _funcs_to_names {lead}
-----------------------------------------------------------------------------
_funcs_to_names()

Given a list of regular expression functions, this converts it to a list
suitable for output to a table file
-----------------------------------------------------------------------------

## _names_to_funcs {lead}
-----------------------------------------------------------------------------
_names_to_funcs()

Given a list of regular expression function names, this converts it back to
functions.
-----------------------------------------------------------------------------

## _form_master_re {lead}
-----------------------------------------------------------------------------
_form_master_re()

This function takes a list of all of the regex components and attempts to
form the master regular expression.  Given limitations in the Python re
module, it may be necessary to break the master regex into separate expressions.
-----------------------------------------------------------------------------

## _form_master_re#try/assign:lexindexfunc {lead}
Build the index to function map for the matching engine

## _statetoken {lead}
-----------------------------------------------------------------------------
def _statetoken(s,names)

Given a declaration name s of the form "t_" and a dictionary whose keys are
state names, this function returns a tuple (states,tokenname) where states
is a tuple of state names and tokenname is the name of the token.  For example,
calling this with s = "t_foo_bar_SPAM" might return (('foo','bar'),'SPAM')
-----------------------------------------------------------------------------

## LexerReflect {lead}
-----------------------------------------------------------------------------
LexerReflect()

This class represents information needed to build a lexer as extracted from a
user's input file.
-----------------------------------------------------------------------------

## LexerReflect.get_all {lead}
Get all of the basic information

## LexerReflect.validate_all {lead}
Validate all of the information

## LexerReflect.get_tokens {lead}
Get the tokens map

## LexerReflect.validate_tokens {lead}
Validate the tokens

## LexerReflect.get_literals {lead}
Get the literals specifier

## LexerReflect.validate_literals {lead}
Validate literals

## LexerReflect.get_states#if:self.states {lead}
Build statemap

## LexerReflect.get_rules {lead}
Get all of the symbols with a t_ prefix and sort them into various
categories (functions, strings, error functions, and ignore characters)

## LexerReflect.toknames {lead}
Now build up a list of functions and a list of strings

## LexerReflect.toknames {trail}
Mapping of symbols to token names

## LexerReflect.funcsym {trail}
Symbols defined as functions

## LexerReflect.strsym {trail}
Symbols defined as strings

## LexerReflect.ignore {trail}
Ignore strings by state

## LexerReflect.errorf {trail}
Error functions by state

## LexerReflect.eoff {trail}
EOF functions by state

## LexerReflect.get_rules#for:f in self.funcsym.values() {lead}
Sort the functions by line number

## LexerReflect.get_rules#for:s in self.strsym.values() {lead}
Sort the strings by regular expression length

## LexerReflect.validate_rules {lead}
Validate all of the t_rules collected

## LexerReflect.validate_rules#param:self {post}
Validate all rules defined by functions

## LexerReflect.validate_rules#for:state in self.stateinfo/for:name, r in self.strsym[state] {lead}
Validate all rules defined by strings

## LexerReflect.validate_rules#for:state in self.stateinfo/assign:efunc {lead}
Validate the error function

## LexerReflect.validate_module {lead}
-----------------------------------------------------------------------------
validate_module()

This checks to see if there are duplicated t_rulename() functions or strings
in the parser input file.  This is done using a simple regular expression
match on each line in the source code of the given module.
-----------------------------------------------------------------------------

## lex {lead}
-----------------------------------------------------------------------------
lex(module)

Build all of the regular expression rules from definitions in the supplied module
-----------------------------------------------------------------------------

## lex#if:object {lead}
Get the module dictionary used for the lexer

## lex#if:module {lead}
Get the module dictionary used for the parser

## lex#if:module/if:'__file__' not in ldict {lead}
If no __file__ attribute is available, try to obtain it from the __module__ instead

## lex#assign:pkg {lead}
Determine if the module is package of a package or not.
If so, fix the tabmodule setting so that tables load correctly

## lex#assign:linfo {lead}
Collect parser information from the dictionary

## lex#if:debug~2 {lead}
Dump some basic debugging information

## lex#assign:lexobj.lextokens {lead}
Build a dictionary of valid token names

## lex#if:isinstance(linfo.literals, (list, tuple)) {lead}
Get literals specification

## lex#assign:stateinfo~2 {lead}
Get the stateinfo dictionary

## lex#for:state in stateinfo {lead}
Build the master regular expressions

## lex#for:state in stateinfo/for:fname, f in linfo.funcsym[state] {lead}
Add rules defined by functions first

## lex#for:state in stateinfo/for:name, r in linfo.strsym[state] {lead}
Now add all of the simple rules

## lex#if:debug~3 {lead}
Build the master regular expressions

## lex#for:state, stype in stateinfo.items() {lead}
For inclusive states, we need to add the regular expressions from the INITIAL state

## lex#assign:lexobj.lexstateignore {lead}
Set up ignore variables

## lex#assign:lexobj.lexstateerrorf {lead}
Set up error functions

## lex#assign:lexobj.lexstateeoff {lead}
Set up eof functions

## lex#for:s, stype in stateinfo.items() {lead}
Check state information for ignore and error rules

## lex#assign:token {lead}
Create global versions of the token() and input() functions

## lex#if:lextab and optimize {lead}
If in optimize mode, we write the lextab

## lex#if:lextab and optimize/if:outputdir is None/if:isinstance(lextab, types.ModuleType) {lead}
If no output directory is set, the location of the output files
is determined according to the following rules:
    - If lextab specifies a package, files go into that package directory
    - Otherwise, files go in the same directory as the specifying module

## runmain {lead}
-----------------------------------------------------------------------------
runmain()

This runs the lexer as a main program
-----------------------------------------------------------------------------

## TOKEN {lead}
-----------------------------------------------------------------------------
@TOKEN(regex)

This decorator function can be used to set the regex expression on a function
when its docstring might need to be set in an alternative way
-----------------------------------------------------------------------------

## Token {lead}
Alternative spelling of the TOKEN decorator
