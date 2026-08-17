---
style: plain
---

## <module> {doc}
Generating content for autodoc using typehints

## record_typehints {doc}
Record type hints to env object.

## merge_typehints#try/except:KeyError/return {lead}
signature node does not have valid context info for the target object

## insert_field_list#if:desc/assign:index {lead}
insert just before sub object descriptions (ex. methods, nested classes, etc.)

## modify_field_list#for:field in fields/if:parts[0] == 'param'/if:len(parts) == 2/assign:arg {lead}
:param xxx:

## modify_field_list#for:field in fields/if:parts[0] == 'param'/if:len(parts) == 2/elif:len(parts) > 2/assign:name {lead}
:param xxx yyy:

## augment_descriptions_with_types#for:field in fields/if:parts[0] == 'param'/if:len(parts) == 2/call:has_description.add {lead}
:param xxx:

## augment_descriptions_with_types#for:field in fields/if:parts[0] == 'param'/if:len(parts) == 2/elif:len(parts) > 2/assign:name {lead}
:param xxx yyy:

## augment_descriptions_with_types#for:name, annotation in annotations.items() {lead}
Add 'type' for parameters with a description but no declared type.

## augment_descriptions_with_types#if:'return' in annotations {lead}
Add 'rtype' if 'return' is present and 'rtype' isn't.
