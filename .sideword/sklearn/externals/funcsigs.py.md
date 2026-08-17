---
style: plain
---

## <module>#import:__future__ {lead}
Copyright 2001-2013 Python Software Foundation; All Rights Reserved

## <module> {doc}
Function signature objects for callables

Back port of Python 3.3's function signature tools from the inspect module,
modified to be compatible with Python 2.7 and 3.2+.


## _get_user_defined_method#try/else/if:not isinstance(meth, _NonUserDefinedCallables)/return {lead}
Once '__signature__' will be added to 'C'-level
callables, this check won't be necessary

## signature {doc}
Get a signature object for the passed callable.

## signature#if:isinstance(obj, types.MethodType)/if:obj.__self__ is None/if:sig.parameters {lead}
Unbound method: the first parameter becomes positional-only

## signature#if:isinstance(obj, types.MethodType)/if:obj.__self__ is None/else/return {lead}
In this case we skip the first parameter of the underlying
function (usually `self` or `cls`).

## signature#try~2/assign:wrapped {lead}
Was this function wrapped by a decorator?

## signature#if:isinstance(obj, functools.partial)/for:arg_name, arg_value in ba.arguments.items()/if:arg_name in partial_keywords/assign:new_params[arg_name] {lead}
We set a new default value, because the following code
is correct:

  >>> def foo(a): print(a)
  >>> print(partial(partial(foo, a=10), a=20)())
  20
  >>> print(partial(partial(foo, a=10), a=20)(a=30))
  30

So, with 'partial' objects, passing a keyword argument is
like setting a new default value for the corresponding
parameter

We also mark this parameter with '_partial_kwarg'
flag.  Later, in '_bind', the 'default' value of this
parameter will be added to 'kwargs', to simulate
the 'functools.partial' real call.

## signature#assign:sig {post}
obj is a class or a metaclass

## signature#if:isinstance(obj, type)/assign:call {lead}
First, let's see if it has an overloaded __call__ defined
in its metaclass

## signature#if:isinstance(obj, type)/if:call is not None/else/assign:new {lead}
Now we check if the 'obj' class has a '__new__' method

## signature#if:isinstance(obj, type)/if:call is not None/else/if:new is not None/else/assign:init {lead}
Finally, we should have at least __init__ implemented

## signature#if:isinstance(obj, type)/elif:not isinstance(obj, _NonUserDefinedCallables)/assign:call {lead}
An object with __call__
We also check that the 'obj' is not an instance of
_WrapperDescriptor or _MethodWrapper to avoid
infinite recursion (and even potential segfault)

## signature#if:sig is not None/return {lead}
For classes and objects we skip the first parameter of their
__call__, __new__, or __init__ methods

## signature#if:isinstance(obj, types.BuiltinFunctionType)/assign:msg {lead}
Raise a nicer error message for builtins

## _void {doc}
A private marker - used in Parameter & Signature

## Parameter {doc}
Represents a parameter in a function signature.

    Has the following public attributes:

    * name : str
        The name of the parameter as a string.
    * default : object
        The default value for the parameter if specified.  If the
        parameter has no default value, this attribute is not set.
    * annotation
        The annotation for the parameter if specified.  If the
        parameter has no annotation, this attribute is not set.
    * kind : str
        Describes how argument values are bound to the parameter.
        Possible values: `Parameter.POSITIONAL_ONLY`,
        `Parameter.POSITIONAL_OR_KEYWORD`, `Parameter.VAR_POSITIONAL`,
        `Parameter.KEYWORD_ONLY`, `Parameter.VAR_KEYWORD`.
    

## Parameter.replace {doc}
Creates a customized copy of the Parameter.

## Parameter.__str__#if:self._annotation is not _empty {lead}
Add annotation and default value

## BoundArguments {doc}
Result of `Signature.bind` call.  Holds the mapping of arguments
    to the function's parameters.

    Has the following public attributes:

    * arguments : OrderedDict
        An ordered mutable mapping of parameters' names to arguments' values.
        Does not contain arguments' default values.
    * signature : Signature
        The Signature object that created this instance.
    * args : tuple
        Tuple of positional arguments values.
    * kwargs : dict
        Dict of keyword arguments values.
    

## BoundArguments.args#for:param_name, param in self._signature.parameters.items()/if:param.kind in (_VAR_KEYWORD, _KEYWORD_ONLY) or param._partial_kwarg/break {lead}
Keyword arguments mapped by 'functools.partial'
(Parameter._partial_kwarg is True) are mapped
in 'BoundArguments.kwargs', along with VAR_KEYWORD &
KEYWORD_ONLY

## BoundArguments.args#for:param_name, param in self._signature.parameters.items()/try/except:KeyError/break {lead}
We're done here. Other arguments
will be mapped in 'BoundArguments.kwargs'

## BoundArguments.args#for:param_name, param in self._signature.parameters.items()/try/else/if:param.kind == _VAR_POSITIONAL/call:args.extend {lead}
*args

## BoundArguments.args#for:param_name, param in self._signature.parameters.items()/try/else/if:param.kind == _VAR_POSITIONAL/else/call:args.append {lead}
plain argument

## BoundArguments.kwargs#for:param_name, param in self._signature.parameters.items()/try/else/if:param.kind == _VAR_KEYWORD/call:kwargs.update {lead}
**kwargs

## BoundArguments.kwargs#for:param_name, param in self._signature.parameters.items()/try/else/if:param.kind == _VAR_KEYWORD/else/assign:kwargs[param_name] {lead}
plain keyword argument

## Signature {doc}
A Signature object represents the overall signature of a function.
    It stores a Parameter object for each parameter accepted by the
    function, as well as information specific to the function itself.

    A Signature object has the following public attributes and methods:

    * parameters : OrderedDict
        An ordered mapping of parameters' names to the corresponding
        Parameter objects (keyword-only arguments are in the same order
        as listed in `code.co_varnames`).
    * return_annotation : object
        The annotation for the return type of the function if specified.
        If the function has no annotation for its return type, this
        attribute is not set.
    * bind(*args, **kwargs) -> BoundArguments
        Creates a mapping from positional and keyword arguments to
        parameters.
    * bind_partial(*args, **kwargs) -> BoundArguments
        Creates a partial mapping from positional and keyword arguments
        to parameters (simulating 'functools.partial' behavior.)
    

## Signature.__init__ {doc}
Constructs Signature from the given list of Parameter
        objects and 'return_annotation'.  All arguments are optional.
        

## Signature.from_function {doc}
Constructs Signature for the given python function

## Signature.from_function#assign:func_code {lead}
Parameter information.

## Signature.from_function#assign:non_default_count {lead}
Non-keyword-only parameters w/o defaults.

## Signature.from_function#for:offset, name in enumerate(positional[non_default_count:]) {lead}
... w/ defaults.

## Signature.from_function#if:func_code.co_flags & 0x04 {lead}
*args

## Signature.from_function#for:name in keyword_only {lead}
Keyword-only parameters.

## Signature.from_function#if:func_code.co_flags & 0x08 {lead}
**kwargs

## Signature.replace {doc}
Creates a customized copy of the Signature.
        Pass 'parameters' and/or 'return_annotation' arguments
        to override them in the new copy.
        

## Signature._bind {doc}
Private method.  Don't use directly.

## Signature._bind#if:partial/for:param_name, param in self.parameters.items() {lead}
Support for binding arguments to 'functools.partial' objects.
See 'functools.partial' case in 'signature()' implementation
for details.

## Signature._bind#if:partial/for:param_name, param in self.parameters.items()/if:param._partial_kwarg and param_name not in kwargs/assign:kwargs[param_name] {lead}
Simulating 'functools.partial' behavior

## Signature._bind#while:True/try {lead}
Let's iterate through the positional arguments and corresponding
parameters

## Signature._bind#while:True/try/except:StopIteration/try {lead}
No more positional arguments

## Signature._bind#while:True/try/except:StopIteration/try/except:StopIteration/break {lead}
No more parameters. That's it. Just need to check that
we have no `kwargs` after this while loop

## Signature._bind#while:True/try/except:StopIteration/try/else/if:param.kind == _VAR_POSITIONAL/break {lead}
That's OK, just empty *args.  Let's start parsing
kwargs

## Signature._bind#while:True/try/except:StopIteration/try/else/if:param.kind == _VAR_POSITIONAL/elif:param.kind == _VAR_KEYWORD or param.default is not _empty/assign:parameters_ex {lead}
That's fine too - we have a default value for this
parameter.  So, lets start parsing `kwargs`, starting
with the current parameter

## Signature._bind#while:True/try/else/try {lead}
We have a positional argument to process

## Signature._bind#while:True/try/else/try/else/if:param.kind in (_VAR_KEYWORD, _KEYWORD_ONLY)/raise:TypeError {lead}
Looks like we have no parameter for this positional
argument

## Signature._bind#while:True/try/else/try/else/if:param.kind == _VAR_POSITIONAL/assign:values {lead}
We have an '*args'-like argument, let's fill it with
all positional arguments we have left and move on to
the next phase

## Signature._bind#assign:kwargs_param {lead}
Now, we iterate through the remaining parameters to process
keyword arguments

## Signature._bind#for:param in itertools.chain(parameters_ex, parameters)/if:param.kind == _POSITIONAL_ONLY/raise:TypeError {lead}
This should never happen in case of a properly built
Signature object (but let's have this check here
to ensure correct behaviour just in case)

## Signature._bind#for:param in itertools.chain(parameters_ex, parameters)/if:param.kind == _VAR_KEYWORD/assign:kwargs_param {lead}
Memorize that we have a '**kwargs'-like parameter

## Signature._bind#for:param in itertools.chain(parameters_ex, parameters)/try/except:KeyError/if:not partial and param.kind != _VAR_POSITIONAL and param.default is _empty {lead}
We have no value for this parameter.  It's fine though,
if it has a default value, or it is an '*args'-like
parameter, left alone by the processing of positional
arguments.

## Signature._bind#if:kwargs/if:kwargs_param is not None/assign:arguments[kwargs_param.name] {lead}
Process our '**kwargs'-like parameter

## Signature.bind {doc}
Get a BoundArguments object, that maps the passed `args`
        and `kwargs` to the function's signature.  Raises `TypeError`
        if the passed arguments can not be bound.
        

## Signature.bind_partial {doc}
Get a BoundArguments object, that partially maps the
        passed `args` and `kwargs` to the function's signature.
        Raises `TypeError` if the passed arguments can not be bound.
        

## Signature.__str__#for:idx, param in enumerate(self.parameters.values())/if:kind == _VAR_POSITIONAL/assign:render_kw_only_separator {lead}
OK, we have an '*args'-like parameter, so we won't need
a '*' to separate keyword-only arguments

## Signature.__str__#for:idx, param in enumerate(self.parameters.values())/if:kind == _VAR_POSITIONAL/elif:kind == _KEYWORD_ONLY and render_kw_only_separator/call:result.append {lead}
We have a keyword-only parameter to render and we haven't
rendered an '*args'-like parameter before, so add a '*'
separator to the parameters list ("foo(arg1, *, arg2)" case)

## Signature.__str__#for:idx, param in enumerate(self.parameters.values())/if:kind == _VAR_POSITIONAL/elif:kind == _KEYWORD_ONLY and render_kw_only_separator/assign:render_kw_only_separator {lead}
This condition should be only triggered once, so
reset the flag
