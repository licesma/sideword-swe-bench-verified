---
style: plain
---

## sql_flush {doc}

    Returns a list of the SQL statements used to flush the database.

    If only_django is True, then only table names that have associated Django
    models and are in INSTALLED_APPS will be included.
    

## emit_pre_migrate_signal#for:app_config in apps.get_app_configs() {lead}
Emit the pre_migrate signal for every application.

## emit_post_migrate_signal#for:app_config in apps.get_app_configs() {lead}
Emit the post_migrate signal for every application.
