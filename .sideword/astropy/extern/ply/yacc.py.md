---
style: plain
---

## <module> {lead}
-----------------------------------------------------------------------------
ply: yacc.py

Copyright (C) 2001-2018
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

This implements an LR parser that is constructed from grammar rules defined
as Python functions. The grammar is specified by supplying the BNF inside
Python documentation strings.  The inspiration for this technique was borrowed
from John Aycock's Spark parsing system.  PLY might be viewed as cross between
Spark and the GNU bison utility.

The current implementation is only somewhat object-oriented. The
LR parser itself is defined in terms of an object (which allows multiple
parsers to co-exist).  However, most of the variables used during table
construction are defined in terms of global variables.  Users shouldn't
notice unless they are trying to define multiple parsers at the same
time using threads (in which case they should have their head examined).

This implementation supports both SLR and LALR(1) parsing.  LALR(1)
support was originally implemented by Elias Ioup (ezioup@alumni.uchicago.edu),
using the algorithm found in Aho, Sethi, and Ullman "Compilers: Principles,
Techniques, and Tools" (The Dragon Book).  LALR(1) has since been replaced
by the more efficient DeRemer and Pennello algorithm.

:::::::: WARNING :::::::

Construction of LR parsing tables is fairly complicated and expensive.
To make this module run fast, a *LOT* of work has been put into
optimization---often at the expensive of readability and what might
consider to be good Python "coding style."   Modify the code at your
own risk!
----------------------------------------------------------------------------

## yaccdebug {lead}
-----------------------------------------------------------------------------
                    === User configurable parameters ===

Change these to modify the default behavior of yacc (if you wish)
-----------------------------------------------------------------------------

## yaccdebug {trail}
Debugging mode.  If set, yacc generates a

## yaccdebug {post}
a 'parser.out' file in the current directory

## debug_file {trail}
Default name of the debugging file

## tab_module {trail}
Default name of the table module

## default_lr {trail}
Default LR table generation method

## error_count {trail}
Number of symbols that must be shifted to leave recovery mode

## yaccdevel {trail}
Set to True if developing yacc.  This turns off optimized

## yaccdevel {post}
implementations of certain functions.

## resultlimit {trail}
Size limit of results when running in debug mode.

## pickle_protocol {trail}
Protocol to use when writing pickle files

## <module>#if:sys.version_info[0] < 3 {lead}
String type-checking compatibility

## PlyLogger {lead}
This object is a stand-in for a logging object created by the
logging module.   PLY will use this by default to create things
such as the parser.out file.  If a user wants more detailed
information, they can create their own logging object and pass
it into PLY.

## NullLogger {lead}
Null logger is used when no output is generated. Does nothing.

## YaccError {lead}
Exception raised for yacc-related errors

## format_result {lead}
Format the result message that the parser produces when running in debug mode.

## format_stack_entry {lead}
Format stack entries when the parser is running in debug mode

## _errok {lead}
Panic mode error recovery support.   This feature is being reworked--much of the
code here is to offer a deprecation/backwards compatible transition

## call_errorfunc {lead}
Utility function to call the p_error() function with some deprecation hacks

## YaccSymbol {lead~1}
-----------------------------------------------------------------------------
                       ===  LR Parsing Engine ===

The following classes are used for the LR parser itself.  These are not
used during table construction and are independent of the actual LR
table generation algorithm
-----------------------------------------------------------------------------

## YaccSymbol {lead~2}
This class is used to hold non-terminal grammar symbols during parsing.
It normally has the following attributes set:
       .type       = Grammar symbol type
       .value      = Symbol value
       .lineno     = Starting line number
       .endlineno  = Ending line number (optional, set automatically)
       .lexpos     = Starting lex position
       .endlexpos  = Ending lex position (optional, set automatically)

## YaccProduction {lead}
This class is a wrapper around the objects actually passed to each
grammar rule.   Index lookup and assignment actually assign the
.value attribute of the underlying YaccSymbol object.
The lineno() method returns the line number of a given
item (or 0 if not defined).   The linespan() method returns
a tuple of (startline,endline) representing the range of lines
for a symbol.  The lexspan() method returns a tuple (lexpos,endlexpos)
representing the range of positional information for a symbol.

## LRParser {lead}
-----------------------------------------------------------------------------
                              == LRParser ==

The LR Parsing engine.
-----------------------------------------------------------------------------

## LRParser.set_defaulted_states {lead}
Defaulted state support.
This method identifies parser states where there is only one possible reduction action.
For such states, the parser can make a choose to make a rule reduction without consuming
the next look-ahead token.  This delayed invocation of the tokenizer can be useful in
certain kinds of advanced parsing situations where the lexer and parser interact with
each other or change states (i.e., manipulation of scope, lexer states, etc.).

See:  http://www.gnu.org/software/bison/manual/html_node/Default-Reductions.html#Default-Reductions

## LRParser.parsedebug {lead}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
parsedebug().

This is the debugging enabled version of parse().  All changes made to the
parsing engine should be made here.   Optimized versions of this function
are automatically created by the ply/ygen.py script.  This script cuts out
sections enclosed in markers such as this:

     #--! DEBUG
     statements
     #--! DEBUG

!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

## LRParser.parsedebug#assign:lookahead {lead}
--! parsedebug-start

## LRParser.parsedebug#assign:lookahead {trail}
Current lookahead symbol

## LRParser.parsedebug#assign:lookaheadstack {trail}
Stack of lookahead symbols

## LRParser.parsedebug#assign:actions {trail}
Local reference to action table (to avoid lookup on self.)

## LRParser.parsedebug#assign:goto {trail}
Local reference to goto table (to avoid lookup on self.)

## LRParser.parsedebug#assign:prod {trail}
Local reference to production list (to avoid lookup on self.)

## LRParser.parsedebug#assign:defaulted_states {trail}
Local reference to defaulted states

## LRParser.parsedebug#assign:pslice/arg:None {trail}
Production object passed to grammar rules

## LRParser.parsedebug#assign:errorcount {trail}
Used during error recovery

## LRParser.parsedebug#call:debug.info {lead}
--! DEBUG

## LRParser.parsedebug#call:debug.info/arg:'PLY: PARSE DEBUG START' {post}
--! DEBUG

## LRParser.parsedebug#if:not lexer {lead}
If no lexer was given, we will try to use the lex module

## LRParser.parsedebug#assign:pslice.lexer {lead}
Set up the lexer and parser objects on pslice

## LRParser.parsedebug#if:input is not None {lead}
If input was supplied, pass to lexer

## LRParser.parsedebug#if:tokenfunc is None/assign:get_token {lead}
Tokenize function

## LRParser.token {lead}
Set the parser() token method (sometimes used in error recovery)

## LRParser.parsedebug#assign:statestack {lead}
Set up the state and symbol stacks

## LRParser.parsedebug#assign:statestack {trail}
Stack of parsing states

## LRParser.parsedebug#assign:symstack {trail}
Stack of grammar symbols

## LRParser.parsedebug#assign:pslice.stack {trail}
Put in the production

## LRParser.parsedebug#assign:errtoken {trail}
Err token

## LRParser.parsedebug#call:statestack.append {lead}
The start state is assumed to be (0,$end)

## LRParser.parsedebug#assign:state {post}
Get the next symbol on the input.  If a lookahead symbol
is already set, we just use that. Otherwise, we'll pull
the next token off of the lookaheadstack or from the lexer

## LRParser.parsedebug#while:True/call:debug.debug~1 {lead}
--! DEBUG

## LRParser.parsedebug#while:True/call:debug.debug~2/arg:'State : %s' {post}
--! DEBUG

## LRParser.parsedebug#while:True/if:state not in defaulted_states/if:not lookahead/if:not lookaheadstack/assign:lookahead {trail}
Get the next token

## LRParser.parsedebug#while:True/if:state not in defaulted_states/assign:ltype {lead}
Check the action table

## LRParser.parsedebug#while:True/if:state not in defaulted_states/else/call:debug.debug {lead}
--! DEBUG

## LRParser.parsedebug#while:True/if:state not in defaulted_states/else/call:debug.debug/arg:'Defaulted state %s: Reduce using %d' {post}
--! DEBUG

## LRParser.parsedebug#while:True/call:debug.debug~3 {lead}
--! DEBUG

## LRParser.parsedebug#while:True/call:debug.debug~3 {post}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is not None/if:t > 0/call:statestack.append {lead}
shift a symbol on the stack

## LRParser.parsedebug#while:True/if:t is not None/if:t > 0/call:debug.debug {lead}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is not None/if:t > 0/call:debug.debug/arg:'Action : Shift and goto state %s' {post}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is not None/if:t > 0/if:errorcount {lead}
Decrease error count on successful shift

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/assign:p {lead}
reduce a symbol on the stack, emit a production

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/assign:sym {lead}
Get production function

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/assign:sym.type {trail}
Production name

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~1 {lead}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2 {lead}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/if:tracking {lead}
--! TRACKING

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/if:tracking {post}
--! TRACKING

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/assign:pslice.slice {lead}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
The code enclosed in this section is duplicated
below as a performance optimization.  Make sure
changes get made in both locations.

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/try/del:symstack[-plen:] {lead}
Call the grammar rule with our special slice object

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/try/call:debug.info {lead}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/try/call:symstack.append {lead}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/try/except:SyntaxError/call:lookaheadstack.append {lead}
If an error was set. Enter error recovery state

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/try/except:SyntaxError/call:lookaheadstack.append/arg:lookahead {trail}
Save the current lookahead token

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/try/except:SyntaxError/call:symstack.extend/arg:targ[1:-1] {trail}
Put the production slice back on the stack

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/try/except:SyntaxError/call:statestack.pop {trail}
Pop back one state (before the reduce)

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/continue {post}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/else/if:tracking {lead}
--! TRACKING

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/else/if:tracking {post}
--! TRACKING

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/else/assign:pslice.slice {lead}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
The code enclosed in this section is duplicated
above as a performance optimization.  Make sure
changes get made in both locations.

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/else/try/assign:self.state {lead}
Call the grammar rule with our special slice object

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/else/try/call:debug.info {lead}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/else/try/call:symstack.append {lead}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/else/try/except:SyntaxError/call:lookaheadstack.append {lead}
If an error was set. Enter error recovery state

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/else/try/except:SyntaxError/call:lookaheadstack.append/arg:lookahead {trail}
Save the current lookahead token

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/else/try/except:SyntaxError/call:statestack.pop {trail}
Pop back one state (before the reduce)

## LRParser.parsedebug#while:True/if:t is not None/if:t < 0/if:plen~2/else/continue {post}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

## LRParser.parsedebug#while:True/if:t is not None/if:t == 0/call:debug.info~1 {lead}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is not None/if:t == 0/return {lead}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is None/call:debug.error {lead}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is None/call:debug.error {post}
--! DEBUG

## LRParser.parsedebug#while:True/if:t is None/if:errorcount == 0 or self.errorok {lead}
We have some kind of parsing error here.  To handle
this, we are going to push the current token onto
the tokenstack and replace it with an 'error' token.
If there are any synchronization rules, they may
catch it.

In addition to pushing the error token, we call call
the user defined p_error() function if this is the
first syntax error.  This function is only called if
errorcount == 0.

## LRParser.parsedebug#while:True/if:t is None/if:errorcount == 0 or self.errorok/if:errtoken.type == '$end'/assign:errtoken {trail}
End of file!

## LRParser.parsedebug#while:True/if:t is None/if:errorcount == 0 or self.errorok/if:self.errorfunc/if:self.errorok/assign:lookahead {lead}
User must have done some kind of panic
mode recovery on their own.  The
returned token is the next lookahead

## LRParser.parsedebug#while:True/if:t is None/if:len(statestack) <= 1 and lookahead.type != '$end' {lead}
case 1:  the statestack only has 1 entry on it.  If we're in this state, the
entire parse has been rolled back and we're completely hosed.   The token is
discarded and we just keep going.

## LRParser.parsedebug#while:True/if:t is None/if:len(statestack) <= 1 and lookahead.type != '$end'/del:lookaheadstack[:] {lead}
Nuke the pushback stack

## LRParser.parsedebug#while:True/if:t is None/if:lookahead.type == '$end' {lead~1}
case 2: the statestack has a couple of entries on it, but we're
at the end of the file. nuke the top entry and generate an error token

## LRParser.parsedebug#while:True/if:t is None/if:lookahead.type == '$end' {lead~2}
Start nuking entries on the stack

## LRParser.parsedebug#while:True/if:t is None/if:lookahead.type == '$end'/return {lead}
Whoa. We're really hosed here. Bail out

## LRParser.parsedebug#while:True/if:t is None/if:lookahead.type != 'error'/if:sym.type == 'error'/if:tracking {lead}
Hmmm. Error is on top of stack, we'll just nuke input
symbol and continue
--! TRACKING

## LRParser.parsedebug#while:True/if:t is None/if:lookahead.type != 'error'/if:sym.type == 'error'/assign:lookahead {lead}
--! TRACKING

## LRParser.parsedebug#while:True/if:t is None/if:lookahead.type != 'error'/assign:t {lead}
Create the error symbol for the first time and make it the new lookahead symbol

## LRParser.parsedebug#while:True/if:t is None/if:lookahead.type != 'error'/else/if:tracking {lead}
--! TRACKING

## LRParser.parsedebug#while:True/if:t is None/if:lookahead.type != 'error'/else/call:statestack.pop {lead}
--! TRACKING

## LRParser.parsedebug#while:True/raise:RuntimeError {lead}
Call an error function here

## LRParser.parsedebug#while:True {post}
--! parsedebug-end

## LRParser.parseopt {lead}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
parseopt().

Optimized version of parse() method.  DO NOT EDIT THIS CODE DIRECTLY!
This code is automatically generated by the ply/ygen.py script. Make
changes to the parsedebug() method instead.
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

## LRParser.parseopt#assign:lookahead {lead}
--! parseopt-start

## LRParser.parseopt#assign:lookahead {trail}
Current lookahead symbol

## LRParser.parseopt#assign:lookaheadstack {trail}
Stack of lookahead symbols

## LRParser.parseopt#assign:actions {trail}
Local reference to action table (to avoid lookup on self.)

## LRParser.parseopt#assign:goto {trail}
Local reference to goto table (to avoid lookup on self.)

## LRParser.parseopt#assign:prod {trail}
Local reference to production list (to avoid lookup on self.)

## LRParser.parseopt#assign:defaulted_states {trail}
Local reference to defaulted states

## LRParser.parseopt#assign:pslice/arg:None {trail}
Production object passed to grammar rules

## LRParser.parseopt#assign:errorcount {trail}
Used during error recovery

## LRParser.parseopt#if:not lexer {lead}
If no lexer was given, we will try to use the lex module

## LRParser.parseopt#assign:pslice.lexer {lead}
Set up the lexer and parser objects on pslice

## LRParser.parseopt#if:input is not None {lead}
If input was supplied, pass to lexer

## LRParser.parseopt#if:tokenfunc is None/assign:get_token {lead}
Tokenize function

## LRParser.parseopt#assign:self.token {lead}
Set the parser() token method (sometimes used in error recovery)

## LRParser.parseopt#assign:statestack {lead}
Set up the state and symbol stacks

## LRParser.parseopt#assign:statestack {trail}
Stack of parsing states

## LRParser.parseopt#assign:symstack {trail}
Stack of grammar symbols

## LRParser.parseopt#assign:pslice.stack {trail}
Put in the production

## LRParser.parseopt#assign:errtoken {trail}
Err token

## LRParser.parseopt#call:statestack.append {lead}
The start state is assumed to be (0,$end)

## LRParser.parseopt#assign:state {post}
Get the next symbol on the input.  If a lookahead symbol
is already set, we just use that. Otherwise, we'll pull
the next token off of the lookaheadstack or from the lexer

## LRParser.parseopt#while:True/if:state not in defaulted_states/if:not lookahead/if:not lookaheadstack/assign:lookahead {trail}
Get the next token

## LRParser.parseopt#while:True/if:state not in defaulted_states/assign:ltype {lead}
Check the action table

## LRParser.parseopt#while:True/if:t is not None/if:t > 0/call:statestack.append {lead}
shift a symbol on the stack

## LRParser.parseopt#while:True/if:t is not None/if:t > 0/if:errorcount {lead}
Decrease error count on successful shift

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/assign:p {lead}
reduce a symbol on the stack, emit a production

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/assign:sym {lead}
Get production function

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/assign:sym.type {trail}
Production name

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/if:tracking {lead}
--! TRACKING

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/if:tracking {post}
--! TRACKING

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/assign:pslice.slice {lead}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
The code enclosed in this section is duplicated
below as a performance optimization.  Make sure
changes get made in both locations.

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/try/del:symstack[-plen:] {lead}
Call the grammar rule with our special slice object

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/try/except:SyntaxError/call:lookaheadstack.append {lead}
If an error was set. Enter error recovery state

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/try/except:SyntaxError/call:lookaheadstack.append/arg:lookahead {trail}
Save the current lookahead token

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/try/except:SyntaxError/call:symstack.extend/arg:targ[1:-1] {trail}
Put the production slice back on the stack

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/try/except:SyntaxError/call:statestack.pop {trail}
Pop back one state (before the reduce)

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/continue {post}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/else/if:tracking {lead}
--! TRACKING

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/else/if:tracking {post}
--! TRACKING

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/else/assign:pslice.slice {lead}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
The code enclosed in this section is duplicated
above as a performance optimization.  Make sure
changes get made in both locations.

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/else/try/assign:self.state {lead}
Call the grammar rule with our special slice object

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/else/try/except:SyntaxError/call:lookaheadstack.append {lead}
If an error was set. Enter error recovery state

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/else/try/except:SyntaxError/call:lookaheadstack.append/arg:lookahead {trail}
Save the current lookahead token

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/else/try/except:SyntaxError/call:statestack.pop {trail}
Pop back one state (before the reduce)

## LRParser.parseopt#while:True/if:t is not None/if:t < 0/if:plen/else/continue {post}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

## LRParser.parseopt#while:True/if:t is None/if:errorcount == 0 or self.errorok {lead}
We have some kind of parsing error here.  To handle
this, we are going to push the current token onto
the tokenstack and replace it with an 'error' token.
If there are any synchronization rules, they may
catch it.

In addition to pushing the error token, we call call
the user defined p_error() function if this is the
first syntax error.  This function is only called if
errorcount == 0.

## LRParser.parseopt#while:True/if:t is None/if:errorcount == 0 or self.errorok/if:errtoken.type == '$end'/assign:errtoken {trail}
End of file!

## LRParser.parseopt#while:True/if:t is None/if:errorcount == 0 or self.errorok/if:self.errorfunc/if:self.errorok/assign:lookahead {lead}
User must have done some kind of panic
mode recovery on their own.  The
returned token is the next lookahead

## LRParser.parseopt#while:True/if:t is None/if:len(statestack) <= 1 and lookahead.type != '$end' {lead}
case 1:  the statestack only has 1 entry on it.  If we're in this state, the
entire parse has been rolled back and we're completely hosed.   The token is
discarded and we just keep going.

## LRParser.parseopt#while:True/if:t is None/if:len(statestack) <= 1 and lookahead.type != '$end'/del:lookaheadstack[:] {lead}
Nuke the pushback stack

## LRParser.parseopt#while:True/if:t is None/if:lookahead.type == '$end' {lead~1}
case 2: the statestack has a couple of entries on it, but we're
at the end of the file. nuke the top entry and generate an error token

## LRParser.parseopt#while:True/if:t is None/if:lookahead.type == '$end' {lead~2}
Start nuking entries on the stack

## LRParser.parseopt#while:True/if:t is None/if:lookahead.type == '$end'/return {lead}
Whoa. We're really hosed here. Bail out

## LRParser.parseopt#while:True/if:t is None/if:lookahead.type != 'error'/if:sym.type == 'error'/if:tracking {lead}
Hmmm. Error is on top of stack, we'll just nuke input
symbol and continue
--! TRACKING

## LRParser.parseopt#while:True/if:t is None/if:lookahead.type != 'error'/if:sym.type == 'error'/assign:lookahead {lead}
--! TRACKING

## LRParser.parseopt#while:True/if:t is None/if:lookahead.type != 'error'/assign:t {lead}
Create the error symbol for the first time and make it the new lookahead symbol

## LRParser.parseopt#while:True/if:t is None/if:lookahead.type != 'error'/else/if:tracking {lead}
--! TRACKING

## LRParser.parseopt#while:True/if:t is None/if:lookahead.type != 'error'/else/call:statestack.pop {lead}
--! TRACKING

## LRParser.parseopt#while:True/raise:RuntimeError {lead}
Call an error function here

## LRParser.parseopt#while:True {post}
--! parseopt-end

## LRParser.parseopt_notrack {lead}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
parseopt_notrack().

Optimized version of parseopt() with line number tracking removed.
DO NOT EDIT THIS CODE DIRECTLY. This code is automatically generated
by the ply/ygen.py script. Make changes to the parsedebug() method instead.
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

## LRParser.parseopt_notrack#assign:lookahead {lead}
--! parseopt-notrack-start

## LRParser.parseopt_notrack#assign:lookahead {trail}
Current lookahead symbol

## LRParser.parseopt_notrack#assign:lookaheadstack {trail}
Stack of lookahead symbols

## LRParser.parseopt_notrack#assign:actions {trail}
Local reference to action table (to avoid lookup on self.)

## LRParser.parseopt_notrack#assign:goto {trail}
Local reference to goto table (to avoid lookup on self.)

## LRParser.parseopt_notrack#assign:prod {trail}
Local reference to production list (to avoid lookup on self.)

## LRParser.parseopt_notrack#assign:defaulted_states {trail}
Local reference to defaulted states

## LRParser.parseopt_notrack#assign:pslice/arg:None {trail}
Production object passed to grammar rules

## LRParser.parseopt_notrack#assign:errorcount {trail}
Used during error recovery

## LRParser.parseopt_notrack#if:not lexer {lead}
If no lexer was given, we will try to use the lex module

## LRParser.parseopt_notrack#assign:pslice.lexer {lead}
Set up the lexer and parser objects on pslice

## LRParser.parseopt_notrack#if:input is not None {lead}
If input was supplied, pass to lexer

## LRParser.parseopt_notrack#if:tokenfunc is None/assign:get_token {lead}
Tokenize function

## LRParser.parseopt_notrack#assign:self.token {lead}
Set the parser() token method (sometimes used in error recovery)

## LRParser.parseopt_notrack#assign:statestack {lead}
Set up the state and symbol stacks

## LRParser.parseopt_notrack#assign:statestack {trail}
Stack of parsing states

## LRParser.parseopt_notrack#assign:symstack {trail}
Stack of grammar symbols

## LRParser.parseopt_notrack#assign:pslice.stack {trail}
Put in the production

## LRParser.parseopt_notrack#assign:errtoken {trail}
Err token

## LRParser.parseopt_notrack#call:statestack.append {lead}
The start state is assumed to be (0,$end)

## LRParser.parseopt_notrack#assign:state {post}
Get the next symbol on the input.  If a lookahead symbol
is already set, we just use that. Otherwise, we'll pull
the next token off of the lookaheadstack or from the lexer

## LRParser.parseopt_notrack#while:True/if:state not in defaulted_states/if:not lookahead/if:not lookaheadstack/assign:lookahead {trail}
Get the next token

## LRParser.parseopt_notrack#while:True/if:state not in defaulted_states/assign:ltype {lead}
Check the action table

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t > 0/call:statestack.append {lead}
shift a symbol on the stack

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t > 0/if:errorcount {lead}
Decrease error count on successful shift

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/assign:p {lead}
reduce a symbol on the stack, emit a production

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/assign:sym {lead}
Get production function

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/assign:sym.type {trail}
Production name

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/assign:pslice.slice {lead}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
The code enclosed in this section is duplicated
below as a performance optimization.  Make sure
changes get made in both locations.

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/try/del:symstack[-plen:] {lead}
Call the grammar rule with our special slice object

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/try/except:SyntaxError/call:lookaheadstack.append {lead}
If an error was set. Enter error recovery state

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/try/except:SyntaxError/call:lookaheadstack.append/arg:lookahead {trail}
Save the current lookahead token

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/try/except:SyntaxError/call:symstack.extend/arg:targ[1:-1] {trail}
Put the production slice back on the stack

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/try/except:SyntaxError/call:statestack.pop {trail}
Pop back one state (before the reduce)

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/continue {post}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/else/assign:pslice.slice {lead}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
The code enclosed in this section is duplicated
above as a performance optimization.  Make sure
changes get made in both locations.

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/else/try/assign:self.state {lead}
Call the grammar rule with our special slice object

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/else/try/except:SyntaxError/call:lookaheadstack.append {lead}
If an error was set. Enter error recovery state

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/else/try/except:SyntaxError/call:lookaheadstack.append/arg:lookahead {trail}
Save the current lookahead token

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/else/try/except:SyntaxError/call:statestack.pop {trail}
Pop back one state (before the reduce)

## LRParser.parseopt_notrack#while:True/if:t is not None/if:t < 0/if:plen/else/continue {post}
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

## LRParser.parseopt_notrack#while:True/if:t is None/if:errorcount == 0 or self.errorok {lead}
We have some kind of parsing error here.  To handle
this, we are going to push the current token onto
the tokenstack and replace it with an 'error' token.
If there are any synchronization rules, they may
catch it.

In addition to pushing the error token, we call call
the user defined p_error() function if this is the
first syntax error.  This function is only called if
errorcount == 0.

## LRParser.parseopt_notrack#while:True/if:t is None/if:errorcount == 0 or self.errorok/if:errtoken.type == '$end'/assign:errtoken {trail}
End of file!

## LRParser.parseopt_notrack#while:True/if:t is None/if:errorcount == 0 or self.errorok/if:self.errorfunc/if:self.errorok/assign:lookahead {lead}
User must have done some kind of panic
mode recovery on their own.  The
returned token is the next lookahead

## LRParser.parseopt_notrack#while:True/if:t is None/if:len(statestack) <= 1 and lookahead.type != '$end' {lead}
case 1:  the statestack only has 1 entry on it.  If we're in this state, the
entire parse has been rolled back and we're completely hosed.   The token is
discarded and we just keep going.

## LRParser.parseopt_notrack#while:True/if:t is None/if:len(statestack) <= 1 and lookahead.type != '$end'/del:lookaheadstack[:] {lead}
Nuke the pushback stack

## LRParser.parseopt_notrack#while:True/if:t is None/if:lookahead.type == '$end' {lead~1}
case 2: the statestack has a couple of entries on it, but we're
at the end of the file. nuke the top entry and generate an error token

## LRParser.parseopt_notrack#while:True/if:t is None/if:lookahead.type == '$end' {lead~2}
Start nuking entries on the stack

## LRParser.parseopt_notrack#while:True/if:t is None/if:lookahead.type == '$end'/return {lead}
Whoa. We're really hosed here. Bail out

## LRParser.parseopt_notrack#while:True/if:t is None/if:lookahead.type != 'error'/if:sym.type == 'error'/assign:lookahead {lead}
Hmmm. Error is on top of stack, we'll just nuke input
symbol and continue

## LRParser.parseopt_notrack#while:True/if:t is None/if:lookahead.type != 'error'/assign:t {lead}
Create the error symbol for the first time and make it the new lookahead symbol

## LRParser.parseopt_notrack#while:True/raise:RuntimeError {lead}
Call an error function here

## LRParser.parseopt_notrack#while:True {post}
--! parseopt-notrack-end

## _is_identifier {lead~1}
-----------------------------------------------------------------------------
                         === Grammar Representation ===

The following functions, classes, and variables are used to represent and
manipulate the rules that make up a grammar.
-----------------------------------------------------------------------------

## _is_identifier {lead~2}
regex matching identifiers

## Production {lead}
-----------------------------------------------------------------------------
class Production:

This class stores the raw information about a single production or grammar rule.
A grammar rule refers to a specification such as this:

      expr : expr PLUS term

Here are the basic attributes defined on all productions

      name     - Name of the production.  For example 'expr'
      prod     - A list of symbols on the right side ['expr','PLUS','term']
      prec     - Production precedence level
      number   - Production number.
      func     - Function that executes on reduce
      file     - File where production function is defined
      lineno   - Line number where production function is defined

The following attributes are defined or optional.

      len       - Length of the production (number of symbols on right hand side)
      usyms     - Set of unique symbols found in the production
-----------------------------------------------------------------------------

## Production.len {lead}
Internal settings used during table construction

## Production.len#arg:self.prod {trail}
Length of the production

## Production.usyms {lead}
Create a list of unique production symbols used in the production

## Production.lr_items {lead}
List of all LR items for the production

## Production.__init__#if:self.prod {lead}
Create a string representation

## Production.lr_item {lead}
Return the nth lr_item from the production (or None if at the end)

## Production.lr_item#try~1 {lead}
Precompute the list of productions immediately following.

## Production.bind {lead}
Bind the production function name to a callable

## MiniProduction {lead}
This class serves as a minimal standin for Production objects when
reading table data from files.   It only contains information
actually used by the LR parsing engine, plus some additional
debugging information.

## MiniProduction.bind {lead}
Bind the production function name to a callable

## LRItem {lead}
-----------------------------------------------------------------------------
class LRItem

This class represents a specific stage of parsing a production rule.  For
example:

      expr : expr . PLUS term

In the above, the "." represents the current location of the parse.  Here
basic attributes:

      name       - Name of the production.  For example 'expr'
      prod       - A list of symbols on the right side ['expr','.', 'PLUS','term']
      number     - Production number.

      lr_next      Next LR item. Example, if we are ' expr -> expr . PLUS term'
                   then lr_next refers to 'expr -> expr PLUS . term'
      lr_index   - LR item index (location of the ".") in the prod list.
      lookaheads - LALR lookahead symbols for this item
      len        - Length of the production (number of symbols on right hand side)
      lr_after    - List of all productions that immediately follow
      lr_before   - Grammar symbol immediately before
-----------------------------------------------------------------------------

## rightmost_terminal {lead}
-----------------------------------------------------------------------------
rightmost_terminal()

Return the rightmost terminal from a list of symbols.  Used in add_production()
-----------------------------------------------------------------------------

## GrammarError {lead}
-----------------------------------------------------------------------------
                          === GRAMMAR CLASS ===

The following class represents the contents of the specified grammar along
with various computed properties such as first sets, follow sets, LR items, etc.
This data is used for critical parts of the table generation process later.
-----------------------------------------------------------------------------

## Grammar.Productions#item:None {trail}
A list of all of the productions.  The first

## Grammar.Productions#item:None {post}
entry is always reserved for the purpose of
building an augmented grammar

## Grammar.Prodnames {trail}
A dictionary mapping the names of nonterminals to a list of all

## Grammar.Prodnames {post}
productions of that nonterminal.

## Grammar.Prodmap {trail}
A dictionary that is only used to detect duplicate

## Grammar.Prodmap {post}
productions.

## Grammar.Terminals {trail}
A dictionary mapping the names of terminal symbols to a

## Grammar.Terminals {post}
list of the rules where they are used.

## Grammar.Nonterminals {trail}
A dictionary mapping names of nonterminals to a list

## Grammar.Nonterminals {post}
of rule numbers where they are used.

## Grammar.First {trail}
A dictionary of precomputed FIRST(x) symbols

## Grammar.Follow {trail}
A dictionary of precomputed FOLLOW(x) symbols

## Grammar.Precedence {trail}
Precedence rules for each terminal. Contains tuples of the

## Grammar.Precedence {post}
form ('right',level) or ('nonassoc', level) or ('left',level)

## Grammar.UsedPrecedence {trail}
Precedence rules that were actually used by the grammer.

## Grammar.UsedPrecedence {post}
This is only used to provide error checking and to generate
a warning about unused precedence rules.

## Grammar.Start {trail}
Starting symbol for the grammar

## Grammar.set_precedence {lead}
-----------------------------------------------------------------------------
set_precedence()

Sets the precedence for a given terminal. assoc is the associativity such as
'left','right', or 'nonassoc'.  level is a numeric level.

-----------------------------------------------------------------------------

## Grammar.add_production {lead}
-----------------------------------------------------------------------------
add_production()

Given an action function, this function assembles a production rule and
computes its precedence level.

The production rule is supplied as a list of symbols.   For example,
a rule such as 'expr : expr PLUS term' has a production name of 'expr' and
symbols ['expr','PLUS','term'].

Precedence is determined by the precedence of the right-most non-terminal
or the precedence of a terminal specified by %prec.

A variety of error checks are performed to make sure production symbols
are valid and that %prec is used correctly.
-----------------------------------------------------------------------------

## Grammar.add_production#for:n, s in enumerate(syms) {lead}
Look for literal tokens

## Grammar.add_production#if:'%prec' in syms {lead}
Determine the precedence level

## Grammar.add_production#if:'%prec' in syms/del:syms[-2:] {trail}
Drop %prec from the rule

## Grammar.add_production#if:'%prec' in syms/else/assign:precname {lead}
If no %prec, precedence is determined by the rightmost terminal symbol

## Grammar.add_production#assign:map {lead}
See if the rule is already in the rulemap

## Grammar.add_production#assign:pnumber {lead}
From this point on, everything is valid.  Create a new Production instance

## Grammar.add_production#for:t in syms {lead}
Add the production number to Terminals and Nonterminals

## Grammar.add_production#assign:p {lead}
Create a production and add it to the list of productions

## Grammar.add_production#try {lead}
Add to the global productions list

## Grammar.set_start {lead}
-----------------------------------------------------------------------------
set_start()

Sets the starting symbol and creates the augmented grammar.  Production
rule 0 is S' -> start where start is the start symbol.
-----------------------------------------------------------------------------

## Grammar.find_unreachable {lead}
-----------------------------------------------------------------------------
find_unreachable()

Find all of the nonterminal symbols that can't be reached from the starting
symbol.  Returns a list of nonterminals that can't be reached.
-----------------------------------------------------------------------------

## Grammar.find_unreachable.mark_reachable_from {lead}
Mark all symbols that are reachable from a symbol s

## Grammar.infinite_cycles {lead}
-----------------------------------------------------------------------------
infinite_cycles()

This function looks at the various parsing rules and tries to detect
infinite recursion cycles (grammar rules where there is no possible way
to derive a string of only terminals).
-----------------------------------------------------------------------------

## Grammar.infinite_cycles#for:t in self.Terminals {lead}
Terminals:

## Grammar.infinite_cycles#for:n in self.Nonterminals {lead~1}
Nonterminals:

## Grammar.infinite_cycles#for:n in self.Nonterminals {lead~2}
Initialize to false:

## Grammar.infinite_cycles#while:True {lead}
Then propagate termination until no change:

## Grammar.infinite_cycles#while:True/for:(n, pl) in self.Prodnames.items()/for:p in pl {lead}
Nonterminal n terminates iff any of its productions terminates.

## Grammar.infinite_cycles#while:True/for:(n, pl) in self.Prodnames.items()/for:p in pl/for:s in p.prod {lead}
Production p terminates iff all of its rhs symbols terminate.

## Grammar.infinite_cycles#while:True/for:(n, pl) in self.Prodnames.items()/for:p in pl/for:s in p.prod/if:not terminates[s]/assign:p_terminates {lead}
The symbol s does not terminate,
so production p does not terminate.

## Grammar.infinite_cycles#while:True/for:(n, pl) in self.Prodnames.items()/for:p in pl/for:s in p.prod/else/assign:p_terminates {lead}
didn't break from the loop,
so every symbol s terminates
so production p terminates.

## Grammar.infinite_cycles#while:True/for:(n, pl) in self.Prodnames.items()/for:p in pl/if:p_terminates/if:not terminates[n] {lead}
symbol n terminates!

## Grammar.infinite_cycles#while:True/for:(n, pl) in self.Prodnames.items()/for:p in pl/if:p_terminates/break {lead}
Don't need to consider any more productions for this n.

## Grammar.infinite_cycles#for:(s, term) in terminates.items()/if:not term/if:s not in self.Prodnames and s not in self.Terminals and s != 'error'/pass {lead}
s is used-but-not-defined, and we've already warned of that,
so it would be overkill to say that it's also non-terminating.

## Grammar.undefined_symbols {lead}
-----------------------------------------------------------------------------
undefined_symbols()

Find all symbols that were used the grammar, but not defined as tokens or
grammar rules.  Returns a list of tuples (sym, prod) where sym in the symbol
and prod is the production where the symbol was used.
-----------------------------------------------------------------------------

## Grammar.unused_terminals {lead}
-----------------------------------------------------------------------------
unused_terminals()

Find all terminals that were defined, but not used by the grammar.  Returns
a list of all symbols.
-----------------------------------------------------------------------------

## Grammar.unused_rules {lead}
------------------------------------------------------------------------------
unused_rules()

Find all grammar rules that were defined,  but not used (maybe not reachable)
Returns a list of productions.
------------------------------------------------------------------------------

## Grammar.unused_precedence {lead}
-----------------------------------------------------------------------------
unused_precedence()

Returns a list of tuples (term,precedence) corresponding to precedence
rules that were never used by the grammar.  term is the name of the terminal
on which precedence was applied and precedence is a string such as 'left' or
'right' corresponding to the type of precedence.
-----------------------------------------------------------------------------

## Grammar._first {lead}
-------------------------------------------------------------------------
_first()

Compute the value of FIRST1(beta) where beta is a tuple of symbols.

During execution of compute_first1, the result may be incomplete.
Afterward (e.g., when called from compute_follow()), it will be complete.
-------------------------------------------------------------------------

## Grammar._first#assign:result {lead}
We are computing First(x1,x2,x3,...,xn)

## Grammar._first#for:x in beta/for:f in self.First[x] {lead}
Add all the non-<empty> symbols of First[x] to the result.

## Grammar._first#for:x in beta/if:x_produces_empty/pass {lead}
We have to consider the next x in beta,
i.e. stay in the loop.

## Grammar._first#for:x in beta/if:x_produces_empty/else/break {lead}
We don't have to consider any further symbols in beta.

## Grammar._first#for:x in beta/else/call:result.append {lead}
There was no 'break' from the loop,
so x_produces_empty was true for all x in beta,
so beta produces empty as well.

## Grammar.compute_first {lead}
-------------------------------------------------------------------------
compute_first()

Compute the value of FIRST1(X) for all symbols
-------------------------------------------------------------------------

## Grammar.compute_first#for:t in self.Terminals {lead}
Terminals:

## Grammar.compute_first#for:n in self.Nonterminals {lead~1}
Nonterminals:

## Grammar.compute_first#for:n in self.Nonterminals {lead~2}
Initialize to the empty set:

## Grammar.compute_first#while:True {lead}
Then propagate symbols until no change:

## Grammar.compute_follow {lead}
---------------------------------------------------------------------
compute_follow()

Computes all of the follow sets for every non-terminal symbol.  The
follow set is the set of all symbols that might follow a given
non-terminal.  See the Dragon book, 2nd Ed. p. 189.
---------------------------------------------------------------------

## Grammar.compute_follow#if:self.Follow {lead}
If already computed, return the result

## Grammar.compute_follow#if:not self.First {lead}
If first sets not computed yet, do that first.

## Grammar.compute_follow#for:k in self.Nonterminals {lead}
Add '$end' to the follow list of the start symbol

## Grammar.compute_follow#while:True/for:p in self.Productions[1:]/for:i, B in enumerate(p.prod) {lead}
Here is the production set

## Grammar.compute_follow#while:True/for:p in self.Productions[1:]/for:i, B in enumerate(p.prod)/if:B in self.Nonterminals/assign:fst {lead}
Okay. We got a non-terminal in a production

## Grammar.compute_follow#while:True/for:p in self.Productions[1:]/for:i, B in enumerate(p.prod)/if:B in self.Nonterminals/if:hasempty or i == (len(p.prod)-1)/for:f in self.Follow[p.name] {lead}
Add elements of follow(a) to follow(b)

## Grammar.build_lritems {lead}
-----------------------------------------------------------------------------
build_lritems()

This function walks the list of productions and builds a complete set of the
LR items.  The LR items are stored in two ways:  First, they are uniquely
numbered and placed in the list _lritems.  Second, a linked list of LR items
is built for each production.  For example:

  E -> E PLUS E

Creates the list

 [E -> . E PLUS E, E -> E . PLUS E, E -> E PLUS . E, E -> E PLUS E . ]
-----------------------------------------------------------------------------

## Grammar.build_lritems#for:p in self.Productions/while:True/if:i > len(p)/else/try~1 {lead}
Precompute the list of productions immediately following

## VersionError {lead}
-----------------------------------------------------------------------------
                           == Class LRTable ==

This basic class represents a basic table of LR parsing information.
Methods for generating the tables are not defined here.  They are defined
in the derived class LRGeneratedTable.
-----------------------------------------------------------------------------

## LRTable.bind_callables {lead}
Bind all production function names to callable objects in pdict

## digraph {lead~1}
-----------------------------------------------------------------------------
                          === LR Generator ===

The following classes and functions are used to generate LR parsing tables on
a grammar.
-----------------------------------------------------------------------------

## digraph {lead~2}
-----------------------------------------------------------------------------
digraph()
traverse()

The following two functions are used to compute set valued functions
of the form:

    F(x) = F'(x) U U{F(y) | x R y}

This is used to compute the values of Read() sets as well as FOLLOW sets
in LALR(1) generation.

Inputs:  X    - An input set
         R    - A relation
         FP   - Set-valued function
------------------------------------------------------------------------------

## traverse#assign:F[x]/arg:x {trail}
F(X) <- F'(x)

## traverse#assign:rel/arg:x {trail}
Get y's related to x

## LRGeneratedTable {lead}
-----------------------------------------------------------------------------
                            == LRGeneratedTable ==

This class implements the LR table generation algorithm.  There are no
public methods except for write()
-----------------------------------------------------------------------------

## LRGeneratedTable.__init__#if:not log {lead}
Set up the logger

## LRGeneratedTable.lr_action {lead}
Internal attributes

## LRGeneratedTable.lr_action {trail}
Action table

## LRGeneratedTable.lr_goto {trail}
Goto table

## LRGeneratedTable.lr_productions {trail}
Copy of grammar Production array

## LRGeneratedTable.lr_goto_cache {trail}
Cache of computed gotos

## LRGeneratedTable.lr0_cidhash {trail}
Cache of closures

## LRGeneratedTable._add_count {trail}
Internal counter used to detect cycles

## LRGeneratedTable.sr_conflict {lead}
Diagonistic information filled in by the table generator

## LRGeneratedTable.conflicts {trail}
List of conflicts

## LRGeneratedTable.__init__#call:self.grammar.build_lritems {lead}
Build the tables

## LRGeneratedTable.lr0_closure {lead}
Compute the LR(0) closure operation on I, where I is a set of LR(0) items.

## LRGeneratedTable.lr0_closure#assign:J {lead}
Add everything in I to J

## LRGeneratedTable.lr0_closure#while:didadd/for:j in J/for:x in j.lr_after/call:J.append {lead}
Add B --> .G to J

## LRGeneratedTable.lr0_goto {lead}
Compute the LR(0) goto function goto(I,X) where I is a set
of LR(0) items and X is a grammar symbol.   This function is written
in a way that guarantees uniqueness of the generated goto sets
(i.e. the same goto set will never be returned as two different Python
objects).  With uniqueness, we can later do fast set comparisons using
id(obj) instead of element-wise comparison.

## LRGeneratedTable.lr0_goto#assign:g~1 {lead}
First we look for a previously cached entry

## LRGeneratedTable.lr0_goto#assign:s {lead}
Now we generate the goto set in a way that guarantees uniqueness
of the result

## LRGeneratedTable.lr0_items {lead}
Compute the LR(0) sets of item function

## LRGeneratedTable.lr0_items#assign:i~2 {lead}
Loop over the items in C and each grammar symbols

## LRGeneratedTable.lr0_items#while:i < len(C)/assign:asyms {lead}
Collect all of the symbols that could possibly be in the goto(I,X) sets

## LRGeneratedTable.compute_nullable_nonterminals {lead~1}
-----------------------------------------------------------------------------
                      ==== LALR(1) Parsing ====

LALR(1) parsing is almost exactly the same as SLR except that instead of
relying upon Follow() sets when performing reductions, a more selective
lookahead set that incorporates the state of the LR(0) machine is utilized.
Thus, we mainly just have to focus on calculating the lookahead sets.

The method used here is due to DeRemer and Pennelo (1982).

DeRemer, F. L., and T. J. Pennelo: "Efficient Computation of LALR(1)
    Lookahead Sets", ACM Transactions on Programming Languages and Systems,
    Vol. 4, No. 4, Oct. 1982, pp. 615-649

Further details can also be found in:

 J. Tremblay and P. Sorenson, "The Theory and Practice of Compiler Writing",
     McGraw-Hill Book Company, (1985).

-----------------------------------------------------------------------------

## LRGeneratedTable.compute_nullable_nonterminals {lead~2}
-----------------------------------------------------------------------------
compute_nullable_nonterminals()

Creates a dictionary containing all of the non-terminals that might produce
an empty production.
-----------------------------------------------------------------------------

## LRGeneratedTable.find_nonterminal_transitions {lead}
-----------------------------------------------------------------------------
find_nonterminal_trans(C)

Given a set of LR(0) items, this functions finds all of the non-terminal
transitions.    These are transitions in which a dot appears immediately before
a non-terminal.   Returns a list of tuples of the form (state,N) where state
is the state number and N is the nonterminal symbol.

The input C is the set of LR(0) items.
-----------------------------------------------------------------------------

## LRGeneratedTable.dr_relation {lead}
-----------------------------------------------------------------------------
dr_relation()

Computes the DR(p,A) relationships for non-terminal transitions.  The input
is a tuple (state,N) where state is a number and N is a nonterminal symbol.

Returns a list of terminals.
-----------------------------------------------------------------------------

## LRGeneratedTable.dr_relation#if:state == 0 and N == self.grammar.Productions[0].prod[0] {lead}
This extra bit is to handle the start state

## LRGeneratedTable.reads_relation {lead}
-----------------------------------------------------------------------------
reads_relation()

Computes the READS() relation (p,A) READS (t,C).
-----------------------------------------------------------------------------

## LRGeneratedTable.reads_relation#assign:rel {lead}
Look for empty transitions

## LRGeneratedTable.compute_lookback_includes {lead}
-----------------------------------------------------------------------------
compute_lookback_includes()

Determines the lookback and includes relations

LOOKBACK:

This relation is determined by running the LR(0) state machine forward.
For example, starting with a production "N : . A B C", we run it forward
to obtain "N : A B C ."   We then build a relationship between this final
state and the starting state.   These relationships are stored in a dictionary
lookdict.

INCLUDES:

Computes the INCLUDE() relation (p,A) INCLUDES (p',B).

This relation is used to determine non-terminal transitions that occur
inside of other non-terminal transition states.   (p,A) INCLUDES (p', B)
if the following holds:

      B -> LAT, where T -> epsilon and p' -L-> p

L is essentially a prefix (which may be empty), T is a suffix that must be
able to derive an empty string.  State p' must lead to state p with the string L.

-----------------------------------------------------------------------------

## LRGeneratedTable.compute_lookback_includes#assign:lookdict {trail}
Dictionary of lookback relations

## LRGeneratedTable.compute_lookback_includes#assign:includedict {trail}
Dictionary of include relations

## LRGeneratedTable.compute_lookback_includes#assign:dtrans {lead}
Make a dictionary of non-terminal transitions

## LRGeneratedTable.compute_lookback_includes#for:state, N in trans {lead}
Loop over all transitions and compute lookbacks and includes

## LRGeneratedTable.compute_lookback_includes#for:state, N in trans/for:p in C[state]/assign:lr_index {lead}
Okay, we have a name match.  We now follow the production all the way
through the state machine until we get the . on the right hand side

## LRGeneratedTable.compute_lookback_includes#for:state, N in trans/for:p in C[state]/while:lr_index < p.len - 1/if:(j, t) in dtrans {lead}
Check to see if this symbol and state are a non-terminal transition

## LRGeneratedTable.compute_lookback_includes#for:state, N in trans/for:p in C[state]/while:lr_index < p.len - 1/if:(j, t) in dtrans/assign:li {lead}
Yes.  Okay, there is some chance that this is an includes relation
the only way to know for certain is whether the rest of the
production derives empty

## LRGeneratedTable.compute_lookback_includes#for:state, N in trans/for:p in C[state]/while:lr_index < p.len - 1/if:(j, t) in dtrans/while:li < p.len/if:p.prod[li] in self.grammar.Terminals/break {trail}
No forget it

## LRGeneratedTable.compute_lookback_includes#for:state, N in trans/for:p in C[state]/while:lr_index < p.len - 1/if:(j, t) in dtrans/while:li < p.len/else/call:includes.append {lead}
Appears to be a relation between (j,t) and (state,N)

## LRGeneratedTable.compute_lookback_includes#for:state, N in trans/for:p in C[state]/while:lr_index < p.len - 1/assign:g/arg:C[j] {trail}
Go to next set

## LRGeneratedTable.compute_lookback_includes#for:state, N in trans/for:p in C[state]/while:lr_index < p.len - 1/assign:j/arg:id(g)/arg:g {trail}
Go to next state

## LRGeneratedTable.compute_lookback_includes#for:state, N in trans/for:p in C[state]/for:r in C[j] {lead}
When we get here, j is the final state, now we have to locate the production

## LRGeneratedTable.compute_lookback_includes#for:state, N in trans/for:p in C[state]/for:r in C[j]/while:i < r.lr_index {lead}
This look is comparing a production ". A B C" with "A B C ."

## LRGeneratedTable.compute_read_sets {lead}
-----------------------------------------------------------------------------
compute_read_sets()

Given a set of LR(0) items, this function computes the read sets.

Inputs:  C        =  Set of LR(0) items
         ntrans   = Set of nonterminal transitions
         nullable = Set of empty transitions

Returns a set containing the read sets
-----------------------------------------------------------------------------

## LRGeneratedTable.compute_follow_sets {lead}
-----------------------------------------------------------------------------
compute_follow_sets()

Given a set of LR(0) items, a set of non-terminal transitions, a readset,
and an include set, this function computes the follow sets

Follow(p,A) = Read(p,A) U U {Follow(p',B) | (p,A) INCLUDES (p',B)}

Inputs:
           ntrans     = Set of nonterminal transitions
           readsets   = Readset (previously computed)
           inclsets   = Include sets (previously computed)

Returns a set containing the follow sets
-----------------------------------------------------------------------------

## LRGeneratedTable.add_lookaheads {lead}
-----------------------------------------------------------------------------
add_lookaheads()

Attaches the lookahead symbols to grammar rules.

Inputs:    lookbacks         -  Set of lookback relations
           followset         -  Computed follow set

This function directly attaches the lookaheads to productions contained
in the lookbacks set
-----------------------------------------------------------------------------

## LRGeneratedTable.add_lookaheads#for:trans, lb in lookbacks.items()/for:state, p in lb {lead}
Loop over productions in lookback

## LRGeneratedTable.add_lalr_lookaheads {lead}
-----------------------------------------------------------------------------
add_lalr_lookaheads()

This function does all of the work of adding lookahead information for use
with LALR parsing
-----------------------------------------------------------------------------

## LRGeneratedTable.add_lalr_lookaheads#assign:nullable {lead}
Determine all of the nullable nonterminals

## LRGeneratedTable.add_lalr_lookaheads#assign:trans {lead}
Find all non-terminal transitions

## LRGeneratedTable.add_lalr_lookaheads#assign:readsets {lead}
Compute read sets

## LRGeneratedTable.add_lalr_lookaheads#assign:lookd, included {lead}
Compute lookback/includes relations

## LRGeneratedTable.add_lalr_lookaheads#assign:followsets {lead}
Compute LALR FOLLOW sets

## LRGeneratedTable.add_lalr_lookaheads#call:self.add_lookaheads {lead}
Add all of the lookaheads

## LRGeneratedTable.lr_parse_table {lead}
-----------------------------------------------------------------------------
lr_parse_table()

This function constructs the parse tables for SLR or LALR
-----------------------------------------------------------------------------

## LRGeneratedTable.lr_parse_table#assign:goto {trail}
Goto array

## LRGeneratedTable.lr_parse_table#assign:action {trail}
Action array

## LRGeneratedTable.lr_parse_table#assign:log {trail}
Logger for output

## LRGeneratedTable.lr_parse_table#assign:actionp {trail}
Action production array (temporary)

## LRGeneratedTable.lr_parse_table#assign:C {lead}
Step 1: Construct C = { I0, I1, ... IN}, collection of LR(0) items
This determines the number of states

## LRGeneratedTable.lr_parse_table#assign:st {lead}
Build the parser table, state by state

## LRGeneratedTable.lr_parse_table#for:I in C/assign:actlist {lead}
Loop over each production in I

## LRGeneratedTable.lr_parse_table#for:I in C/assign:actlist {trail}
List of actions

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/if:p.name == "S'"/assign:st_action['$end'] {lead}
Start symbol. Accept!

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/if:p.name == "S'"/else/if:self.lr_method == 'LALR' {lead}
We are at the end of a production.  Reduce!

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/if:p.name == "S'"/else/for:a in laheads/if:r is not None/if:r > 0 {lead}
Whoa. Have a shift/reduce or reduce/reduce conflict

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/if:p.name == "S'"/else/for:a in laheads/assign:r/arg:a {post}
Need to decide on shift or reduce here
By default we favor shifting. Need to add
some precedence rules here.

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/if:p.name == "S'"/else/for:a in laheads/if:r is not None/if:r > 0/assign:sprec, slevel {lead}
Shift precedence comes from the token

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/if:p.name == "S'"/else/for:a in laheads/if:r is not None/if:r > 0/assign:rprec, rlevel {lead}
Reduce precedence comes from rule being reduced (p)

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/if:p.name == "S'"/else/for:a in laheads/if:r is not None/if:r > 0/if:(slevel < rlevel) or ((slevel == rlevel) and (rprec == 'left'))/assign:st_action[a] {lead}
We really need to reduce here.

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/if:p.name == "S'"/else/for:a in laheads/if:r is not None/if:r > 0/if:(slevel < rlevel) or ((slevel == rlevel) and (rprec == 'left'))/else/if:not rlevel {lead}
Hmmm. Guess we'll keep the shift

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/if:p.name == "S'"/else/for:a in laheads/if:r is not None/if:r > 0/elif:r < 0/assign:oldp {lead}
Reduce/reduce conflict.   In this case, we favor the rule
that was defined first in the grammar file

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/else/assign:a {trail}
Get symbol right after the "."

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/else/if:a in self.grammar.Terminals/if:j >= 0/call:actlist.append {lead}
We are in a shift state

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/else/if:a in self.grammar.Terminals/if:j >= 0/if:r is not None/if:r > 0 {lead}
Whoa have a shift/reduce or shift/shift conflict

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/else/if:a in self.grammar.Terminals/if:j >= 0/if:r is not None/if:r > 0/if:r != j {post}
Do a precedence check.
  -  if precedence of reduce rule is higher, we reduce.
  -  if precedence of reduce is same and left assoc, we reduce.
  -  otherwise we shift

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/else/if:a in self.grammar.Terminals/if:j >= 0/if:r is not None/if:r > 0/elif:r < 0/assign:sprec, slevel {lead}
Shift precedence comes from the token

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/else/if:a in self.grammar.Terminals/if:j >= 0/if:r is not None/if:r > 0/elif:r < 0/assign:rprec, rlevel {lead}
Reduce precedence comes from the rule that could have been reduced

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/else/if:a in self.grammar.Terminals/if:j >= 0/if:r is not None/if:r > 0/elif:r < 0/if:(slevel > rlevel) or ((slevel == rlevel) and (rprec == 'right'))/assign:Productions[st_actionp[a].number].reduced {lead}
We decide to shift here... highest precedence to shift

## LRGeneratedTable.lr_parse_table#for:I in C/for:p in I~2/if:p.len == p.lr_index + 1/else/if:a in self.grammar.Terminals/if:j >= 0/if:r is not None/if:r > 0/elif:r < 0/if:(slevel > rlevel) or ((slevel == rlevel) and (rprec == 'right'))/else/if:not slevel and not rlevel {lead}
Hmmm. Guess we'll keep the reduce

## LRGeneratedTable.lr_parse_table#for:I in C/assign:_actprint {lead}
Print the actions associated with each terminal

## LRGeneratedTable.lr_parse_table#for:I in C/assign:not_used {lead}
Print the actions that were not used. (debugging)

## LRGeneratedTable.lr_parse_table#for:I in C/assign:nkeys {lead}
Construct the goto table for this state

## LRGeneratedTable.write_table {lead}
-----------------------------------------------------------------------------
write()

This function writes the LR parsing tables to a file
-----------------------------------------------------------------------------

## LRGeneratedTable.write_table#try/assign:smaller {lead}
Change smaller to 0 to go back to original tables

## LRGeneratedTable.write_table#try/if:smaller~1 {lead}
Factor out names to try and make smaller

## LRGeneratedTable.write_table#try/if:smaller~2/assign:items {lead}
Factor out names to try and make smaller

## LRGeneratedTable.write_table#try/call:f.write~2 {lead}
Write production table

## LRGeneratedTable.pickle_table {lead}
-----------------------------------------------------------------------------
pickle_table()

This function pickles the LR parsing tables to a supplied file object
-----------------------------------------------------------------------------

## get_caller_module_dict {lead~1}
-----------------------------------------------------------------------------
                           === INTROSPECTION ===

The following functions and classes are used to implement the PLY
introspection features followed by the yacc() function itself.
-----------------------------------------------------------------------------

## get_caller_module_dict {lead~2}
-----------------------------------------------------------------------------
get_caller_module_dict()

This function returns a dictionary containing all of the symbols defined within
a caller further down the call stack.  This is used to get the environment
associated with the yacc() call if none was provided.
-----------------------------------------------------------------------------

## parse_grammar {lead}
-----------------------------------------------------------------------------
parse_grammar()

This takes a raw grammar rule string and parses it into production data
-----------------------------------------------------------------------------

## parse_grammar#assign:pstrings {lead}
Split the doc string into lines

## parse_grammar#for:ps in pstrings/try/if:p[0] == '|'/if:not lastp {lead}
This is a continuation of a previous rule

## ParserReflect {lead}
-----------------------------------------------------------------------------
ParserReflect()

This class represents information extracted for building a parser including
start symbol, error function, tokens, precedence list, action functions,
etc.
-----------------------------------------------------------------------------

## ParserReflect.get_all {lead}
Get all of the basic information

## ParserReflect.validate_all {lead}
Validate all of the information

## ParserReflect.signature {lead}
Compute a signature over the grammar

## ParserReflect.validate_modules {lead}
-----------------------------------------------------------------------------
validate_modules()

This method checks to see if there are duplicated p_rulename() functions
in the parser module file.  Without this function, it is really easy for
users to make mistakes by cutting and pasting code fragments (and it's a real
bugger to try and figure out why the resulting parser doesn't work).  Therefore,
we just do a little regular expression pattern matching of def statements
to try and detect duplicates.
-----------------------------------------------------------------------------

## ParserReflect.validate_modules#assign:fre {lead}
Match def p_funcname(

## ParserReflect.get_start {lead}
Get the start symbol

## ParserReflect.validate_start {lead}
Validate the start symbol

## ParserReflect.get_error_func {lead}
Look for error handler

## ParserReflect.validate_error_func {lead}
Validate the error function

## ParserReflect.get_tokens {lead}
Get the tokens map

## ParserReflect.validate_tokens {lead}
Validate the tokens

## ParserReflect.validate_tokens#if:'error' in self.tokens {lead}
Validate the tokens.

## ParserReflect.get_precedence {lead}
Get the precedence map (if any)

## ParserReflect.validate_precedence {lead}
Validate and parse the precedence map

## ParserReflect.get_pfunctions {lead}
Get all p_functions from the grammar

## ParserReflect.get_pfunctions#call:p_functions.sort {lead}
Sort all of the actions by line number; make sure to stringify
modules to make them sortable, since `line` may not uniquely sort all
p functions

## ParserReflect.validate_pfunctions {lead}
Validate all of the p_functions

## ParserReflect.validate_pfunctions#if:len(self.pfuncs) == 0 {lead}
Check for non-empty symbols

## ParserReflect.validate_pfunctions#for:line, module, name, doc in self.pfuncs/if:func.__code__.co_argcount > reqargs/else/call:self.modules.add {lead}
Looks like a valid grammar rule
Mark the file in which defined.

## ParserReflect.validate_pfunctions#for:n, v in self.pdict.items() {lead}
Secondary validation step that looks for p_ definitions that are not functions
or functions that look like they might be grammar rules.

## yacc {lead}
-----------------------------------------------------------------------------
yacc(module)

Build a parser
-----------------------------------------------------------------------------

## yacc#global:parse {lead}
Reference to the parsing method of the last built parser

## yacc#if:picklefile~1 {lead}
If pickling is enabled, table files are not created

## yacc#if:module {lead}
Get the module dictionary used for the parser

## yacc#if:module/if:'__file__' not in pdict {lead}
If no __file__ or __package__ attributes are available, try to obtain them
from the __module__ instead

## yacc#if:outputdir is None/if:isinstance(tabmodule, types.ModuleType) {lead}
If no output directory is set, the location of the output files
is determined according to the following rules:
    - If tabmodule specifies a package, files go into that package directory
    - Otherwise, files go in the same directory as the specifying module

## yacc#assign:pkg {lead}
Determine if the module is package of a package or not.
If so, fix the tabmodule setting so that tables load correctly

## yacc#if:start is not None {lead}
Set start symbol if it's specified directly using an argument

## yacc#assign:pinfo {lead}
Collect parser information from the dictionary

## yacc#assign:signature {lead}
Check signature against table files (if any)

## yacc#try~1 {lead}
Read the tables

## yacc#if:pinfo.validate_all() {lead}
Validate the parser information

## yacc#assign:grammar {lead}
Create a grammar object

## yacc#for:term, assoc, level in pinfo.preclist {lead}
Set precedence level for terminals

## yacc#for:funcname, gram in pinfo.grammar {lead}
Add productions to the grammar

## yacc#try~2 {lead}
Set the grammar start symbols

## yacc#assign:undefined_symbols {lead}
Verify the grammar structure

## yacc#if:debug~1 {lead}
Print out all productions to the debug log

## yacc#assign:unused_rules {lead}
Find unused non-terminals

## yacc#if:debug~3 {lead}
Run the LRGeneratedTable on the grammar

## yacc#if:debug~4/if:num_sr == 1 {lead}
Report shift/reduce and reduce/reduce conflicts

## yacc#if:debug and (lr.sr_conflicts or lr.rr_conflicts) {lead}
Write out conflicts to the output file

## yacc#if:write_tables {lead}
Write the table file if requested

## yacc#if:picklefile~2 {lead}
Write a pickled version of the tables

## yacc#call:lr.bind_callables {lead}
Build the parser
