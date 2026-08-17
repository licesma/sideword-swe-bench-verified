---
style: sphinx
---

## <module> {doc}

    sphinx.util.docfields
    ~~~~~~~~~~~~~~~~~~~~~

    "Doc fields" are reST field lists in object descriptions that will
    be domain-specifically transformed to a more appealing presentation.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## _is_single_paragraph {doc}
True if the node only contains one paragraph (and system messages).

## Field {doc}
A doc field that is never grouped.  It can have an argument or not, the
    argument can be linked using a specified *rolename*.  Field should be used
    for doc fields that usually don't occur more than once.

    The body can be linked using a specified *bodyrolename* if the content is
    just a single inline or text node.

    Example::

       :returns: description of the return value
       :rtype: description of the return type
    

## GroupedField {doc}

    A doc field that is grouped; i.e., all fields of that type will be
    transformed into one field with its body being a bulleted list.  It always
    has an argument.  The argument can be linked using the given *rolename*.
    GroupedField should be used for doc fields that can occur more than once.
    If *can_collapse* is true, this field will revert to a Field if only used
    once.

    Example::

       :raises ErrorClass: description when it is raised
    

## TypedField {doc}

    A doc field that is grouped and has type information for the arguments.  It
    always has an argument.  The argument can be linked using the given
    *rolename*, the type using the given *typerolename*.

    Two uses are possible: either parameter and type description are given
    separately, using a field from *names* and one from *typenames*,
    respectively, or both are given using a field from *names*, see the example.

    Example::

       :param foo: description of parameter foo
       :type foo:  SomeClass

       -- or --

       :param SomeClass foo: description of parameter foo
    

## TypedField.make_field.handle_item#if:fieldarg in types/assign:fieldtype {lead}
NOTE: using .pop() here to prevent a single type node to be
inserted twice into the doctree, which leads to
inconsistencies later when references are resolved

## DocFieldTransformer {doc}

    Transforms field lists in "doc field" syntax into better-looking
    equivalents, using the field type definitions given on a domain.
    

## DocFieldTransformer.__init__#try/except:Exception/call:warnings.warn {lead}
for 3rd party extensions directly calls this transformer.

## DocFieldTransformer.transform_all {doc}
Transform all field list children of a node.

## DocFieldTransformer.transform_all#for:child in node {lead}
don't traverse, only handle field lists that are immediate children

## DocFieldTransformer.transform {doc}
Transform a single field list *node*.

## DocFieldTransformer.transform#for:field in cast(List[nodes.field], node) {lead}
step 1: traverse all fields and collect field types and content

## DocFieldTransformer.transform#for:field in cast(List[nodes.field], node)/try/assign:fieldtype_name, fieldarg {lead}
split into field type and argument

## DocFieldTransformer.transform#for:field in cast(List[nodes.field], node)/try/except:ValueError/assign:fieldtype_name, fieldarg {lead}
maybe an argument-less field type?

## DocFieldTransformer.transform#for:field in cast(List[nodes.field], node)/if:_is_single_paragraph(field_body) {lead}
collect the content, trying not to keep unnecessary paragraphs

## DocFieldTransformer.transform#for:field in cast(List[nodes.field], node)/if:typedesc is None or typedesc.has_arg != bool(fieldarg) {lead}
sort out unknown fields

## DocFieldTransformer.transform#for:field in cast(List[nodes.field], node)/if:typedesc is None or typedesc.has_arg != bool(fieldarg)/assign:new_fieldname {lead}
either the field name is unknown, or the argument doesn't
match the spec; capitalize field name and be done with it

## DocFieldTransformer.transform#for:field in cast(List[nodes.field], node)/if:typedesc is None or typedesc.has_arg != bool(fieldarg)/if:typedesc and is_typefield and content and len(content) == 1 and isinstance(content[0], nodes.Text) {lead}
but if this has a type then we can at least link it

## DocFieldTransformer.transform#for:field in cast(List[nodes.field], node)/if:is_typefield {lead}
if the field specifies a type, put it in the types collection

## DocFieldTransformer.transform#for:field in cast(List[nodes.field], node)/if:is_typefield/assign:content {lead}
filter out only inline nodes; others will result in invalid
markup being written out

## DocFieldTransformer.transform#for:field in cast(List[nodes.field], node)/if:typedesc.is_typed {lead}
also support syntax like ``:param type name:``

## DocFieldTransformer.transform#for:field in cast(List[nodes.field], node)/if:typedesc.is_grouped {lead}
grouped entries need to be collected in one entry, while others
get one entry per field

## DocFieldTransformer.transform#assign:new_list {lead}
step 2: all entries are collected, construct the new field list

## DocFieldTransformer.transform#for:entry in entries/if:isinstance(entry, nodes.field)/assign:new_list {lead}
pass-through old field
