
from __future__ import annotations

from typing import TYPE_CHECKING, Any, Sequence

from docutils import nodes
from docutils.nodes import Element

if TYPE_CHECKING:
    from sphinx.application import Sphinx

_DEPRECATED_OBJECTS = {
    'meta': (nodes.meta, 'docutils.nodes.meta'),  # type: ignore[attr-defined]
    'docutils_meta': (nodes.meta, 'docutils.nodes.meta'),  # type: ignore[attr-defined]
}


def __getattr__(name):
    if name not in _DEPRECATED_OBJECTS:
        raise AttributeError(f'module {__name__!r} has no attribute {name!r}')

    from sphinx.deprecation import _deprecation_warning

    deprecated_object, canonical_name = _DEPRECATED_OBJECTS[name]
    _deprecation_warning(__name__, name, canonical_name, remove=(7, 0))
    return deprecated_object


class document(nodes.document):

    def set_id(self, node: Element, msgnode: Element | None = None,
               suggested_prefix: str = '') -> str:
        return super().set_id(node, msgnode, suggested_prefix)  # type: ignore


class translatable(nodes.Node):

    def preserve_original_messages(self) -> None:
        raise NotImplementedError

    def apply_translated_message(self, original_message: str, translated_message: str) -> None:
        raise NotImplementedError

    def extract_original_messages(self) -> Sequence[str]:
        raise NotImplementedError


class not_smartquotable:
    support_smartquotes = False


class toctree(nodes.General, nodes.Element, translatable):

    def preserve_original_messages(self) -> None:
        rawentries = self.setdefault('rawentries', [])
        for title, _docname in self['entries']:
            if title:
                rawentries.append(title)

        if self.get('caption'):
            self['rawcaption'] = self['caption']

    def apply_translated_message(self, original_message: str, translated_message: str) -> None:
        for i, (title, docname) in enumerate(self['entries']):
            if title == original_message:
                self['entries'][i] = (translated_message, docname)

        if self.get('rawcaption') == original_message:
            self['caption'] = translated_message

    def extract_original_messages(self) -> list[str]:
        messages: list[str] = []

        messages.extend(self.get('rawentries', []))

        if 'rawcaption' in self:
            messages.append(self['rawcaption'])
        return messages



class _desc_classes_injector(nodes.Element, not_smartquotable):

    classes: list[str] = []

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self['classes'].extend(self.classes)



class desc(nodes.Admonition, nodes.Element):
    pass



class desc_signature(_desc_classes_injector, nodes.Part, nodes.Inline, nodes.TextElement):
    classes = ['sig', 'sig-object']

    @property
    def child_text_separator(self):
        if self.get('is_multiline'):
            return ' '
        else:
            return super().child_text_separator


class desc_signature_line(nodes.Part, nodes.Inline, nodes.FixedTextElement):
    sphinx_line_type = ''


class desc_content(nodes.General, nodes.Element):
    pass


class desc_inline(_desc_classes_injector, nodes.Inline, nodes.TextElement):
    classes = ['sig', 'sig-inline']

    def __init__(self, domain: str, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs, domain=domain)
        self['classes'].append(domain)




class desc_name(_desc_classes_injector, nodes.Part, nodes.Inline, nodes.FixedTextElement):
    classes = ['sig-name', 'descname']


class desc_addname(_desc_classes_injector, nodes.Part, nodes.Inline, nodes.FixedTextElement):
    classes = ['sig-prename', 'descclassname']


desc_classname = desc_addname


class desc_type(nodes.Part, nodes.Inline, nodes.FixedTextElement):
    pass


class desc_returns(desc_type):

    def astext(self) -> str:
        return ' -> ' + super().astext()


class desc_parameterlist(nodes.Part, nodes.Inline, nodes.FixedTextElement):
    child_text_separator = ', '

    def astext(self):
        return f'({super().astext()})'


class desc_parameter(nodes.Part, nodes.Inline, nodes.FixedTextElement):
    pass


class desc_optional(nodes.Part, nodes.Inline, nodes.FixedTextElement):
    child_text_separator = ', '

    def astext(self) -> str:
        return '[' + super().astext() + ']'


class desc_annotation(nodes.Part, nodes.Inline, nodes.FixedTextElement):
    pass




class desc_sig_element(nodes.inline, _desc_classes_injector):
    classes: list[str] = []

    def __init__(self, rawsource: str = '', text: str = '',
                 *children: Element, **attributes: Any) -> None:
        super().__init__(rawsource, text, *children, **attributes)
        self['classes'].extend(self.classes)



class desc_sig_space(desc_sig_element):
    classes = ["w"]

    def __init__(self, rawsource: str = '', text: str = ' ',
                 *children: Element, **attributes: Any) -> None:
        super().__init__(rawsource, text, *children, **attributes)


class desc_sig_name(desc_sig_element):
    classes = ["n"]


class desc_sig_operator(desc_sig_element):
    classes = ["o"]


class desc_sig_punctuation(desc_sig_element):
    classes = ["p"]


class desc_sig_keyword(desc_sig_element):
    classes = ["k"]


class desc_sig_keyword_type(desc_sig_element):
    classes = ["kt"]


class desc_sig_literal_number(desc_sig_element):
    classes = ["m"]


class desc_sig_literal_string(desc_sig_element):
    classes = ["s"]


class desc_sig_literal_char(desc_sig_element):
    classes = ["sc"]


SIG_ELEMENTS = [desc_sig_space,
                desc_sig_name,
                desc_sig_operator,
                desc_sig_punctuation,
                desc_sig_keyword, desc_sig_keyword_type,
                desc_sig_literal_number, desc_sig_literal_string, desc_sig_literal_char]



class versionmodified(nodes.Admonition, nodes.TextElement):
    pass


class seealso(nodes.Admonition, nodes.Element):
    pass


class productionlist(nodes.Admonition, nodes.Element):
    pass


class production(nodes.Part, nodes.Inline, nodes.FixedTextElement):
    pass



class index(nodes.Invisible, nodes.Inline, nodes.TextElement):
    pass


class centered(nodes.Part, nodes.TextElement):
    pass


class acks(nodes.Element):
    pass


class hlist(nodes.Element):
    pass


class hlistcol(nodes.Element):
    pass


class compact_paragraph(nodes.paragraph):
    pass


class glossary(nodes.Element):
    pass


class only(nodes.Element):
    pass



class start_of_file(nodes.Element):
    pass


class highlightlang(nodes.Element):
    pass


class tabular_col_spec(nodes.Element):
    pass



class pending_xref(nodes.Inline, nodes.Element):
    child_text_separator = ''


class pending_xref_condition(nodes.Inline, nodes.TextElement):
    pass


class number_reference(nodes.reference):
    pass


class download_reference(nodes.reference):
    pass


class literal_emphasis(nodes.emphasis, not_smartquotable):
    pass


class literal_strong(nodes.strong, not_smartquotable):
    pass


class manpage(nodes.Inline, nodes.FixedTextElement):
    pass


def setup(app: Sphinx) -> dict[str, Any]:
    app.add_node(toctree)

    app.add_node(desc)
    app.add_node(desc_signature)
    app.add_node(desc_signature_line)
    app.add_node(desc_content)
    app.add_node(desc_inline)

    app.add_node(desc_name)
    app.add_node(desc_addname)
    app.add_node(desc_type)
    app.add_node(desc_returns)
    app.add_node(desc_parameterlist)
    app.add_node(desc_parameter)
    app.add_node(desc_optional)
    app.add_node(desc_annotation)

    for n in SIG_ELEMENTS:
        app.add_node(n)

    app.add_node(versionmodified)
    app.add_node(seealso)
    app.add_node(productionlist)
    app.add_node(production)
    app.add_node(index)
    app.add_node(centered)
    app.add_node(acks)
    app.add_node(hlist)
    app.add_node(hlistcol)
    app.add_node(compact_paragraph)
    app.add_node(glossary)
    app.add_node(only)
    app.add_node(start_of_file)
    app.add_node(highlightlang)
    app.add_node(tabular_col_spec)
    app.add_node(pending_xref)
    app.add_node(number_reference)
    app.add_node(download_reference)
    app.add_node(literal_emphasis)
    app.add_node(literal_strong)
    app.add_node(manpage)

    return {
        'version': 'builtin',
        'parallel_read_safe': True,
        'parallel_write_safe': True,
    }
