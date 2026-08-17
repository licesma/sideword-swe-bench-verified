---
style: plain
---

## Command.handle#assign:reset_sequences {lead}
The following are stealth options used by Django's internals.

## Command.handle#for:app_config in apps.get_app_configs() {lead}
Import the 'management' module within each installed app, to register
dispatcher events.

## Command.handle#if:confirm == 'yes'/if:sql_list and not inhibit_post_migrate {lead}
Empty sql_list may signify an empty database and post_migrate would then crash

## Command.handle#if:confirm == 'yes'/if:sql_list and not inhibit_post_migrate/call:emit_post_migrate_signal {lead}
Emit the post migrate signal. This allows individual applications to
respond as if the database had been migrated from scratch.
