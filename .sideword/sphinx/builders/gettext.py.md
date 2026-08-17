---
style: plain
---

## <module> {doc}
The MessageCatalogBuilder class.

## Message {doc}
An entry of translatable message.

## Catalog {doc}
Catalog of translatable messages.

## Catalog.messages {trail}
retain insertion order

## Catalog.metadata {lead}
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
    

## I18nBuilder.write_doc#if:'index' in self.env.config.gettext_additional_targets/for:node, entries in traverse_translatable_index(doctree) {lead}
Extract translatable messages from index entries.

## timestamp {lead}
determine tzoffset once to remain unaffected by DST change during build

## source_date_epoch {lead}
set timestamp from SOURCE_DATE_EPOCH if set
see https://reproducible-builds.org/specs/source-date-epoch/

## LocalTimeZone.tzname {trail}
purely to satisfy mypy

## MessageCatalogBuilder {doc}

    Builds gettext-style message catalogs (.pot files).
    

## MessageCatalogBuilder.finish#for:textdomain, catalog in status_iterator(self.catalogs.items(), __("writing message catalogs... "), "darkgreen", len(self.catalogs), self.app.verbosity, lambda textdomain__: textdomain__[0])/call:ensuredir {lead}
noop if config.gettext_compact is set
