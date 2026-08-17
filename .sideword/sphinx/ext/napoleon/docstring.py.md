---
style: numpy
---

## <module> {doc}
Classes for docstring parsing and formatting.

## Deque {doc}

    A subclass of deque that mimics ``pockets.iterators.modify_iter``.

    The `.Deque.get` and `.Deque.next` methods are added.
    

## Deque.get {doc}

        Return the nth element of the stack, or ``self.sentinel`` if n is
        greater than the stack size.
        

## _convert_type_spec {doc}
Convert type specification to reference in reST.

## GoogleDocstring.__str__ {doc}
Return the parsed docstring in reStructuredText format.

        Returns
        -------
        unicode
            Unicode version of the docstring.

        

## GoogleDocstring.lines {doc}
Return the parsed lines of the docstring in reStructuredText format.

        Returns
        -------
        list(str)
            The lines of the docstring in a list.

        

## GoogleDocstring._load_custom_sections#if:self._config.napoleon_custom_sections is not None/for:entry in self._config.napoleon_custom_sections/if:isinstance(entry, str)/assign:self._sections[entry.lower()] {lead}
if entry is just a label, add to sections list,
using generic section logic.

## GoogleDocstring._load_custom_sections#if:self._config.napoleon_custom_sections is not None/for:entry in self._config.napoleon_custom_sections/if:isinstance(entry, str)/else/if:entry[1] == "params_style" {lead}
otherwise, assume entry is container;

## GoogleDocstring._load_custom_sections#if:self._config.napoleon_custom_sections is not None/for:entry in self._config.napoleon_custom_sections/if:isinstance(entry, str)/else/if:entry[1] == "params_style"/else/assign:self._sections[entry[0].lower()] {lead}
[0] is new section, [1] is the section to alias.
in the case of key mismatch, just handle as generic section.

## GoogleDocstring._parse_admonition#assign:lines {lead}
type (str, str) -> List[str]

## GoogleDocstring._parse_custom_generic_section#return {lead}
for now, no admonition for simple custom sections

## GoogleDocstring._parse_other_parameters_section#if:self._config.napoleon_use_param/assign:fields {lead}
Allow to declare multiple parameters at once (ex: x, y: int)

## GoogleDocstring._parse_parameters_section#if:self._config.napoleon_use_param/assign:fields {lead}
Allow to declare multiple parameters at once (ex: x, y: int)

## GoogleDocstring._parse_receives_section#if:self._config.napoleon_use_param/assign:fields {lead}
Allow to declare multiple parameters at once (ex: x, y: int)

## GoogleDocstring._parse_returns_section#for:_name, _type, _desc in fields/if:multi/else/if:any(field) {trail}
only add :returns: if there's something to say

## GoogleDocstring._lookup_annotation#if:self._config.napoleon_attr_annotations/if:self._what in ("module", "class", "exception") and self._obj/if:not hasattr(self, "_annotations") {lead}
cache the class annotations

## GoogleDocstring._lookup_annotation#return {lead}
No annotation found

## _tokenize_type_spec.postprocess#if:_default_regex.match(item)/assign:other {lead}
can't be separated by anything other than a single space
for now

## _token_type.is_numeric#try/call:complex {lead}
use complex to make sure every numeric value is detected as literal

## _token_type#if:token.startswith(" ") or token.endswith(" ")/elif:token in ("optional", "default")/assign:type_ {lead}
default is not a official keyword (yet) but supported by the
reference implementation (numpydoc) and widely used

## _convert_numpy_type_spec.convert_obj#if:translation in _SINGLETONS and default_translation == ":class:`%s`" {lead}
use :class: (the default) only if obj is not a standard singleton

## _convert_numpy_type_spec.convert_obj#if:translation in _SINGLETONS and default_translation == ":class:`%s`"/elif:translation == "..." and default_translation == ":class:`%s`"/assign:default_translation {lead}
allow referencing the builtin ...

## NumpyDocstring._consume_section_header#if:not _directive_regex.match(section)/call:self._lines.next {lead}
Consume the header underline

## NumpyDocstring._parse_numpydoc_see_also_section {doc}

        Derived from the NumpyDoc implementation of _parse_see_also.

        See Also
        --------
        func_name : Descriptive text
            continued text
        another_func_name : Descriptive text
        func_name1, func_name2, :meth:`func_name`, func_name3

        

## NumpyDocstring._parse_numpydoc_see_also_section.parse_item_name {doc}
Match ':role:`name`' or 'name'

## NumpyDocstring._parse_numpydoc_see_also_section#assign:items~2 {lead}
apply type aliases
