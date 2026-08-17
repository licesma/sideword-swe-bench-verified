---
style: plain
---

## <module> {doc}

Parser and utilities for the smart 'if' tag


## <module> {lead}
Using a simple top down parser, as described here:
   http://effbot.org/zone/simple-top-down-parsing.htm.
'led' = left denotation
'nud' = null denotation
'bp' = binding power (left = lbp, right = rbp)

## TokenBase {doc}

    Base class for operators and literals, mainly for debugging and for throwing
    syntax errors.
    

## TokenBase.id {trail}
node/token type name

## TokenBase.value {trail}
used by literals

## TokenBase#assign:first {trail}
used by tree nodes

## TokenBase.nud#raise:parser.error_class {lead}
Null denotation - called in prefix context

## TokenBase.led#raise:parser.error_class {lead}
Left denotation - called in infix context

## TokenBase.display {doc}

        Return what to display in error messages for this node
        

## infix {doc}

    Create an infix operator, given a binding power and a function that
    evaluates the node.
    

## infix.Operator.eval#try/except:Exception/return {lead}
Templates shouldn't throw exceptions when rendering.  We are
most likely to get exceptions for things like {% if foo in bar
%} where 'bar' does not support 'in', so default to False

## prefix {doc}

    Create a prefix operator, given a binding power and a function that
    evaluates the node.
    

## OPERATORS {lead}
Operator precedence follows Python.
We defer variable evaluation to the lambda to ensure that terms are
lazily evaluated using Python's boolean parsing logic.

## <module>#for:key, op in OPERATORS.items() {lead}
Assign 'id' to each:

## Literal {doc}

    A basic self-resolvable object similar to a Django template variable.
    

## Literal.id {lead}
IfParser uses Literal in create_var, but TemplateIfParser overrides
create_var so that a proper implementation that actually resolves
variables, filters etc. is used.

## IfParser.__init__#assign:num_tokens {lead}
Turn 'is','not' and 'not','in' into single tokens.

## IfParser.__init__#while:i < num_tokens/if:token == "is" and i + 1 < num_tokens and tokens[i + 1] == "not"/assign:i {trail}
skip 'not'

## IfParser.__init__#while:i < num_tokens/if:token == "is" and i + 1 < num_tokens and tokens[i + 1] == "not"/elif:token == "not" and i + 1 < num_tokens and tokens[i + 1] == "in"/assign:i {trail}
skip 'in'

## IfParser.parse#if:self.current_token is not EndToken {lead}
Check that we have exhausted all the tokens
