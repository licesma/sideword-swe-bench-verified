---
style: plain
---

## <module> {doc}
Transforms for LaTeX builder.

## FootnoteDocnameUpdater {doc}
Add docname to footnote and footnote_reference nodes.

## SubstitutionDefinitionsRemover {doc}
Remove ``substitution_definition`` nodes from doctrees.

## SubstitutionDefinitionsRemover.default_priority {lead}
should be invoked after Substitutions process

## ShowUrlsTransform {doc}
Expand references to inline text or footnotes.

    For more information, see :confval:`latex_show_urls`.

    .. note:: This transform is used for integrated doctree
    

## ShowUrlsTransform.expanded {lead}
references are expanded to footnotes (or not)

## ShowUrlsTransform.run#try/assign:settings {lead}
replace id_prefix temporarily

## ShowUrlsTransform.run#try/finally/assign:settings.id_prefix {lead}
restore id_prefix

## ShowUrlsTransform.expand_show_urls#for:node in list(self.document.findall(nodes.reference))/if:uri.startswith(URI_SCHEMES)/if:node.astext() != uri/if:show_urls == 'footnote'/else {trail}
all other true values (b/w compat)

## ShowUrlsTransform.renumber_footnotes#for:footnote in collector.auto_footnotes/while:True {lead}
search unused footnote number

## ShowUrlsTransform.renumber_footnotes#for:footnote in collector.auto_footnotes/assign:old_label {lead}
assign new footnote number

## ShowUrlsTransform.renumber_footnotes#for:footnote in collector.auto_footnotes/assign:docname {lead}
update footnote_references by new footnote number

## FootnoteCollector {doc}
Collect footnotes and footnote references on the document

## LaTeXFootnoteTransform {doc}
Convert footnote definitions and references to appropriate form to LaTeX.

    * Replace footnotes on restricted zone (e.g. headings) by footnotemark node.
      In addition, append a footnotetext node after the zone.

      Before::

          <section>
              <title>
                  headings having footnotes
                  <footnote_reference>
                      1
              <footnote ids="id1">
                  <label>
                      1
                  <paragraph>
                      footnote body

      After::

          <section>
              <title>
                  headings having footnotes
                  <footnotemark refid="id1">
                      1
              <footnotetext ids="id1">
                  <label>
                      1
                  <paragraph>
                      footnote body

    * Integrate footnote definitions and footnote references to single footnote node

      Before::

          blah blah blah
          <footnote_reference refid="id1">
              1
          blah blah blah ...

          <footnote ids="id1">
              <label>
                  1
              <paragraph>
                  footnote body

      After::

          blah blah blah
          <footnote ids="id1">
              <label>
                  1
              <paragraph>
                  footnote body
          blah blah blah ...

    * Replace second and subsequent footnote references which refers same footnote definition
      by footnotemark node.  Additionally, the footnote definition node is marked as
      "referred".

      Before::

          blah blah blah
          <footnote_reference refid="id1">
              1
          blah blah blah
          <footnote_reference refid="id1">
              1
          blah blah blah ...

          <footnote ids="id1">
              <label>
                  1
              <paragraph>
                  footnote body

      After::

          blah blah blah
          <footnote ids="id1" referred=True>
              <label>
                  1
              <paragraph>
                  footnote body
          blah blah blah
          <footnotemark refid="id1">
              1
          blah blah blah ...

    * Remove unreferenced footnotes

      Before::

          <footnote ids="id1">
              <label>
                  1
              <paragraph>
                  Unreferenced footnote!

      After::

          <!-- nothing! -->

    * Move footnotes in a title of table or thead to head of tbody

      Before::

          <table>
              <title>
                  title having footnote_reference
                  <footnote_reference refid="id1">
                      1
              <tgroup>
                  <thead>
                      <row>
                          <entry>
                              header having footnote_reference
                              <footnote_reference refid="id2">
                                  2
                  <tbody>
                      <row>
                      ...

          <footnote ids="id1">
              <label>
                  1
              <paragraph>
                  footnote body

          <footnote ids="id2">
              <label>
                  2
              <paragraph>
                  footnote body

      After::

          <table>
              <title>
                  title having footnote_reference
                  <footnotemark refid="id1">
                      1
              <tgroup>
                  <thead>
                      <row>
                          <entry>
                              header having footnote_reference
                              <footnotemark refid="id2">
                                  2
                  <tbody>
                      <footnotetext ids="id1">
                          <label>
                              1
                          <paragraph>
                              footnote body

                      <footnotetext ids="id2">
                          <label>
                              2
                          <paragraph>
                              footnote body
                      <row>
                      ...
    

## BibliographyTransform {doc}
Gather bibliography entries to tail of document.

    Before::

        <document>
            <paragraph>
                blah blah blah
            <citation>
                ...
            <paragraph>
                blah blah blah
            <citation>
                ...
            ...

    After::

        <document>
            <paragraph>
                blah blah blah
            <paragraph>
                blah blah blah
            ...
            <thebibliography>
                <citation>
                    ...
                <citation>
                    ...
    

## CitationReferenceTransform {doc}
Replace pending_xref nodes for citation by citation_reference.

    To handle citation reference easily on LaTeX writer, this converts
    pending_xref nodes to citation_reference.
    

## CitationReferenceTransform.default_priority {trail}
before ReferencesResolver

## MathReferenceTransform {doc}
Replace pending_xref nodes for math by math_reference.

    To handle math reference easily on LaTeX writer, this converts pending_xref
    nodes to math_reference.
    

## MathReferenceTransform.default_priority {trail}
before ReferencesResolver

## LiteralBlockTransform {doc}
Replace container nodes for literal_block by captioned_literal_block.

## DocumentTargetTransform {doc}
Add :doc label to the first section of each document.

## DocumentTargetTransform.run#for:node in self.document.findall(addnodes.start_of_file)/if:section/call:section['ids'].append/arg:':doc' {trail}
special label for :doc:

## IndexInSectionTitleTransform {doc}
Move index nodes in section title to outside of the title.

    LaTeX index macro is not compatible with some handling of section titles
    such as uppercasing done on LaTeX side (cf. fncychap handling of ``\\chapter``).
    Moving the index node to after the title node fixes that.

    Before::

        <section>
            <title>
                blah blah <index entries=[...]/>blah
            <paragraph>
                blah blah blah
            ...

    After::

        <section>
            <title>
                blah blah blah
            <index entries=[...]/>
            <paragraph>
                blah blah blah
            ...
    

## IndexInSectionTitleTransform.run#for:node in list(self.document.findall(nodes.title))/if:isinstance(node.parent, nodes.section)/for:i, index in enumerate(node.findall(addnodes.index))/call:node.remove {lead}
move the index node next to the section title
