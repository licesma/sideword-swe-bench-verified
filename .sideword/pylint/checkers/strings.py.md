---
style: google
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Checker for string formatting operations.

## _PREFIXES {lead}
Prefixes for both strings and bytes literals per
https://docs.python.org/3/reference/lexical_analysis.html#string-and-bytes-literals

## get_access_path {doc}
Given a list of format specifiers, returns
    the final access path (e.g. a.b.c[0][1]).
    

## arg_matches_format_type#if:format_type in "sr"/return {lead}
All types can be printed with %s and %r

## arg_matches_format_type#if:isinstance(arg_type, astroid.Instance)/if:arg_type == "builtins.int"/return {lead}
Integers allow all types

## StringFormatChecker {doc}
Checks string formatting operations to ensure that the format string
    is valid and the arguments match the format string.
    

## StringFormatChecker.visit_binop#if:required_keys and required_num_args/call:self.add_message {lead}
The format string uses both named and unnamed format
specifiers.

## StringFormatChecker.visit_binop#if:required_keys and required_num_args/elif:required_keys/if:isinstance(args, nodes.Dict) {lead}
The format string uses only named format specifiers.
Check that the RHS of the % operator is a mapping object
that contains precisely the set of keys required by the
format string.

## StringFormatChecker.visit_binop#if:required_keys and required_num_args/elif:required_keys/if:isinstance(args, nodes.Dict)/for:k, _ in args.items/if:isinstance(k, nodes.Const)/else/assign:unknown_keys {lead}
One of the keys was something other than a
constant.  Since we can't tell what it is,
suppress checks for missing keys in the
dictionary.

## StringFormatChecker.visit_binop#if:required_keys and required_num_args/elif:required_keys/if:isinstance(args, nodes.Dict)/elif:isinstance(args, (OTHER_NODES, nodes.Tuple)) {post}
else:
The RHS of the format specifier is a name or
expression.  It may be a mapping object, so
there's nothing we can check.

## StringFormatChecker.visit_binop#if:required_keys and required_num_args/else/assign:args_elts {lead}
The format string uses only unnamed format specifiers.
Check that the number of arguments passed to the RHS of
the % operator matches the number required by the format
string.

## StringFormatChecker.visit_binop#if:required_keys and required_num_args/else/if:isinstance(args, nodes.Tuple)/elif:isinstance(args, nodes.Name)/if:isinstance(inferred, nodes.Tuple)/assign:args_elts {lead}
The variable is a tuple, so we need to get the elements
from it for further inspection

## StringFormatChecker.visit_binop#if:required_keys and required_num_args/else/if:isinstance(args, nodes.Tuple)/else/assign:num_args {lead}
The RHS of the format specifier is an expression.
It could be a tuple of unknown size, so
there's nothing we can check.

## StringFormatChecker._check_new_format {doc}
Check the new string formatting.

## StringFormatChecker._check_new_format#if:isinstance(node.func, nodes.Attribute) and not isinstance( node.func.expr, nodes.Const ) {lead}
Skip format nodes which don't have an explicit string on the
left side of the format operation.
We do this because our inference engine can't properly handle
redefinition of the original string.
Note that there may not be any left side at all, if the format method
has been assigned to another variable. See issue 351. For example:

   fmt = 'some string {}'.format
   fmt('arg')

## StringFormatChecker._check_new_format#assign:num_args {lead}
Consider "{[0]} {[1]}" as num_args.

## StringFormatChecker._check_new_format#if:named_fields/assign:num_args {lead}
num_args can be 0 if manual_pos is not.

## StringFormatChecker._check_new_format#if:named_fields/if:positional_arguments or num_args/if:named_arguments or empty/assign:check_args {lead}
Verify the required number of positional arguments
only if the .format got at least one keyword argument.
This means that the format strings accepts both
positional and named fields and we should warn
when one of them is missing or is extra.

## StringFormatChecker._check_new_format#if:check_args/assign:num_args {lead}
num_args can be 0 if manual_pos is not.

## StringFormatChecker._check_new_format_specifiers {doc}
Check attribute and index access in the format
        string ("{0.a}" and "{0[a]}").
        

## StringFormatChecker._check_new_format_specifiers#for:key, specifiers in fields/if:key == "" {lead}
Obtain the argument. If it can't be obtained
or inferred, skip this check.

## StringFormatChecker._check_new_format_specifiers#for:key, specifiers in fields/if:key == ""/assign:key {lead}
{[0]} will have an unnamed argument, defaulting
to 0. It will not be present in `named`, so use the value
0 for it.

## StringFormatChecker._check_new_format_specifiers#for:key, specifiers in fields/if:not specifiers or not argument/continue {lead}
No need to check this key if it doesn't
use attribute / item access

## StringFormatChecker._check_new_format_specifiers#for:key, specifiers in fields/if:argument.parent and isinstance(argument.parent, nodes.Arguments)/continue {lead}
Ignore any object coming from an argument,
because we can't infer its value properly.

## StringFormatChecker._check_new_format_specifiers#for:key, specifiers in fields/for:is_attribute, specifier in specifiers/if:is_attribute/try/except:astroid.NotFoundError/if:hasattr(previous, "has_dynamic_getattr") and previous.has_dynamic_getattr()/break {lead}
Don't warn if the object has a custom __getattr__

## StringFormatChecker._check_new_format_specifiers#for:key, specifiers in fields/for:is_attribute, specifier in specifiers/if:is_attribute/else/if:hasattr(previous, "getitem")/else/try/call:previous.getattr {lead}
Lookup __getitem__ in the current node,
but skip further checks, because we can't
retrieve the looked object

## StringFormatChecker._check_new_format_specifiers#for:key, specifiers in fields/for:is_attribute, specifier in specifiers/try/except:astroid.InferenceError/break {lead}
can't check further if we can't infer it

## StringConstantChecker {doc}
Check string literals.

## StringConstantChecker.ESCAPE_CHARACTERS {lead}
Characters that have a special meaning after a backslash in either
Unicode or byte strings.

## StringConstantChecker.UNICODE_ESCAPE_CHARACTERS {lead}
Characters that have a special meaning after a backslash but only in
Unicode strings.

## StringConstantChecker.string_tokens {trail}
token position -> (token value, next token)

## StringConstantChecker.process_tokens#for:i, (token_type, token, start, _, line) in enumerate(tokens)/if:token_type == tokenize.ENCODING/assign:encoding {lead}
this is always the first token processed

## StringConstantChecker.process_tokens#for:i, (token_type, token, start, _, line) in enumerate(tokens)/if:token_type == tokenize.ENCODING/elif:token_type == tokenize.STRING/call:self.process_string_token {lead}
'token' is the whole un-parsed token; we can look at the start
of it to see whether it's a raw or unicode string etc.

## StringConstantChecker.process_tokens#for:i, (token_type, token, start, _, line) in enumerate(tokens)/if:token_type == tokenize.ENCODING/elif:token_type == tokenize.STRING/assign:j {lead}
We figure the next token, ignoring comments & newlines:

## StringConstantChecker.process_tokens#for:i, (token_type, token, start, _, line) in enumerate(tokens)/if:token_type == tokenize.ENCODING/elif:token_type == tokenize.STRING/if:encoding != "ascii"/assign:start {lead}
We convert `tokenize` character count into a byte count,
to match with astroid `.col_offset`

## StringConstantChecker.check_for_consistent_string_delimiters {doc}
Adds a message for each string using inconsistent quote delimiters.

        Quote delimiters are used inconsistently if " and ' are mixed in a module's
        shortstrings without having done so to avoid escaping an internal quote
        character.

        Args:
          tokens: The tokens to be checked against for consistent usage.
        

## StringConstantChecker.check_for_consistent_string_delimiters#for:tok_type, token, _, _, _ in tokens {lead}
First, figure out which quote character predominates in the module

## StringConstantChecker.check_for_consistent_string_delimiters#if:len(string_delimiters) > 1/assign:most_common_delimiter {lead}
Ties are broken arbitrarily

## StringConstantChecker.check_for_concatenated_strings#for:elt in elements/if:elt.col_offset < 0/continue {lead}
This can happen in case of escaped newlines

## StringConstantChecker.check_for_concatenated_strings#for:elt in elements/if:token_index not in self.string_tokens/continue {lead}
This may happen with Latin1 encoding
cf. https://github.com/PyCQA/pylint/issues/2610

## StringConstantChecker.check_for_concatenated_strings#for:elt in elements/if:matching_token != elt.value and next_token is not None {lead}
We detect string concatenation: the AST Const is the
combination of 2 string tokens

## StringConstantChecker.process_string_token#assign:prefix {trail}
markers like u, b, r.

## StringConstantChecker.process_string_token#assign:quote_length {lead}
Chop off quotes

## StringConstantChecker.process_string_token#if:"r" not in prefix {lead}
No special checks on raw strings at the moment.

## StringConstantChecker.process_non_raw_string_token {doc}
Check for bad escapes in a non-raw string.

        prefix: lowercase string of string prefix markers ('ur').
        string_body: the un-parsed body of the string, not including the quote
        marks.
        start_row: integer line number in the source.
        string_start_col: integer col number of the string start in the source.
        

## StringConstantChecker.process_non_raw_string_token#assign:index {lead}
Walk through the string; if we see a backslash then escape the next
character, and skip over it.  If we see a non-escaped character,
alert, and continue.

Accept a backslash when it escapes a backslash, or a quote, or
end-of-line, or one of the letters that introduce a special escape
sequence <https://docs.python.org/reference/lexical_analysis.html>


## StringConstantChecker.process_non_raw_string_token#while:True/assign:next_char {lead}
There must be a next character; having a backslash at the end
of the string would be a SyntaxError.

## StringConstantChecker.process_non_raw_string_token#while:True/assign:last_newline {lead}
The column offset will vary depending on whether the string token
is broken across lines. Calculate relative to the nearest line
break or relative to the start of the token's line.

## StringConstantChecker.process_non_raw_string_token#while:True/if:next_char in self.UNICODE_ESCAPE_CHARACTERS/if:"u" in prefix/elif:"b" not in prefix/pass {trail}
unicode by default

## StringConstantChecker.process_non_raw_string_token#while:True/assign:index~2 {lead}
Whether it was a valid escape or not, backslash followed by
another character can always be consumed whole: the second
character can never be the start of a new backslash escape.

## StringConstantChecker._detect_u_string_prefix {doc}
Check whether strings include a 'u' prefix like u'String'.

## str_eval {doc}
Mostly replicate `ast.literal_eval(token)` manually to avoid any performance hit.

    This supports f-strings, contrary to `ast.literal_eval`.
    We have to support all string literal notations:
    https://docs.python.org/3/reference/lexical_analysis.html#string-and-bytes-literals
    

## _is_long_string {doc}
Is this string token a "longstring" (is it triple-quoted)?

    Long strings are triple-quoted as defined in
    https://docs.python.org/3/reference/lexical_analysis.html#string-and-bytes-literals

    This function only checks characters up through the open quotes.  Because it's meant
    to be applied only to tokens that represent string literals, it doesn't bother to
    check for close-quotes (demonstrating that the literal is a well-formed string).

    Args:
        string_token: The string token to be parsed.

    Returns:
        A boolean representing whether this token matches a longstring
        regex.
    

## _get_quote_delimiter {doc}
Returns the quote character used to delimit this token string.

    This function checks whether the token is a well-formed string.

    Args:
        string_token: The token to be parsed.

    Returns:
        A string containing solely the first quote delimiter character in the
        given string.

    Raises:
      ValueError: No quote delimiter characters are present.
    

## _is_quote_delimiter_chosen_freely {doc}
Was there a non-awkward option for the quote delimiter?

    Args:
        string_token: The quoted string whose delimiters are to be checked.

    Returns:
        Whether there was a choice in this token's quote character that would
        not have involved backslash-escaping an interior quote character.  Long
        strings are excepted from this analysis under the assumption that their
        quote characters are set by policy.
    
