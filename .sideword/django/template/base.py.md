---
style: plain
---

## FILTER_SEPARATOR {lead}
template syntax constants

## UNKNOWN_SOURCE {lead}
what to report as the origin for templates that come from non-loader sources
(e.g. strings)

## tag_re {lead}
Match BLOCK_TAG_*, VARIABLE_TAG_*, and COMMENT_TAG_* tags and capture the
entire tag, including start/end delimiters. Using re.compile() is faster
than instantiating SimpleLazyObject with _lazy_re_compile().

## Template.__init__#if:engine is None {lead}
If Template is instantiated directly rather than from an Engine and
exactly one Django template engine is configured, use that engine.
This is required to preserve backwards-compatibility for direct use
e.g. Template('...').render(Context({...}))

## Template.source#arg:template_string {trail}
May be lazy.

## Template.render {doc}
Display stage -- can be called many times

## Template.compile_nodelist {doc}

        Parse and compile the template source into a nodelist. If debug
        is True and an exception occurs during parsing, the exception is
        annotated with contextual line information where it occurred in the
        template source.
        

## Template.get_exception_info {doc}

        Return a dictionary containing contextual line information of where
        the exception occurred in the template. The following information is
        provided:

        message
            The message of the exception raised.

        source_lines
            The lines before, after, and including the line the exception
            occurred on.

        line
            The line number the exception occurred on.

        before, during, after
            The line the exception occurred on split into three parts:
            1. The content before the token that raised the error.
            2. The token that raised the error.
            3. The content after the token that raised the error.

        total
            The number of lines in source_lines.

        top
            The line number where source_lines starts.

        bottom
            The line number where source_lines ends.

        start
            The start position of the token in the template source.

        end
            The end position of the token in the template source.
        

## Template.get_exception_info#try {lead}
In some rare cases exc_value.args can be empty or an invalid
string.

## Token.__init__ {doc}

        A token representing a string from the template.

        token_type
            A TokenType, either .TEXT, .VAR, .BLOCK, or .COMMENT.

        contents
            The token source string.

        position
            An optional tuple containing the start and end index of the token
            in the template source. This is used for traceback information
            when debug is on.

        lineno
            The line number the token appears on in the template source.
            This is used for traceback information and gettext files.
        

## Token.split_contents#for:bit in bits/if:bit.startswith(('_("', "_('")) {lead}
Handle translation-marked template pieces

## Lexer.tokenize {doc}

        Return a list of tokens from a given template_string.
        

## Lexer.create_token {doc}

        Convert the given token string into a new Token object and return it.
        If in_tag is True, we are processing something that matched a tag,
        otherwise it should be treated as a literal string.
        

## Lexer.create_token#if:in_tag/assign:token_start {lead}
The [0:2] and [2:-2] ranges below strip off *_TAG_START and
*_TAG_END. The 2's are hard-coded for performance. Using
len(BLOCK_TAG_START) would permit BLOCK_TAG_START to be
different, but it's not likely that the TAG_START values will
change anytime soon.

## Lexer.create_token#if:in_tag/if:token_start == BLOCK_TAG_START/if:self.verbatim/if:content != self.verbatim {lead}
Then a verbatim block is being processed.

## Lexer.create_token#if:in_tag/if:token_start == BLOCK_TAG_START/if:self.verbatim/assign:self.verbatim {lead}
Otherwise, the current verbatim block is ending.

## Lexer.create_token#if:in_tag/if:token_start == BLOCK_TAG_START/if:self.verbatim/elif:content[:9] in ('verbatim', 'verbatim ')/assign:self.verbatim {lead}
Then a verbatim block is starting.

## Lexer.create_token#if:in_tag/if:not self.verbatim/assert:token_start == COMMENT_TAG_START {lead}
BLOCK_TAG_START was handled above.

## DebugLexer._tag_re_split {lead}
This parallels the use of tag_re.split() in Lexer.tokenize().

## DebugLexer.tokenize {doc}

        Split a template string into tokens and annotates each token with its
        start and end position in the source. This is slower than the default
        lexer so only use it when debug is True.
        

## DebugLexer.tokenize#assign:in_tag {lead}
For maintainability, it is helpful if the implementation below can
continue to closely parallel Lexer.tokenize()'s implementation.

## Parser.tokens {lead}
Reverse the tokens so delete_first_token(), prepend_token(), and
next_token() can operate at the end of the list in constant time.

## Parser.parse {doc}

        Iterate through the parser tokens and compiles each one into a node.

        If parse_until is provided, parsing will stop once one of the
        specified tokens has been reached. This is formatted as a list of
        tokens, e.g. ['elif', 'else', 'endif']. If no matching token is
        reached, raise an exception with the unclosed block tag details.
        

## Parser.parse#while:self.tokens/assign:token_type {lead}
Use the raw values here for TokenType.* for a tiny performance boost.

## Parser.parse#while:self.tokens/if:token_type == 0 {trail}
TokenType.TEXT

## Parser.parse#while:self.tokens/if:token_type == 0/elif:token_type == 1 {trail}
TokenType.VAR

## Parser.parse#while:self.tokens/if:token_type == 0/elif:token_type == 2 {trail}
TokenType.BLOCK

## Parser.parse#while:self.tokens/if:token_type == 0/elif:token_type == 2/if:command in parse_until/call:self.prepend_token {lead}
A matching token has been reached. Return control to
the caller. Put the token back on the token list so the
caller knows where it terminated.

## Parser.parse#while:self.tokens/if:token_type == 0/elif:token_type == 2/call:self.command_stack.append {lead}
Add the token to the command stack. This is used for error
messages if further parsing fails due to an unclosed block
tag.

## Parser.parse#while:self.tokens/if:token_type == 0/elif:token_type == 2/try~2 {lead}
Get the tag callback function from the ones registered with
the parser.

## Parser.parse#while:self.tokens/if:token_type == 0/elif:token_type == 2/try~3 {lead}
Compile the callback into a node object and add it to
the node list.

## Parser.parse#while:self.tokens/if:token_type == 0/elif:token_type == 2/call:self.command_stack.pop {lead}
Compile success. Remove the token from the command stack.

## Parser.extend_nodelist#if:node.must_be_first and nodelist.contains_nontext {lead}
Check that non-text nodes don't appear before an extends tag.

## Parser.extend_nodelist#assign:node.token {lead}
Set origin and token here since we can't modify the node __init__()
method.

## Parser.error {doc}

        Return an exception annotated with the originating token. Since the
        parser can be called recursively, check if a token is already set. This
        ensures the innermost token is highlighted if an exception occurs,
        e.g. a compile error within the body of an if statement.
        

## Parser.compile_filter {doc}

        Convenient wrapper for FilterExpression
        

## constant_string {lead~1}
This only matches constant *strings* (things in quotes or marked for
translation). Numbers are treated as variables for implementation reasons
(so that they retain their type when passed to filters).

## constant_string {lead~2}
double-quoted string

## constant_string {lead~3}
single-quoted string

## FilterExpression.args_check#assign:plen {lead}
First argument, filter input, is implied.

## FilterExpression.args_check#assign:func {lead}
Check to see if a decorator is providing the real function.

## FilterExpression.args_check#if:plen < (alen - dlen) or plen > alen {lead}
Not enough OR Too many

## Variable.__init__#if:not isinstance(var, str)/raise:TypeError {post}
First try to treat this variable as a number.

Note that this could cause an OverflowError here that we're not
catching. Since this should only happen at compile time, that's
probably OK.

## Variable.__init__#try/if:'.' in var or 'e' in var.lower() {lead}
Try to interpret values containing a period or an 'e'/'E'
(possibly scientific notation) as a float;  otherwise, try int.

## Variable.__init__#try/if:'.' in var or 'e' in var.lower()/if:var[-1] == '.' {lead}
"2." is invalid

## Variable.__init__#try/except:ValueError/if:var[0:2] == '_(' and var[-1] == ')' {lead}
A ValueError means that the variable isn't a number.

## Variable.__init__#try/except:ValueError/if:var[0:2] == '_(' and var[-1] == ')'/assign:self.translate {lead}
The result of the lookup should be translated at rendering
time.

## Variable.__init__#try/except:ValueError/try {lead}
If it's wrapped with quotes (single or double), then
we're also dealing with a literal.

## Variable.__init__#try/except:ValueError/try/except:ValueError/if:VARIABLE_ATTRIBUTE_SEPARATOR + '_' in var or var[0] == '_' {lead}
Otherwise we'll set self.lookups so that resolve() knows we're
dealing with a bonafide variable

## Variable.resolve {doc}
Resolve this variable against a given context.

## Variable.resolve#if:self.lookups is not None/assign:value {lead}
We're dealing with a variable that needs to be resolved

## Variable.resolve#if:self.lookups is not None/else/assign:value {lead}
We're dealing with a literal, so it's already been "resolved"

## Variable._resolve_lookup {doc}

        Perform resolution of a real variable (i.e. not a literal) against the
        given context.

        As indicated by the method's name, this method is an implementation
        detail and shouldn't be called by external code. Use Variable.resolve()
        instead.
        

## Variable._resolve_lookup#try {trail}
catch-all for silent variable failures

## Variable._resolve_lookup#try/for:bit in self.lookups/try {trail}
dictionary lookup

## Variable._resolve_lookup#try/for:bit in self.lookups/try/assign:current {post}
ValueError/IndexError are for numpy.array lookup on
numpy < 1.9 and 1.9+ respectively

## Variable._resolve_lookup#try/for:bit in self.lookups/try/except:(TypeError, AttributeError, KeyError, ValueError, IndexError)/try {trail}
attribute lookup

## Variable._resolve_lookup#try/for:bit in self.lookups/try/except:(TypeError, AttributeError, KeyError, ValueError, IndexError)/try/if:isinstance(current, BaseContext) and getattr(type(current), bit) {lead}
Don't return class attributes if the class is the context:

## Variable._resolve_lookup#try/for:bit in self.lookups/try/except:(TypeError, AttributeError, KeyError, ValueError, IndexError)/try/except:(TypeError, AttributeError)/if:not isinstance(current, BaseContext) and bit in dir(current) {lead}
Reraise if the exception was raised by a @property

## Variable._resolve_lookup#try/for:bit in self.lookups/try/except:(TypeError, AttributeError, KeyError, ValueError, IndexError)/try/except:(TypeError, AttributeError)/try {trail}
list-index lookup

## Variable._resolve_lookup#try/for:bit in self.lookups/try/except:(TypeError, AttributeError, KeyError, ValueError, IndexError)/try/except:(TypeError, AttributeError)/try/except:(IndexError, ValueError, KeyError, TypeError) {trail}
list index out of range

## Variable._resolve_lookup#try/for:bit in self.lookups/try/except:(TypeError, AttributeError, KeyError, ValueError, IndexError)/try/except:(TypeError, AttributeError)/try/except:(IndexError, ValueError, KeyError, TypeError) {lead~1}
invalid literal for int()

## Variable._resolve_lookup#try/for:bit in self.lookups/try/except:(TypeError, AttributeError, KeyError, ValueError, IndexError)/try/except:(TypeError, AttributeError)/try/except:(IndexError, ValueError, KeyError, TypeError) {lead~2}
current is a dict without `int(bit)` key

## Variable._resolve_lookup#try/for:bit in self.lookups/try/except:(TypeError, AttributeError, KeyError, ValueError, IndexError)/try/except:(TypeError, AttributeError)/try/except:(IndexError, ValueError, KeyError, TypeError) {lead~3}
unsubscriptable object

## Variable._resolve_lookup#try/for:bit in self.lookups/try/except:(TypeError, AttributeError, KeyError, ValueError, IndexError)/try/except:(TypeError, AttributeError)/try/except:(IndexError, ValueError, KeyError, TypeError)/raise:VariableDoesNotExist {trail}
missing attribute

## Variable._resolve_lookup#try/for:bit in self.lookups/if:callable(current)/if:getattr(current, 'do_not_call_in_templates', False)/else/try {trail}
method call (assuming no args required)

## Variable._resolve_lookup#try/for:bit in self.lookups/if:callable(current)/if:getattr(current, 'do_not_call_in_templates', False)/else/try/except:TypeError/try/except:TypeError {trail}
arguments *were* required

## Variable._resolve_lookup#try/for:bit in self.lookups/if:callable(current)/if:getattr(current, 'do_not_call_in_templates', False)/else/try/except:TypeError/try/except:TypeError/assign:current {trail}
invalid method call

## Node.must_be_first {lead}
Set this to True for nodes that must be first in the template (although
they can be preceded by text nodes.

## Node.render {doc}

        Return the node rendered as a string.
        

## Node.render_annotated {doc}

        Render the node. If debug is True and an exception occurs during
        rendering, the exception is annotated with contextual line information
        where it occurred in the template. For internal usage this method is
        preferred over using the render method directly.
        

## Node.render_annotated#try/except:Exception/if:context.template.engine.debug/if:not hasattr(e, '_culprit_node') {lead}
Store the actual node that caused the exception.

## Node.get_nodes_by_type {doc}

        Return a list of all nodes (within this node and its nodelist)
        of the given type
        

## NodeList.contains_nontext {lead}
Set to True the first time a non-TextNode is inserted by
extend_nodelist().

## NodeList.get_nodes_by_type {doc}
Return a list of all nodes of the given type

## TextNode.render_annotated {doc}

        Return the given value.

        The default implementation of this method handles exceptions raised
        during rendering, which is not necessary for text nodes.
        

## render_value_in_context {doc}

    Convert any value to a string to become part of a rendered template. This
    means escaping, if required, and conversion to a string. If value is a
    string, it's expected to already be translated.
    

## VariableNode.render#try/except:UnicodeDecodeError/return {lead}
Unicode conversion can fail sometimes for reasons out of our
control (e.g. exception rendering). In that case, we fail
quietly.

## kwarg_re {lead}
Regex for token keyword arguments

## token_kwargs {doc}

    Parse token keyword arguments and return a dictionary of the arguments
    retrieved from the ``bits`` token list.

    `bits` is a list containing the remainder of the token (split by spaces)
    that is to be checked for arguments. Valid arguments are removed from this
    list.

    `support_legacy` - if True, the legacy format ``1 as foo`` is accepted.
    Otherwise, only the standard ``foo=1`` format is allowed.

    There is no requirement for all remaining token ``bits`` to be keyword
    arguments, so return the dictionary as soon as an invalid argument format
    is reached.
    
