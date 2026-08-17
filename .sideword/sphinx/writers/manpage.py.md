---
style: plain
---

## <module> {doc}
Manual page writer, extended for Sphinx custom nodes.

## NestedInlineTransform {doc}

    Flatten nested inline nodes:

    Before:
        <strong>foo=<emphasis>1</emphasis>
        &bar=<emphasis>2</emphasis></strong>
    After:
        <strong>foo=</strong><emphasis>var</emphasis>
        <strong>&bar=</strong><emphasis>2</emphasis>
    

## NestedInlineTransform.apply#for:node in list(self.document.findall(matcher))/if:any(matcher(subnode) for subnode in node)/if:not len(node) {lead}
move node if all children became siblings of the node

## ManualPageTranslator {doc}

    Custom man page translator.
    

## ManualPageTranslator.section_level {lead}
first title is the manpage title

## ManualPageTranslator.__init__#assign:self._docinfo['title'] {lead}
docinfo set by man_pages config value

## ManualPageTranslator.__init__#if:self.settings.authors/assign:self._docinfo['author'] {lead}
don't set it if no author given

## ManualPageTranslator.__init__#assign:self._docinfo['title_upper'] {lead}
docinfo set by other config values

## ManualPageTranslator.__init__#for:label, translation in admonitionlabels.items() {lead}
Overwrite admonition label translations with our own

## ManualPageTranslator.header {lead}
overwritten -- added quotes around all .TH arguments

## ManualPageTranslator.visit_desc {lead~1}
\############################################################
Domain-specific object descriptions
\############################################################

## ManualPageTranslator.visit_desc {lead~2}
Top-level nodes for descriptions
\#################################

## ManualPageTranslator.visit_desc_name {lead}
Nodes for high-level structure in signatures
\#############################################

## ManualPageTranslator.visit_versionmodified {lead}
\#############################################

## ManualPageTranslator.visit_term {lead}
overwritten -- don't make whole of term bold if it includes strong node

## ManualPageTranslator.visit_comment {lead}
overwritten -- we don't want source comments to show up

## ManualPageTranslator.visit_footnote {lead}
overwritten -- added ensure_eol()

## ManualPageTranslator.visit_rubric {lead}
overwritten -- handle footnotes rubric

## ManualPageTranslator.visit_image {lead}
overwritten -- don't emit a warning for images

## ManualPageTranslator.visit_reference {lead}
overwritten -- don't visit inner marked up nodes

## ManualPageTranslator.visit_reference#call:self.visit_Text {lead}
avoid repeating escaping code... fine since
visit_Text calls astext() and only works on that afterwards

## ManualPageTranslator.visit_reference#if:uri.startswith(('mailto:', 'http:', 'https:', 'ftp:'))/if:self.config.man_show_urls and node.astext() != uri {lead}
if configured, put the URL after the link

## ManualPageTranslator.visit_caption {lead}
overwritten: handle section titles better than in 0.6 release

## ManualPageTranslator.visit_title {lead}
overwritten: handle section titles better than in 0.6 release

## ManualPageTranslator.visit_title#if:isinstance(node.parent, addnodes.seealso)/elif:isinstance(node.parent, nodes.section)/if:self.section_level == 0/raise:nodes.SkipNode {lead}
skip the document title
