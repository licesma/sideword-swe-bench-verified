---
style: plain
---

## DatabaseFeatures.can_use_chunked_reads {lead}
SQLite can read from a cursor since SQLite 3.6.5, subject to the caveat
that statements within a connection aren't isolated from each other. See
https://sqlite.org/isolation.html.

## DatabaseFeatures.can_alter_table_rename_column {lead}
Is "ALTER TABLE ... RENAME COLUMN" supported?

## DatabaseFeatures.supports_pragma_foreign_key_check {lead}
Deferred constraint checks can be emulated on SQLite < 3.20 but not in a
reasonably performant way.

## DatabaseFeatures.supports_atomic_references_rename#if:platform.mac_ver()[0].startswith('10.15.') and Database.sqlite_version_info == (3, 28, 0) {lead}
SQLite 3.28.0 bundled with MacOS 10.15 does not support renaming
references atomically.
