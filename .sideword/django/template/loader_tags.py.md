---
style: plain
---

## BlockContext.blocks {lead}
Dictionary of FIFO queues.

## BlockNode.render#with:context.push()/if:block_context is None/else/assign:block {lead}
Create new block so we can store context without thread-safety issues.

## ExtendsNode.find_template {doc}

        This is a wrapper around engine.find_template(). A history is kept in
        the render_context attribute between successive extends calls and
        passed as the skip argument. This enables extends to work recursively
        without extending the same template twice.
        

## ExtendsNode.get_parent#if:isinstance(parent, Template)/return {lead}
parent is a django.template.Template

## ExtendsNode.get_parent#if:isinstance(getattr(parent, 'template', None), Template)/return {lead}
parent is a django.template.backends.django.Template

## ExtendsNode.render#call:block_context.add_blocks {lead}
Add the block nodes from this node to the block context

## ExtendsNode.render#for:node in compiled_parent.nodelist {lead}
If this block's parent doesn't have an extends node it is the root,
and its block nodes also need to be added to the block context.

## ExtendsNode.render#for:node in compiled_parent.nodelist/if:not isinstance(node, TextNode) {lead}
The ExtendsNode has to be the first non-text node.

## ExtendsNode.render#with:context.render_context.push_state(compiled_parent, isolated_context=False) {lead}
Call Template._render explicitly so the parser context stays
the same.

## IncludeNode.render {doc}

        Render the specified template and context. Cache the template object
        in render_context to avoid reparsing and loading when used in a for
        loop.
        

## IncludeNode.render#if:not callable(getattr(template, 'render', None)) {lead}
Does this quack like a Template?

## IncludeNode.render#if:not callable(getattr(template, 'render', None))/assign:template_name {lead}
If not, try the cache and select_template().

## IncludeNode.render#if:not callable(getattr(template, 'render', None))/elif:hasattr(template, 'template') {lead}
Use the base.Template of a backends.django.Template.

## do_block {doc}

    Define a block that can be overridden by child templates.
    

## do_block#assign:bits {lead}
token.split_contents() isn't useful here because this tag doesn't accept variable as arguments

## do_block#try {lead}
Keep track of the names of BlockNodes found in this template, so we can
check for duplication.

## do_block#try/except:AttributeError {trail}
parser.__loaded_blocks isn't a list yet

## do_block#assign:endblock {lead}
This check is kept for backwards-compatibility. See #3100.

## construct_relative_path {doc}

    Convert a relative path (starting with './' or '../') to the full template
    name based on the current_template_name.
    

## construct_relative_path#if:not new_name.startswith(('./', '../'))/return {lead}
relative_name is a variable or a literal that doesn't contain a
relative path.

## do_extends {doc}

    Signal that this template extends a parent template.

    This tag may be used in two ways: ``{% extends "base" %}`` (with quotes)
    uses the literal value "base" as the name of the parent template to extend,
    or ``{% extends variable %}`` uses the value of ``variable`` as either the
    name of the parent template to extend (if it evaluates to a string) or as
    the parent template itself (if it evaluates to a Template object).
    

## do_include {doc}

    Load a template and render it with the current context. You can pass
    additional context using keyword arguments.

    Example::

        {% include "foo/some_include" %}
        {% include "foo/some_include" with bar="BAZZ!" baz="BING!" %}

    Use the ``only`` argument to exclude the current context when rendering
    the included template::

        {% include "foo/some_include" only %}
        {% include "foo/some_include" with bar="1" only %}
    
