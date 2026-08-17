---
style: google
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Python code format's checker.

By default, try to follow Guido's style guide :

https://www.python.org/doc/essays/styleguide/

Some parts of the process_token method is based from The Tab Nanny std module.


## MSGS#key:C0302/item:"Too many lines in module (%s/%s)" {trail}
was W0302

## MSGS#key:W0301/item:"Unnecessary semicolon" {trail}
was W0106

## TokenWrapper {doc}
A wrapper for readable access to token information.

## FormatChecker {doc}
Formatting checker.

    Checks for :
    * unauthorized constructions
    * strict indentation
    * line length
    

## FormatChecker.name {lead}
configuration section name

## FormatChecker.msgs {lead}
messages

## FormatChecker.options {lead}
configuration options
for available dict keys/values see the optik parser 'add_option' method

## FormatChecker.new_line {doc}
A new line has been encountered, process it if necessary.

## FormatChecker._check_keyword_parentheses {doc}
Check that there are not unnecessary parentheses after a keyword.

        Parens are unnecessary if there is exactly one balanced outer pair on a
        line, and it is followed by a colon, and contains no commas (i.e. is not a
        tuple).

        Args:
        tokens: list of Tokens; the entire list of Tokens.
        start: int; the position of the keyword in the token list.
        

## FormatChecker._check_keyword_parentheses#if:self._bracket_stack[-1] == ":" and tokens[start].string == "for" {lead}
If the next token is not a paren, we're fine.

## FormatChecker._check_keyword_parentheses#if:tokens[start].string == "not" and start > 0 and tokens[start - 1].string == "is"/return {lead}
If this is part of an `is not` expression, we have a binary operator
so the parentheses are not necessarily redundant.

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.type == tokenize.NL {lead}
If we hit a newline, then assume any parens were for continuation.

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.string == ":=" or token.string + tokens[i + 1].string == ":=" {lead~1}
Since the walrus operator doesn't exist below python3.8, the tokenizer
generates independent tokens

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.string == ":=" or token.string + tokens[i + 1].string == ":=" {lead~2}
<-- python3.8+ path

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.string == "("/elif:token.string == ")"/if:depth/if:contains_double_parens and tokens[i + 1].string == ")"/if:keyword_token in {"in", "if", "not"} {lead}
For walrus operators in `if (not)` conditions and comprehensions

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.string == "("/elif:token.string == ")"/if:tokens[i + 1].string in {":", ")", "]", "}", "in"} or tokens[ i + 1 ].type in {tokenize.NEWLINE, tokenize.ENDMARKER, tokenize.COMMENT} {lead}
')' can't happen after if (foo), since it would be a syntax error.

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.string == "("/elif:token.string == ")"/if:tokens[i + 1].string in {":", ")", "]", "}", "in"} or tokens[ i + 1 ].type in {tokenize.NEWLINE, tokenize.ENDMARKER, tokenize.COMMENT}/if:i == start + 2 {lead}
The empty tuple () is always accepted.

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.string == "("/elif:token.string == ")"/if:tokens[i + 1].string in {":", ")", "]", "}", "in"} or tokens[ i + 1 ].type in {tokenize.NEWLINE, tokenize.ENDMARKER, tokenize.COMMENT}/if:keyword_token == "in"/return {lead}
This special case was added in https://github.com/PyCQA/pylint/pull/4948
but it could be removed in the future. Avoid churn for now.

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.string == "("/elif:depth == 1/if:token[1] == "," {lead}
This is a tuple, which is always acceptable.

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.string == "("/elif:depth == 1/if:token[1] in {"and", "or"} {lead}
'and' and 'or' are the only boolean operators with lower precedence
than 'not', so parens are only required when they are found.

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.string == "("/elif:depth == 1/if:token[1] in {"and", "or"}/elif:token[1] == "yield" {lead}
A yield inside an expression must always be in parentheses,
quit early without error.

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.string == "("/elif:depth == 1/if:token[1] in {"and", "or"}/elif:token[1] == "for" {lead}
A generator expression always has a 'for' token in it, and
the 'for' token is only legal inside parens when it is in a
generator expression.  The parens are necessary here, so bail
without an error.

## FormatChecker._check_keyword_parentheses#for:i in range(start, len(tokens) - 1)/if:token.string == "("/elif:depth == 1/if:token[1] in {"and", "or"}/elif:token[1] == "else" {lead}
A generator expression can have an 'else' token in it.
We check the rest of the tokens to see if any problems occur after
the 'else'.

## FormatChecker.process_tokens {doc}
Process tokens and search for :

        _ too long lines (i.e. longer than <max_chars>)
        _ optionally bad construct (if given, bad_construct must be a compiled
          regular expression).
        

## FormatChecker.process_tokens#for:idx, (tok_type, token, start, _, line) in enumerate(tokens)/if:start[0] != line_num/if:tok_type == tokenize.INDENT {lead}
A tokenizer oddity: if an indented line contains a multi-line
docstring, the line member of the INDENT token does not contain
the full line; therefore we check the next token on the line.

## FormatChecker.process_tokens#for:idx, (tok_type, token, start, _, line) in enumerate(tokens)/if:tok_type == tokenize.NEWLINE/assign:check_equal {lead}
a program statement, or ENDMARKER, will eventually follow,
after some (possibly empty) run of tokens of the form
    (NL | COMMENT)* (INDENT | DEDENT+)?
If an INDENT appears, setting check_equal is wrong, and will
be undone when we see the INDENT.

## FormatChecker.process_tokens#for:idx, (tok_type, token, start, _, line) in enumerate(tokens)/if:tok_type == tokenize.NEWLINE/elif:tok_type == tokenize.DEDENT/assign:check_equal {lead}
there's nothing we need to check here!  what's important is
that when the run of DEDENTs ends, the indentation of the
program statement (or ENDMARKER) that triggered the run is
equal to what's left at the top of the indents stack

## FormatChecker.process_tokens#for:idx, (tok_type, token, start, _, line) in enumerate(tokens)/if:tok_type == tokenize.NEWLINE/elif:tok_type not in (tokenize.COMMENT, tokenize.ENCODING)/if:check_equal {lead}
This is the first concrete token following a NEWLINE, so it
must be the first token of the next program statement, or an
ENDMARKER; the "line" argument exposes the leading white-space
for this statement; in the case of ENDMARKER, line is an empty
string, so will properly match the empty string with which the
"indents" stack was seeded

## FormatChecker.process_tokens#assign:line_num~2 {trail}
to be ok with "wc -l"

## FormatChecker.process_tokens#if:line_num > self.linter.config.max_module_lines/assign:message_definition {lead}
Get the line where the too-many-lines (or its message id)
was disabled or default to 1.

## FormatChecker.process_tokens#if:line_num == last_blank_line_num and line_num > 0 {lead}
See if there are any trailing lines.  Do not complain about empty
files like __init__.py markers.

## FormatChecker._check_line_ending#if:self._last_line_ending is not None {lead}
check if line endings are mixed

## FormatChecker._check_line_ending#if:self._last_line_ending is not None/if:line_ending and line_ending != self._last_line_ending {lead}
line_ending == "" indicates a synthetic newline added at
the end of a file that does not, in fact, end with a
newline.

## FormatChecker._check_line_ending#assign:expected {lead}
check if line ending is as expected

## FormatChecker._check_line_ending#if:expected/assign:line_ending~1 {lead}
reduce multiple \n\n\n\n to one \n

## FormatChecker.visit_default {doc}
Check the node line number and check it if not yet done.

## FormatChecker.visit_default#if:prev_sibl is not None/elif:isinstance(node.parent, nodes.TryFinally) and node in node.parent.finalbody {lead}
The line on which a 'finally': occurs in a 'try/finally'
is not directly represented in the AST. We infer it
by taking the last line of the body and adding 1, which
should be the line of finally:

## FormatChecker._check_multi_statement_line {doc}
Check for lines containing multiple statements.

## FormatChecker._check_multi_statement_line#if:isinstance(node, nodes.With) {lead}
Do not warn about multiple nested context managers
in with statements.

## FormatChecker._check_multi_statement_line#if:isinstance(node, nodes.TryExcept) and isinstance( node.parent, nodes.TryFinally ) {lead}
For try... except... finally..., the two nodes
appear to be on the same line due to how the AST is built.

## FormatChecker._check_multi_statement_line#if:isinstance(node, nodes.Expr) and isinstance(node.value, nodes.Const) and node.value.value is Ellipsis {lead}
Function overloads that use ``Ellipsis`` are exempted.

## FormatChecker.check_line_ending {doc}
Check that the final newline is not missing and that there is no trailing white-space.

## FormatChecker.check_line_ending#assign:stripped_line {lead}
exclude \f (formfeed) from the rstrip

## FormatChecker.check_line_length {doc}
Check that the line length is less than the authorized value.

## FormatChecker.remove_pylint_option_from_lines {doc}
Remove the `# pylint ...` pattern from lines.

## FormatChecker.is_line_length_check_activated {doc}
Return true if the line length check is activated.

## FormatChecker.is_line_length_check_activated#try/except:PragmaParserError/pass {lead}
Printing useful information dealing with this error is done in the lint package

## FormatChecker.specific_splitlines {doc}
Split lines according to universal newlines except those in a specific sets.

## FormatChecker.specific_splitlines#assign:unsplit_ends/item:"\x0b" {trail}
synonym of \v

## FormatChecker.specific_splitlines#assign:unsplit_ends/item:"\x0c" {trail}
synonym of \f

## FormatChecker.check_lines {doc}
Check given lines for potential messages.

        Check lines have :
        - a final newline
        - no trailing white-space
        - less than a maximum number of characters
        

## FormatChecker.check_lines#param:self {post}
we're first going to do a rough check whether any lines in this set
go over the line limit. If none of them do, then we don't need to
parse out the pylint options later on and can just assume that these
lines are clean

## FormatChecker.check_lines#assign:max_chars {lead}
we'll also handle the line ending check here to avoid double-iteration
unless the line lengths are suspect

## FormatChecker.check_lines#assign:potential_line_length_warning {lead}
hold onto the initial lineno for later

## FormatChecker.check_lines#for:offset, line in enumerate(split_lines)~2/if:len(line) > max_chars {lead}
this check is purposefully simple and doesn't rstrip
since this is running on every line you're checking it's
advantageous to avoid doing a lot of work

## FormatChecker.check_lines#if:not potential_line_length_warning {lead}
if there were no lines passing the max_chars config, we don't bother
running the full line check (as we've met an even more strict condition)

## FormatChecker.check_lines#for:offset, line in enumerate(self.specific_splitlines(lines)) {lead}
here we re-run specific_splitlines since we have filtered out pylint options above

## FormatChecker.check_indent_level {doc}
Return the indent level of the string.

## FormatChecker.check_indent_level#if:indent == "\\t" {trail}
\t is not interpreted in the configuration file
