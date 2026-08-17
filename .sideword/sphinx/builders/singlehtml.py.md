---
style: plain
---

## <module> {doc}

    sphinx.builders.singlehtml
    ~~~~~~~~~~~~~~~~~~~~~~~~~~

    Single HTML builders.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## SingleFileHTMLBuilder {doc}

    A StandaloneHTMLBuilder subclass that puts the whole document tree on one
    HTML page.
    

## SingleFileHTMLBuilder.get_target_uri#if:docname in self.env.all_docs/return {lead}
all references are on the same page...

## SingleFileHTMLBuilder.get_target_uri#if:docname in self.env.all_docs/else/return {lead}
chances are this is a html_additional_page

## SingleFileHTMLBuilder.get_relative_uri#return {lead}
ignore source

## SingleFileHTMLBuilder.fix_refuris#assign:fname {lead}
fix refuris with double anchor

## SingleFileHTMLBuilder.assemble_toc_secnumbers#assign:new_secnumbers {lead}
Assemble toc_secnumbers to resolve section numbers on SingleHTML.
Merge all secnumbers to single secnumber.

Note: current Sphinx has refid confliction in singlehtml mode.
      To avoid the problem, it replaces key of secnumbers to
      tuple of docname and refid.

      There are related codes in inline_all_toctres() and
      HTMLTranslter#add_secnumber().

## SingleFileHTMLBuilder.assemble_toc_fignumbers#assign:new_fignumbers {lead}
Assemble toc_fignumbers to resolve figure numbers on SingleHTML.
Merge all fignumbers to single fignumber.

Note: current Sphinx has refid confliction in singlehtml mode.
      To avoid the problem, it replaces key of secnumbers to
      tuple of docname and refid.

      There are related codes in inline_all_toctres() and
      HTMLTranslter#add_fignumber().

## SingleFileHTMLBuilder.assemble_toc_fignumbers#for:docname, fignumlist in self.env.toc_fignumbers.items() {lead}
{'foo': {'figure': {'id2': (2,), 'id1': (1,)}}, 'bar': {'figure': {'id1': (3,)}}}

## SingleFileHTMLBuilder.get_doc_context#assign:toctree {lead}
no relation links...

## SingleFileHTMLBuilder.get_doc_context#if:toctree {lead}
if there is no toctree, toc is None

## SingleFileHTMLBuilder.write_additional_files#param:self {post}
no indices or search pages are supported

## SingleFileHTMLBuilder.write_additional_files#for:pagename, template in self.config.html_additional_pages.items() {lead}
additional pages from conf.py

## <module>#call:deprecated_alias {lead}
for compatibility
