---
style: plain
---

## _builtin_context_processors {lead}
Hard-coded processor for easier use of CSRF protection.

## ContextPopException {doc}
pop() has been called more times than push()

## BaseContext.__setitem__ {doc}
Set a variable in the current context

## BaseContext.set_upward {doc}

        Set a variable in one of the higher contexts if it exists there,
        otherwise in the current context.
        

## BaseContext.__getitem__ {doc}
Get a variable's value, starting at the current context and going upward

## BaseContext.__delitem__ {doc}
Delete a variable from the current context

## BaseContext.new {doc}

        Returns a new context with the same properties, but with only the
        values given in 'values' stored.
        

## BaseContext.flatten {doc}

        Returns self.dicts as one dictionary
        

## BaseContext.__eq__ {doc}

        Compares two contexts by comparing theirs 'dicts' attributes.
        

## BaseContext.__eq__#if:isinstance(other, BaseContext)/return {lead}
because dictionaries can be put in different order
we have to flatten them like in templates

## BaseContext.__eq__#return {lead}
if it's not comparable return false

## Context {doc}
A stack container for variable context

## Context.template {lead}
Set to the original template -- as opposed to extended or included
templates -- during rendering, see bind_template.

## Context.update {doc}
Pushes other_dict to the stack of dictionaries in the Context

## RenderContext {doc}

    A stack container for storing Template state.

    RenderContext simplifies the implementation of template Nodes by providing a
    safe place to store state between invocations of a node's `render` method.

    The RenderContext also provides scoping rules that are more sensible for
    'template local' variables. The render context stack is pushed before each
    template is rendered, creating a fresh scope with nothing in it. Name
    resolution fails if a variable is not found at the top of the RequestContext
    stack. Thus, variables are local to a specific template and don't affect the
    rendering of other templates as they would if they were stored in the normal
    template context.
    

## RequestContext {doc}

    This subclass of template.Context automatically populates itself using
    the processors defined in the engine's configuration.
    Additional processors can be specified as a list of callables
    using the "processors" keyword argument.
    

## RequestContext.__init__#call:self.update~1 {lead}
placeholder for context processors output

## RequestContext.__init__#call:self.update~2 {lead}
empty dict for any new modifications
(so that context processors don't overwrite them)

## RequestContext.bind_template#assign:processors {lead}
Set context processors according to the template engine's settings.

## RequestContext.bind_template#try/finally/assign:self.dicts[self._processors_index] {lead}
Unset context processors.

## RequestContext.new#if:hasattr(new_context, '_processors_index') {lead}
This is for backwards-compatibility: RequestContexts created via
Context.new don't include values from context processors.

## make_context {doc}

    Create a suitable Context from a plain dict and optionally an HttpRequest.
    

## make_context#if:request is None/else/assign:original_context {lead}
The following pattern is required to ensure values from
context override those from template context processors.
