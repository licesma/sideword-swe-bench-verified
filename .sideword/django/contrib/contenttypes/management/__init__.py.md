---
style: plain
---

## RenameContentType._rename#try/else/try/except:IntegrityError/assign:content_type.model {lead}
Gracefully fallback if a stale content type causes a
conflict as remove_stale_contenttypes will take care of
asking the user what should be done next.

## RenameContentType._rename#try/else/try/else/call:ContentType.objects.clear_cache {lead}
Clear the cache as the `get_by_natural_key()` call will cache
the renamed ContentType instance by its old model name.

## inject_rename_contenttypes_operations {doc}

    Insert a `RenameContentType` operation after every planned `RenameModel`
    operation.
    

## inject_rename_contenttypes_operations#try {lead}
Determine whether or not the ContentType model is available.

## inject_rename_contenttypes_operations#for:migration, backward in plan/if:(migration.app_label, migration.name) == ('contenttypes', '0001_initial')/if:backward {lead}
There's no point in going forward if the initial contenttypes
migration is unapplied as the ContentType model will be
unavailable from this point.

## inject_rename_contenttypes_operations#for:migration, backward in plan/if:not available {lead}
The ContentType model is not available yet.

## create_contenttypes {doc}

    Create content types for models in the given app.
    
