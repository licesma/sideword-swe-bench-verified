---
style: plain
---

## <module> {doc}

    sphinx.transforms
    ~~~~~~~~~~~~~~~~~

    Docutils transforms used by Sphinx when reading documents.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## SphinxTransform {doc}
A base class of Transforms.

    Compared with ``docutils.transforms.Transform``, this class improves accessibility to
    Sphinx APIs.
    

## SphinxTransform.app {doc}
Reference to the :class:`.Sphinx` object.

## SphinxTransform.env {doc}
Reference to the :class:`.BuildEnvironment` object.

## SphinxTransform.config {doc}
Reference to the :class:`.Config` object.

## SphinxTransformer {doc}

    A transformer for Sphinx.
    

## SphinxTransformer.apply_transforms#if:isinstance(self.document, nodes.document)/else/try {lead}
wrap the target node by document node during transforming

## DefaultSubstitutions {doc}

    Replace some substitutions if they aren't defined in the document.
    

## DefaultSubstitutions.default_priority {lead}
run before the default Substitutions

## DefaultSubstitutions.apply#assign:to_handle {lead}
only handle those not otherwise defined in the document

## DefaultSubstitutions.apply#for:ref in self.document.traverse(nodes.substitution_reference)/if:refname in to_handle/if:refname == 'today' and not text/assign:text {lead}
special handling: can also specify a strftime format

## MoveModuleTargets {doc}

    Move module targets that are the first thing in a section to the section
    title.

    XXX Python specific
    

## MoveModuleTargets.apply#for:node in self.document.traverse(nodes.target)/if:not node['ids']/continue {post}
index 0 is the section title node

## HandleCodeBlocks {doc}

    Several code block related transformations.
    

## HandleCodeBlocks.apply#for:node in self.document.traverse(nodes.block_quote) {lead}
move doctest blocks out of blockquotes

## HandleCodeBlocks.apply#for:node in self.document.traverse(nodes.block_quote) {post}
combine successive doctest blocks
for node in self.document.traverse(nodes.doctest_block):
   if node not in node.parent.children:
       continue
   parindex = node.parent.index(node)
   while len(node.parent) > parindex+1 and \
           isinstance(node.parent[parindex+1], nodes.doctest_block):
       node[0] = nodes.Text(node[0] + '\n\n' +
                            node.parent[parindex+1][0])
       del node.parent[parindex+1]

## AutoNumbering {doc}

    Register IDs of tables, figures and literal_blocks to assign numbers.
    

## SortIds {doc}

    Sort secion IDs so that the "id[0-9]+" one comes last.
    

## ApplySourceWorkaround {doc}

    update source and rawsource attributes
    

## AutoIndexUpgrader {doc}

    Detect old style; 4 column based indices and automatically upgrade to new style.
    

## ExtraTranslatableNodes {doc}

    make nodes translatable
    

## UnreferencedFootnotesDetector {doc}

    detect unreferenced footnotes and emit warnings
    

## UnreferencedFootnotesDetector.apply#for:node in self.document.footnotes/if:node['names'] == []/pass {lead}
footnote having duplicated number.  It is already warned at parser.

## DoctestTransform {doc}
Set "doctest" style to each doctest_block node

## FigureAligner {doc}

    Align figures to center by default.
    

## FilterSystemMessages {doc}
Filter system messages from a doctree.

## SphinxContentsFilter {doc}

    Used with BuildEnvironment.add_toc_from() to discard cross-file links
    within table-of-contents link nodes.
    

## SphinxSmartQuotes {doc}

    Customized SmartQuotes to avoid transform for some extra node types.

    refs: sphinx.parsers.RSTParser
    

## SphinxSmartQuotes.smartquotes_action {lead}
override default settings with :confval:`smartquotes_action`

## SphinxSmartQuotes.is_available#if:self.document.settings.smart_quotes is False/return {lead}
disabled by 3rd party extension (workaround)

## SphinxSmartQuotes.is_available#if:self.document.settings.smart_quotes is False/elif:self.config.smartquotes is False/return {lead}
disabled by confval smartquotes

## SphinxSmartQuotes.is_available#if:self.document.settings.smart_quotes is False/elif:self.app.builder.name in builders/return {lead}
disabled by confval smartquotes_excludes['builders']

## SphinxSmartQuotes.is_available#if:self.document.settings.smart_quotes is False/elif:self.config.language in languages/return {lead}
disabled by confval smartquotes_excludes['languages']

## SphinxSmartQuotes.is_available#assign:language {lead}
confirm selected language supports smart_quotes or not

## SphinxSmartQuotes.get_tokens#for:txtnode in txtnodes {lead}
A generator that yields ``(texttype, nodetext)`` tuples for a list
of "Text" nodes (interface to ``smartquotes.educate_tokens()``).

## SphinxSmartQuotes.get_tokens#for:txtnode in txtnodes/if:is_smartquotable(txtnode)/if:docutils.__version_info__ >= (0, 16)/assign:text {lead}
SmartQuotes uses backslash escapes instead of null-escapes

## SphinxSmartQuotes.get_tokens#for:txtnode in txtnodes/if:is_smartquotable(txtnode)/else/yield {lead}
skip smart quotes

## DoctreeReadEvent {doc}
Emit :event:`doctree-read` event.

## ManpageLink {doc}
Find manpage section numbers and names
