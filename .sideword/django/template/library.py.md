---
style: plain
---

## Library {doc}

    A class for registering template tags and filters. Compiled filter and
    template tag functions are stored in the filters and tags attributes.
    The filter, simple_tag, and inclusion_tag methods provide a convenient
    way to register callables as tags.
    

## Library.tag#if:name is None and compile_function is None/return {lead}
@register.tag()

## Library.tag#if:name is None and compile_function is None/elif:name is not None and compile_function is None/if:callable(name)/return {lead}
@register.tag

## Library.tag.dec {lead}
@register.tag('somename') or @register.tag(name='somename')

## Library.tag#if:name is None and compile_function is None/elif:name is not None and compile_function is not None/assign:self.tags[name] {lead}
register.tag('somename', somefunc)

## Library.filter {doc}

        Register a callable as a template filter. Example:

        @register.filter
        def lower(value):
            return value.lower()
        

## Library.filter.dec~1 {lead}
@register.filter()

## Library.filter#if:name is None and filter_func is None/elif:name is not None and filter_func is None/if:callable(name)/return {lead}
@register.filter

## Library.filter.dec~2 {lead}
@register.filter('somename') or @register.filter(name='somename')

## Library.filter#if:name is None and filter_func is None/elif:name is not None and filter_func is not None/assign:self.filters[name] {lead}
register.filter('somename', somefunc)

## Library.filter#if:name is None and filter_func is None/elif:name is not None and filter_func is not None/for:attr in ('expects_localtime', 'is_safe', 'needs_autoescape')/if:attr in flags/call:setattr {lead}
set the flag on the filter for FilterExpression.resolve

## Library.filter#if:name is None and filter_func is None/elif:name is not None and filter_func is not None/for:attr in ('expects_localtime', 'is_safe', 'needs_autoescape')/if:attr in flags/if:hasattr(filter_func, "_decorated_function") {lead}
set the flag on the innermost decorated function
for decorators that need it, e.g. stringfilter

## Library.simple_tag {doc}

        Register a callable as a compiled template tag. Example:

        @register.simple_tag
        def hello(*args, **kwargs):
            return 'world'
        

## Library.simple_tag#if:func is None/return {lead}
@register.simple_tag(...)

## Library.simple_tag#if:func is None/elif:callable(func)/return {lead}
@register.simple_tag

## Library.inclusion_tag {doc}

        Register a callable as an inclusion tag:

        @register.inclusion_tag('results.html')
        def show_results(poll):
            choices = poll.choice_set.all()
            return {'choices': choices}
        

## TagHelperNode {doc}

    Base class for tag helper nodes such as SimpleNode and InclusionNode.
    Manages the positional and keyword arguments to be passed to the decorated
    function.
    

## InclusionNode.render {doc}

        Render the specified template and context. Cache the template object
        in render_context to avoid reparsing and loading when used in a for
        loop.
        

## InclusionNode.render#assign:csrf_token {lead}
Copy across the CSRF token, if present, because inclusion tags are
often used for forms, and we need instructions for using CSRF
protection to be as simple as possible.

## parse_bits {doc}

    Parse bits for template tag helpers simple_tag and inclusion_tag, in
    particular by detecting syntax errors and by extracting positional and
    keyword arguments.
    

## parse_bits#for:bit in bits/assign:kwarg {lead}
First we try to extract a potential kwarg from the bit

## parse_bits#for:bit in bits/if:kwarg/assign:param, value {lead}
The kwarg was successfully extracted

## parse_bits#for:bit in bits/if:kwarg/if:param not in params and param not in kwonly and varkw is None/raise:TemplateSyntaxError {lead}
An unexpected keyword argument was supplied

## parse_bits#for:bit in bits/if:kwarg/if:param not in params and param not in kwonly and varkw is None/elif:param in kwargs/raise:TemplateSyntaxError {lead}
The keyword argument has already been supplied once

## parse_bits#for:bit in bits/if:kwarg/if:param not in params and param not in kwonly and varkw is None/else/assign:kwargs[str(param)] {lead}
All good, record the keyword argument

## parse_bits#for:bit in bits/if:kwarg/if:param not in params and param not in kwonly and varkw is None/else/if:param in unhandled_params/call:unhandled_params.remove {lead}
If using the keyword syntax for a positional arg, then
consume it.

## parse_bits#for:bit in bits/if:kwarg/if:param not in params and param not in kwonly and varkw is None/else/if:param in unhandled_params/elif:param in unhandled_kwargs/call:unhandled_kwargs.remove {lead}
Same for keyword-only arguments

## parse_bits#for:bit in bits/if:kwarg/else/if:kwargs/else/call:args.append {lead}
Record the positional argument

## parse_bits#for:bit in bits/if:kwarg/else/if:kwargs/else/try/call:unhandled_params.pop {lead}
Consume from the list of expected positional arguments

## parse_bits#if:defaults is not None/assign:unhandled_params {lead}
Consider the last n params handled, where n is the
number of defaults.

## parse_bits#if:unhandled_params or unhandled_kwargs/raise:TemplateSyntaxError {lead}
Some positional arguments were not supplied

## import_library {doc}

    Load a Library object from a template tag module.
    
