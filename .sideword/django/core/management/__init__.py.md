---
style: plain
---

## find_commands {doc}

    Given a path to a management directory, return a list of all the command
    names that are available.
    

## load_command_class {doc}

    Given a command name and an application name, return the Command
    class instance. Allow all errors raised by the import process
    (ImportError, AttributeError) to propagate.
    

## get_commands {doc}

    Return a dictionary mapping command names to their callback applications.

    Look for a management.commands package in django.core, and in each
    installed application -- if a commands package exists, register all
    commands in that package.

    Core commands are always included. If a settings module has been
    specified, also include user-defined commands.

    The dictionary is in the format {command_name: app_name}. Key-value
    pairs from this dictionary can then be used in calls to
    load_command_class(app_name, command_name)

    If a specific version of a command must be loaded (e.g., with the
    startapp command), the instantiated module can be placed in the
    dictionary in place of the application name.

    The dictionary is cached on the first call and reused on subsequent
    calls.
    

## call_command {doc}

    Call the given command, with the given options and args/kwargs.

    This is the primary API you should use for calling specific commands.

    `command_name` may be a string or a command object. Using a string is
    preferred unless the command object is required for further processing or
    testing.

    Some examples:
        call_command('migrate')
        call_command('shell', plain=True)
        call_command('sqlmigrate', 'myapp')

        from django.core.management.commands import flush
        cmd = flush.Command()
        call_command(cmd, verbosity=0, interactive=False)
        # Do something with cmd ...
    

## call_command#if:isinstance(command_name, BaseCommand)/assign:command {lead}
Command object passed in.

## call_command#if:isinstance(command_name, BaseCommand)/else/try {lead}
Load the command object by name.

## call_command#if:isinstance(command_name, BaseCommand)/else/if:isinstance(app_name, BaseCommand)/assign:command {lead}
If the command is already loaded, use it directly.

## call_command#assign:parser {lead}
Simulate argument parsing to get the option defaults (see #10080 for details).

## call_command#assign:opt_mapping {lead}
Use the `dest` option name from the parser option

## call_command.get_actions#for:opt in parser._actions {lead}
Parser actions and actions from sub-parser choices.

## call_command#for:opt in parser_actions {lead}
Any required arguments which are passed in via **options must be passed
to parse_args().

## call_command#assign:stealth_options {lead}
Raise an error if any unknown options were passed.

## call_command#assign:args {lead}
Move positional args out of options to mimic legacy optparse

## ManagementUtility {doc}

    Encapsulate the logic of the django-admin and manage.py utilities.
    

## ManagementUtility.main_help_text {doc}
Return the script's main help text, as a string.

## ManagementUtility.main_help_text#if:commands_only/else/if:self.settings_exception is not None {lead}
Output an extra note if settings are not properly configured

## ManagementUtility.fetch_command {doc}

        Try to fetch the given subcommand, printing a message with the
        appropriate command called from the command line (usually
        "django-admin" or "manage.py") if it can't be found.
        

## ManagementUtility.fetch_command#assign:commands {lead}
Get commands outside of try block to prevent swallowing exceptions

## ManagementUtility.fetch_command#try/except:KeyError/if:os.environ.get('DJANGO_SETTINGS_MODULE')/expr:settings.INSTALLED_APPS {lead}
If `subcommand` is missing due to misconfigured settings, the
following line will retrigger an ImproperlyConfigured exception
(get_commands() swallows the original one) so the user is
informed about it.

## ManagementUtility.fetch_command#if:isinstance(app_name, BaseCommand)/assign:klass {lead}
If the command is already loaded, use it directly.

## ManagementUtility.autocomplete {doc}

        Output completion suggestions for BASH.

        The output of this function is passed to BASH's `COMREPLY` variable and
        treated as completion suggestions. `COMREPLY` expects a space
        separated string as the result.

        The `COMP_WORDS` and `COMP_CWORD` BASH environment variables are used
        to get information about the cli input. Please refer to the BASH
        man-page for more information about this variables.

        Subcommand options are saved as pairs. A pair consists of
        the long option string (e.g. '--exclude') and a boolean
        value indicating if the option requires arguments. When printing to
        stdout, an equal sign is appended to options which require arguments.

        Note: If debugging this function, it is recommended to write the debug
        output in a separate file. Otherwise the debug output will be treated
        and formatted as potential completion suggestions.
        

## ManagementUtility.autocomplete#if:'DJANGO_AUTO_COMPLETE' not in os.environ {lead}
Don't complete if user hasn't sourced bash_completion file.

## ManagementUtility.autocomplete#if:cword == 1 {lead}
subcommand

## ManagementUtility.autocomplete#if:cword == 1/elif:cwords[0] in subcommands and cwords[0] != 'help' {lead}
subcommand options
special case: the 'help' subcommand has no options

## ManagementUtility.autocomplete#if:cword == 1/elif:cwords[0] in subcommands and cwords[0] != 'help'/if:cwords[0] in ('dumpdata', 'sqlmigrate', 'sqlsequencereset', 'test') {lead}
special case: add the names of installed apps to options

## ManagementUtility.autocomplete#if:cword == 1/elif:cwords[0] in subcommands and cwords[0] != 'help'/if:cwords[0] in ('dumpdata', 'sqlmigrate', 'sqlsequencereset', 'test')/try/call:options.extend {lead}
Get the last part of the dotted path as the app name.

## ManagementUtility.autocomplete#if:cword == 1/elif:cwords[0] in subcommands and cwords[0] != 'help'/if:cwords[0] in ('dumpdata', 'sqlmigrate', 'sqlsequencereset', 'test')/try/except:ImportError/pass {lead}
Fail silently if DJANGO_SETTINGS_MODULE isn't set. The
user will find out once they execute the command.

## ManagementUtility.autocomplete#if:cword == 1/elif:cwords[0] in subcommands and cwords[0] != 'help'/assign:prev_opts {lead}
filter out previously specified options from available options

## ManagementUtility.autocomplete#if:cword == 1/elif:cwords[0] in subcommands and cwords[0] != 'help'/assign:options~2 {lead}
filter options by current input

## ManagementUtility.autocomplete#if:cword == 1/elif:cwords[0] in subcommands and cwords[0] != 'help'/for:opt_label, require_arg in options/if:require_arg {lead}
append '=' to options which require args

## ManagementUtility.autocomplete#call:sys.exit {lead}
Exit code of the bash completion function is never passed back to
the user, so it's safe to always exit with 0.
For more details see #25420.

## ManagementUtility.execute {doc}

        Given the command-line arguments, figure out which subcommand is being
        run, create a parser appropriate to that command, and run it.
        

## ManagementUtility.execute#try~1/except:IndexError/assign:subcommand {trail}
Display help if no arguments were given.

## ManagementUtility.execute#assign:parser {lead}
Preprocess options to extract --settings and --pythonpath.
These options could affect the commands that are available, so they
must be processed early.

## ManagementUtility.execute#call:parser.add_argument~3/arg:'args' {trail}
catch-all

## ManagementUtility.execute#try~2/except:CommandError/pass {trail}
Ignore any option errors at this point.

## ManagementUtility.execute#if:settings.configured/if:subcommand == 'runserver' and '--noreload' not in self.argv {lead}
Start the auto-reloading dev server even if the code is broken.
The hardcoded condition is a code smell but we can't rely on a
flag on the command class because we haven't located it yet.

## ManagementUtility.execute#if:settings.configured/if:subcommand == 'runserver' and '--noreload' not in self.argv/try/except:Exception/assign:apps.all_models {lead}
The exception will be raised later in the child process
started by the autoreloader. Pretend it didn't happen by
loading an empty list of applications.

## ManagementUtility.execute#if:settings.configured/if:subcommand == 'runserver' and '--noreload' not in self.argv/try/except:Exception/assign:_parser {lead}
Remove options not compatible with the built-in runserver
(e.g. options for the contrib.staticfiles' runserver).
Changes here require manually testing as described in
\#27522.

## ManagementUtility.execute#if:settings.configured/if:subcommand == 'runserver' and '--noreload' not in self.argv/else {lead}
In all other cases, django.setup() is required to succeed.

## ManagementUtility.execute#if:subcommand == 'help'/elif:subcommand == 'version' or self.argv[1:] == ['--version'] {lead}
Special-cases: We want 'django-admin --version' and
'django-admin --help' to work, for backwards compatibility.

## execute_from_command_line {doc}
Run a ManagementUtility.
