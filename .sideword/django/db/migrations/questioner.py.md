---
style: plain
---

## MigrationQuestioner {doc}

    Give the autodetector responses to questions it might have.
    This base class has a built-in noninteractive mode, but the
    interactive subclass is what the command-line arguments will use.
    

## MigrationQuestioner.ask_initial {doc}
Should we create an initial migration for the app?

## MigrationQuestioner.ask_initial#if:app_label in self.specified_apps {lead}
If it was specified on the command line, definitely true

## MigrationQuestioner.ask_initial#try~1 {lead}
Otherwise, we look to see if it has a migrations module
without any Python files in it, apart from __init__.py.
Apps from the new app template will have these; the Python
file check will ensure we skip South ones.

## MigrationQuestioner.ask_initial#try~1/except:LookupError {trail}
It's a fake app.

## MigrationQuestioner.ask_initial#if:migrations_import_path is None/return {lead}
It's an application with migrations disabled.

## MigrationQuestioner.ask_not_null_addition {doc}
Adding a NOT NULL field to a model.

## MigrationQuestioner.ask_not_null_addition#return {lead}
None means quit

## MigrationQuestioner.ask_not_null_alteration {doc}
Changing a NULL field to NOT NULL.

## MigrationQuestioner.ask_not_null_alteration#return {lead}
None means quit

## MigrationQuestioner.ask_rename {doc}
Was this field really renamed?

## MigrationQuestioner.ask_rename_model {doc}
Was this model really renamed?

## MigrationQuestioner.ask_merge {doc}
Should these migrations really be merged?

## MigrationQuestioner.ask_auto_now_add_addition {doc}
Adding an auto_now_add field to a model.

## MigrationQuestioner.ask_auto_now_add_addition#return {lead}
None means quit

## MigrationQuestioner.ask_unique_callable_default_addition {doc}
Adding a unique field with a callable default.

## MigrationQuestioner.ask_unique_callable_default_addition#return {lead}
None means continue.

## InteractiveMigrationQuestioner._ask_default {doc}

        Prompt for a default value.

        The ``default`` argument allows providing a custom default value (as a
        string) which will be shown to the user and used as the return value
        if the user doesn't provide any other input.
        

## InteractiveMigrationQuestioner.ask_not_null_addition {doc}
Adding a NOT NULL field to a model.

## InteractiveMigrationQuestioner.ask_not_null_alteration {doc}
Changing a NULL field to NOT NULL.

## InteractiveMigrationQuestioner.ask_rename {doc}
Was this field really renamed?

## InteractiveMigrationQuestioner.ask_rename_model {doc}
Was this model really renamed?

## InteractiveMigrationQuestioner.ask_auto_now_add_addition {doc}
Adding an auto_now_add field to a model.

## InteractiveMigrationQuestioner.ask_unique_callable_default_addition {doc}
Adding a unique field with a callable default.

## NonInteractiveMigrationQuestioner.ask_not_null_addition#call:self.log_lack_of_migration {lead}
We can't ask the user, so act like the user aborted.

## NonInteractiveMigrationQuestioner.ask_not_null_alteration#call:self.log {lead}
We can't ask the user, so set as not provided.

## NonInteractiveMigrationQuestioner.ask_auto_now_add_addition#call:self.log_lack_of_migration {lead}
We can't ask the user, so act like the user aborted.
