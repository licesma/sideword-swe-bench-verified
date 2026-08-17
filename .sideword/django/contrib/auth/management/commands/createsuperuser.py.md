---
style: plain
---

## <module> {doc}

Management utility to create superusers.


## Command.stdin#arg:'stdin' {trail}
Used for testing

## Command.handle#assign:password {lead}
If not provided, create the user with an unusable password

## Command.handle#assign:fake_user_data {lead}
Same as user_data but with foreign keys as fake model instances
instead of raw IDs.

## Command.handle#if:not options['interactive'] {lead}
Do quick and dirty validation if --noinput

## Command.handle#if:not options['interactive']/else/assign:default_username {lead}
Prompt for username/password, and any other required fields.
Enclose this whole thing in a try/except to catch
KeyboardInterrupt and exit gracefully.

## Command.handle#if:not options['interactive']/else/try/assign:verbose_field_name {lead}
Get a username

## Command.handle#if:not options['interactive']/else/try/for:field_name in self.UserModel.REQUIRED_FIELDS/while:user_data[field_name] is None/if:field.remote_field {lead}
Wrap any foreign keys in fake model instances

## Command.handle#if:not options['interactive']/else/try/while:password is None {lead}
Get a password

## Command.handle#if:not options['interactive']/else/try/while:password is None/if:password != password2/continue {lead}
Don't validate passwords that don't match.

## Command.handle#if:not options['interactive']/else/try/while:password is None/if:password.strip() == ''/continue {lead}
Don't validate blank passwords.

## Command.get_input_data {doc}

        Override this method if you want to customize data inputs or
        validation exceptions.
        
