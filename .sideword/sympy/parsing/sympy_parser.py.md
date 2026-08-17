---
style: plain
---

## <module> {doc}
Transform a string with Python-like source code into SymPy expression. 

## _token_splittable {doc}

    Predicate for whether a token name can be split into multiple tokens.

    A token is splittable if it does not contain an underscore character and
    it is not the name of a Greek letter. This is used to implicitly convert
    expressions like 'xyz' into 'x*y*z'.
    

## _token_callable {doc}

    Predicate for whether a token name represents a callable function.

    Essentially wraps ``callable``, but looks up the token name in the
    locals and globals.
    

## AppliedFunction {doc}

    A group of tokens representing a function and its arguments.

    `exponent` is for handling the shorthand sin^2, ln^2, etc.
    

## AppliedFunction.expand {doc}
Return a list of tokens representing the function

## ParenthesisGroup {doc}
List of tokens representing an expression in parentheses.

## _group_parentheses._inner {doc}
Group tokens between parentheses with ParenthesisGroup.

        Also processes those tokens recursively.

        

## _group_parentheses._inner#for:token in tokens/if:token[0] == OP/if:token[1] == '('/elif:token[1] == ')'/if:len(stacks) > 0/call:stacks[-1].extend {lead}
We don't recurse here since the upper-level stack
would reprocess these tokens

## _group_parentheses._inner#for:token in tokens/if:token[0] == OP/if:token[1] == '('/elif:token[1] == ')'/if:len(stacks) > 0/else/assign:inner~1 {lead}
Recurse here to handle nested parentheses
Strip off the outer parentheses to avoid an infinite loop

## _apply_functions {doc}
Convert a NAME token + ParenthesisGroup into an AppliedFunction.

    Note that ParenthesisGroups, if not applied to any function, are
    converted back into lists of tokens.

    

## _implicit_multiplication {doc}
Implicitly adds '*' tokens.

    Cases:

    - Two AppliedFunctions next to each other ("sin(x)cos(x)")

    - AppliedFunction next to an open parenthesis ("sin x (cos x + 1)")

    - A close parenthesis next to an AppliedFunction ("(x+2)sin x")\

    - A close parenthesis next to an open parenthesis ("(x+2)(x+3)")

    - AppliedFunction next to an implicitly applied function ("sin(x)cos x")

    

## _implicit_multiplication#for:tok, nextTok in zip(tokens, tokens[1:])/if:tok[0] == OP and tok[1] == '.' and nextTok[0] == NAME/assign:skip {lead}
Dotted name. Do not do implicit multiplication

## _implicit_multiplication#for:tok, nextTok in zip(tokens, tokens[1:])/if:isinstance(tok, AppliedFunction) and isinstance(nextTok, AppliedFunction)/elif:isinstance(tok, AppliedFunction) and nextTok[0] == OP and nextTok[1] == '('/if:tok.function[1] == "Function" {lead}
Applied function followed by an open parenthesis

## _implicit_multiplication#for:tok, nextTok in zip(tokens, tokens[1:])/if:isinstance(tok, AppliedFunction) and isinstance(nextTok, AppliedFunction)/elif:tok[0] == OP and tok[1] == ')' and isinstance(nextTok, AppliedFunction)/call:result.append {lead}
Close parenthesis followed by an applied function

## _implicit_multiplication#for:tok, nextTok in zip(tokens, tokens[1:])/if:isinstance(tok, AppliedFunction) and isinstance(nextTok, AppliedFunction)/elif:tok[0] == OP and tok[1] == ')' and nextTok[0] == NAME/call:result.append {lead}
Close parenthesis followed by an implicitly applied function

## _implicit_multiplication#for:tok, nextTok in zip(tokens, tokens[1:])/if:isinstance(tok, AppliedFunction) and isinstance(nextTok, AppliedFunction)/elif:tok[0] == nextTok[0] == OP and tok[1] == ')' and nextTok[1] == '('/call:result.append {lead}
Close parenthesis followed by an open parenthesis

## _implicit_multiplication#for:tok, nextTok in zip(tokens, tokens[1:])/if:isinstance(tok, AppliedFunction) and isinstance(nextTok, AppliedFunction)/elif:isinstance(tok, AppliedFunction) and nextTok[0] == NAME/call:result.append {lead}
Applied function followed by implicitly applied function

## _implicit_multiplication#for:tok, nextTok in zip(tokens, tokens[1:])/if:isinstance(tok, AppliedFunction) and isinstance(nextTok, AppliedFunction)/elif:tok[0] == NAME and not _token_callable(tok, local_dict, global_dict) and nextTok[0] == OP and nextTok[1] == '('/call:result.append {lead}
Constant followed by parenthesis

## _implicit_multiplication#for:tok, nextTok in zip(tokens, tokens[1:])/if:isinstance(tok, AppliedFunction) and isinstance(nextTok, AppliedFunction)/elif:tok[0] == NAME and not _token_callable(tok, local_dict, global_dict) and nextTok[0] == NAME and not _token_callable(nextTok, local_dict, global_dict)/call:result.append {lead}
Constant followed by constant

## _implicit_multiplication#for:tok, nextTok in zip(tokens, tokens[1:])/if:isinstance(tok, AppliedFunction) and isinstance(nextTok, AppliedFunction)/elif:tok[0] == NAME and not _token_callable(tok, local_dict, global_dict) and (isinstance(nextTok, AppliedFunction) or nextTok[0] == NAME)/call:result.append {lead}
Constant followed by (implicitly applied) function

## _implicit_application {doc}
Adds parentheses as needed after functions.

## _implicit_application#assign:appendParen {trail}
number of closing parentheses to add

## _implicit_application#assign:skip {trail}
number of tokens to delay before adding a ')' (to

## _implicit_application#assign:skip {post}
capture **, ^, etc.)

## _implicit_application#assign:exponentSkip {trail}
skipping tokens before inserting parentheses to

## _implicit_application#assign:exponentSkip {post}
work with function exponentiation

## _implicit_application#for:tok, nextTok in zip(tokens, tokens[1:])/if:tok[0] == NAME and nextTok[0] not in [OP, ENDMARKER, NEWLINE]/elif:tok[0] == NAME and nextTok[0] == OP and nextTok[1] == '**' {lead}
name followed by exponent - function exponentiation

## _implicit_application#for:tok, nextTok in zip(tokens, tokens[1:])/if:tok[0] == NAME and nextTok[0] not in [OP, ENDMARKER, NEWLINE]/elif:exponentSkip/if:isinstance(tok, AppliedFunction) or (tok[0] == OP and tok[1] == '*') {lead}
if the last token added was an applied function (i.e. the
power of the function exponent) OR a multiplication (as
implicit multiplication would have added an extraneous
multiplication)

## _implicit_application#for:tok, nextTok in zip(tokens, tokens[1:])/if:tok[0] == NAME and nextTok[0] not in [OP, ENDMARKER, NEWLINE]/elif:exponentSkip/if:isinstance(tok, AppliedFunction) or (tok[0] == OP and tok[1] == '*')/if:not (nextTok[0] == OP and nextTok[1] == '*') {lead}
don't add anything if the next token is a multiplication
or if there's already a parenthesis (if parenthesis, still
stop skipping tokens)

## function_exponentiation#for:tok, nextTok in zip(tokens, tokens[1:])/if:tok[0] == NAME and nextTok[0] == OP and nextTok[1] == '**'/elif:consuming_exponent/if:tok[0] == nextTok[0] == OP and tok[1] == ')' and nextTok[1] == '(' {lead}
only want to stop after hitting )

## function_exponentiation#for:tok, nextTok in zip(tokens, tokens[1:])/if:tok[0] == NAME and nextTok[0] == OP and nextTok[1] == '**'/elif:consuming_exponent/if:tok[0] == nextTok[0] == OP and tok[1] == '*' and nextTok[1] == '(' {lead}
if implicit multiplication was used, we may have )*( instead

## split_symbols_custom._split_symbols#for:tok in tokens/if:split_previous/assign:split_previous {lead}
throw out closing parenthesis of Symbol that was split

## split_symbols_custom._split_symbols#for:tok in tokens/if:tok[0] == NAME and tok[1] in ['Symbol', 'Function']/elif:split and tok[0] == NAME/if:predicate(symbol)/assign:tok_type {trail}
Symbol or Function

## split_symbols_custom._split_symbols#for:tok in tokens/if:tok[0] == NAME and tok[1] in ['Symbol', 'Function']/elif:split and tok[0] == NAME/if:predicate(symbol)/del:result[-2:] {trail}
Get rid of the call to Symbol

## split_symbols_custom._split_symbols#for:tok in tokens/if:tok[0] == NAME and tok[1] in ['Symbol', 'Function']/elif:split and tok[0] == NAME/if:predicate(symbol)/assign:split {lead}
Set split_previous=True so will skip
the closing parenthesis of the original Symbol

## split_symbols {lead}
: Splits symbol names for implicit multiplication.
:
: Intended to let expressions like ``xyz`` be parsed as ``x*y*z``. Does not
: split Greek character names, so ``theta`` will *not* become
: ``t*h*e*t*a``. Generally this should be used with
: ``implicit_multiplication``.

## implicit_multiplication#for:step in (_group_parentheses(implicit_multiplication), _apply_functions, _implicit_multiplication) {lead}
These are interdependent steps, so we don't expose them separately

## auto_symbol {doc}
Inserts calls to ``Symbol``/``Function`` for undefined variables.

## auto_symbol#call:tokens.append/arg:(None, None)/item:None~1 {trail}
so zip traverses all tokens

## auto_symbol#for:tok, nextTok in zip(tokens, tokens[1:])/if:tokNum == NAME/assign:name {post~1}
Don't convert attribute access

## auto_symbol#for:tok, nextTok in zip(tokens, tokens[1:])/if:tokNum == NAME/assign:name {post~2}
Don't convert keyword arguments

## auto_symbol#for:tok, nextTok in zip(tokens, tokens[1:])/if:tokNum == NAME/assign:name {post~3}
the name has already been defined

## lambda_notation {doc}
Substitutes "lambda" with its SymPy equivalent Lambda().
    However, the conversion doesn't take place if only "lambda"
    is passed because that is a syntax error.

    

## lambda_notation#if:toknum == NAME and tokval == 'lambda'/if:tokLen == 2 or tokLen == 3 and tokens[1][0] == NEWLINE/call:result.extend {lead}
In Python 3.6.7+, inputs without a newline get NEWLINE added to
the tokens

## factorial_notation {doc}
Allows standard notation for factorial.

## convert_xor {doc}
Treats XOR, ``^``, as exponentiation, ``**``.

## repeated_decimals {doc}

    Allows 0.2[1] notation to represent the repeated decimal 0.2111... (19/90)

    Run this before auto_number.

    

## repeated_decimals#assign:num {lead}
num will running match any DECIMAL [ INTEGER ]

## repeated_decimals#for:toknum, tokval in tokens/if:toknum == NUMBER/if:not num and '.' in tokval and 'e' not in tokval.lower() and 'j' not in tokval.lower()/elif:is_digit(tokval) and len(num) == 3 and is_digit(num[-1][1])/call:num.append {lead}
Python 2 tokenizes 00123 as '00', '123'
Python 3 tokenizes 01289 as '012', '89'

## repeated_decimals#for:toknum, tokval in tokens/if:toknum == NUMBER/elif:toknum == OP/if:tokval == '[' and len(num) == 1/elif:tokval == '.' and not num/call:num.append {lead}
handle .[1]

## repeated_decimals#for:toknum, tokval in tokens/if:num and num[-1][1] == ']'/assign:result {lead}
pre.post[repetend] = a + b/c + d/e where a = pre, b/c = post,
and d/e = repetend

## repeated_decimals#for:toknum, tokval in tokens/if:num and num[-1][1] == ']'/assign:post, repetends {post}
or else interpreted as octal

## auto_number {doc}

    Converts numeric literals to use SymPy equivalents.

    Complex numbers use ``I``, integer literals use ``Integer``, and float
    literals use ``Float``.

    

## rationalize {doc}
Converts floats into ``Rational``. Run AFTER ``auto_number``.

## _transform_equals_sign {doc}
Transforms the equals sign ``=`` to instances of Eq.

    This is a helper function for ``convert_equals_signs``.
    Works with expressions containing one equals sign and no
    nesting. Expressions like ``(1=2)=False`` will not work with this
    and should be used with ``convert_equals_signs``.

    Examples: 1=2     to Eq(1,2)
              1*2=x   to Eq(1*2, x)

    This does not deal with function arguments yet.

    

## standard_transformations {lead}
: Standard transformations for :func:`parse_expr`.
: Inserts calls to :class:`~.Symbol`, :class:`~.Integer`, and other SymPy
: datatypes and allows the use of standard factorial notation (e.g. ``x!``).

## stringify_expr {doc}

    Converts the string ``s`` to Python code, in ``local_dict``

    Generally, ``parse_expr`` should be used.
    

## eval_expr {doc}

    Evaluate Python code generated by ``stringify_expr``.

    Generally, ``parse_expr`` should be used.
    

## eval_expr#assign:expr/arg:code {trail}
take local objects in preference

## parse_expr#try/for:i in local_dict.pop(None, ()) {lead}
restore neutral definitions for names

## parse_expr#try/except:Exception/for:i in local_dict.pop(None, ()) {lead}
restore neutral definitions for names

## evaluateFalse {doc}

    Replaces operators with the SymPy equivalent and sets evaluate=False.
    

## evaluateFalse#assign:node~3 {lead}
node is a Module, we want an Expression

## EvaluateFalseTransformer.visit_BinOp#if:node.op.__class__ in self.operators/if:rev {trail}
undo reversal

## EvaluateFalseTransformer.visit_BinOp#if:node.op.__class__ in self.operators/if:sympy_class in ('Add', 'Mul')/assign:new_node.args {lead}
Denest Add or Mul as appropriate

## _transformation {lead}
items can be added but never re-ordered
