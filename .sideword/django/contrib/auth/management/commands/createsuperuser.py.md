---
style: plain
---

## <module> {doc}

Management utility to create superusers.


## Command.stdin#arg:'stdin' {trail}
Used for testing

## Command.handle#try~1/else/assign:user_data[PASSWORD_FIELD] {lead}
If not provided, create the user with an unusable password.

## Command.handle#try~2/if:options['interactive']/assign:fake_user_data {lead}
Same as user_data but without many to many fields and with
foreign keys as fake model instances instead of raw IDs.

## Command.handle#try~2/if:options['interactive']/while:username is None {lead}
Prompt for username.

## Command.handle#try~2/if:options['interactive']/for:field_name in self.UserModel.REQUIRED_FIELDS {lead}
Prompt for required fields.

## Command.handle#try~2/if:options['interactive']/for:field_name in self.UserModel.REQUIRED_FIELDS/while:user_data[field_name] is None/if:field.many_to_one {lead}
Wrap any foreign keys in fake model instances

## Command.handle#try~2/if:options['interactive']/while:PASSWORD_FIELD in user_data and user_data[PASSWORD_FIELD] is None {lead}
Prompt for a password if the model has one.

## Command.handle#try~2/if:options['interactive']/while:PASSWORD_FIELD in user_data and user_data[PASSWORD_FIELD] is None/if:password != password2/continue {lead}
Don't validate passwords that don't match.

## Command.handle#try~2/if:options['interactive']/while:PASSWORD_FIELD in user_data and user_data[PASSWORD_FIELD] is None/if:password.strip() == ''/continue {lead}
Don't validate blank passwords.

## Command.handle#try~2/if:options['interactive']/else/if:PASSWORD_FIELD in user_data and 'DJANGO_SUPERUSER_PASSWORD' in os.environ {lead}
Non-interactive mode.
Use password from environment variable, if provided.

## Command.handle#try~2/if:options['interactive']/else/if:username is None~1 {lead}
Use username from environment variable, if not provided in
options.

## Command.get_input_data {doc}

        Override this method if you want to customize data inputs or
        validation exceptions.
        

## Command._validate_username {doc}
Validate username. If invalid, return a string error message.
