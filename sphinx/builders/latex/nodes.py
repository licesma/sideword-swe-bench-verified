
from docutils import nodes


class captioned_literal_block(nodes.container):
    pass


class footnotemark(nodes.Inline, nodes.Referential, nodes.TextElement):
    pass


class footnotetext(nodes.General, nodes.BackLinkable, nodes.Element,
                   nodes.Labeled, nodes.Targetable):
    pass


class math_reference(nodes.Inline, nodes.Referential, nodes.TextElement):
    pass


class thebibliography(nodes.container):
    pass


HYPERLINK_SUPPORT_NODES = (
    nodes.figure,
    nodes.literal_block,
    nodes.table,
    nodes.section,
    captioned_literal_block,
)
