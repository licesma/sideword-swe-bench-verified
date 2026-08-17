---
style: plain
---

## <module> {doc}

    sphinx.environment.adapters.indexentries
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Index entries adapters for sphinx.environment.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## IndexEntries.create_index {doc}
Create the real index from the collected index entries.

## IndexEntries.create_index.add_entry#assign:word {lead}
Force the word to be unicode if it's a ASCII bytestring.
This will solve problems with unicode normalization later.
For instance the RFC role will add bytestrings at the moment

## IndexEntries.create_index#for:fn, entries in domain.entries.items()/for:type, value, tid, main, index_key in entries {lead}
new entry types must be listed in directives/other.py!

## IndexEntries.create_index.keyfunc0 {lead}
sort the index entries for same keyword.

## IndexEntries.create_index.keyfunc0#return/item:not main {trail}
show main entries at first

## IndexEntries.create_index.keyfunc {lead}
sort the index entries

## IndexEntries.create_index.keyfunc#if:category_key/assign:key {lead}
using specified category key to sort

## IndexEntries.create_index.keyfunc#if:lckey[0:1].isalpha() or lckey.startswith('_')/assign:sortkey {lead}
put non-symbol characters at the folloing group (1)

## IndexEntries.create_index.keyfunc#if:lckey[0:1].isalpha() or lckey.startswith('_')/else/assign:sortkey {lead}
put symbols at the front of the index (0)

## IndexEntries.create_index.keyfunc#return {lead}
ensure a determinstic order *within* letters by also sorting on
the entry itself

## IndexEntries.create_index#if:group_entries/assign:oldkey {lead}
fixup entries: transform
  func() (in module foo)
  func() (in module bar)
into
  func()
    (in module foo)
    (in module bar)

## IndexEntries.create_index#if:group_entries/while:i < len(newlist)/if:not subitems {lead}
cannot move if it has subitems; structure gets too complex

## IndexEntries.create_index#if:group_entries/while:i < len(newlist)/if:not subitems/if:m/if:oldkey == m.group(1)/call:oldsubitems.setdefault(m.group(2), [[], {}, _key])[0]. extend {lead}
prefixes match: add entry as subitem of the
previous entry

## IndexEntries.create_index.keyfunc2 {lead}
sort the sub-index entries

## IndexEntries.create_index.keyfunc3 {lead}
group the entries by letter

## IndexEntries.create_index.keyfunc3#assign:k, v {lead}
hack: mutating the subitems dicts to a list in the keyfunc

## IndexEntries.create_index.keyfunc3#if:v[2] is None/if:k.startswith('\N{RIGHT-TO-LEFT MARK}') {lead}
now calculate the key

## IndexEntries.create_index.keyfunc3#if:v[2] is None/if:letter.isalpha() or letter == '_'/else/return {lead}
get all other symbols under one heading
