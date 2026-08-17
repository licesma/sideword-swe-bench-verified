---
style: plain
---

## <module> {doc}

    sphinx.builders.gettext
    ~~~~~~~~~~~~~~~~~~~~~~~

    The MessageCatalogBuilder class.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:DefaultDict {trail}
for python3.5.1

## POHEADER {trail}
RemovedInSphinx40Warning

## Message {doc}
An entry of translatable message.

## Catalog {doc}
Catalog of translatable messages.

## Catalog.messages {post}
retain insertion order, a la OrderedDict

## Catalog.metadata {post}
msgid -> file, line, uid

## Catalog.add#if:not hasattr(origin, 'uid')/return {lead}
Nodes that are replicated like todo don't have a uid,
however i18n is also unnecessary.

## Catalog.add#if:msg not in self.metadata {trail}
faster lookup in hash

## MsgOrigin {doc}

    Origin holder for Catalog message origin.
    

## GettextRenderer.__init__#assign:self.env.filters['e'] {lead}
use texescape as escape filter

## I18nTags {doc}
Dummy tags module for I18nBuilder.

    To translate all text inside of only nodes, this class
    always returns True value even if no tags are defined.
    

## I18nBuilder {doc}

    General i18n builder.
    

## I18nBuilder.versioning_compare {post}
be set by `gettext_uuid`

## I18nBuilder.write_doc#if:'index' in self.env.config.gettext_additional_targets/for:node, entries in traverse_translatable_index(doctree) {lead}
Extract translatable messages from index entries.

## I18nBuilder.write_doc#if:'index' in self.env.config.gettext_additional_targets/for:node, entries in traverse_translatable_index(doctree)/for:typ, msg, tid, main, key_ in entries/for:m in split_index_msg(typ, msg)/if:typ == 'pair' and m in pairindextypes.values()/continue {lead}
avoid built-in translated message was incorporated
in 'sphinx.util.nodes.process_index_entry'

## timestamp {lead}
determine tzoffset once to remain unaffected by DST change during build

## source_date_epoch {lead}
set timestamp from SOURCE_DATE_EPOCH if set
see https://reproducible-builds.org/specs/source-date-epoch/

## MessageCatalogBuilder {doc}

    Builds gettext-style message catalogs (.pot files).
    

## MessageCatalogBuilder.finish#for:textdomain, catalog in status_iterator(self.catalogs.items(), __("writing message catalogs... "), "darkgreen", len(self.catalogs), self.app.verbosity, lambda textdomain__: textdomain__[0])/call:ensuredir {lead}
noop if config.gettext_compact is set
