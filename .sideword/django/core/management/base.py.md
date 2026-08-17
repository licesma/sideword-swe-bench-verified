---
style: plain
---

## <module> {doc}

Base classes for writing management commands (named commands which can
be executed through ``django-admin`` or ``manage.py``).


## CommandError {doc}

    Exception class indicating a problem while executing a management
    command.

    If this exception is raised during the execution of a management
    command, it will be caught and turned into a nicely-printed error
    message to the appropriate output stream (i.e., stderr); as a
    result, raising this exception (with a sensible description of the
    error) is the preferred way to indicate that something has gone
    wrong in the execution of a command.
    

## SystemCheckError {doc}

    The system check framework detected unrecoverable errors.
    

## CommandParser {doc}

    Customized ArgumentParser class to improve some error messages and prevent
    SystemExit in several occasions, as SystemExit is unacceptable when a
    command is called programmatically.
    

## CommandParser.parse_args#if:self.missing_args_message and not (args or any(not arg.startswith('-') for arg in args)) {lead}
Catch missing argument for a better error message

## handle_default_options {doc}

    Include any default options that all commands should accept here
    so that ManagementUtility can handle them before searching for
    user commands.
    

## no_translations {doc}
Decorator that forces a command to run with translations deactivated.

## DjangoHelpFormatter {doc}

    Customized formatter so that command-specific arguments appear in the
    --help output before arguments common to all commands.
    

## OutputWrapper {doc}

    Wrapper around stdout/stderr
    

## BaseCommand {doc}

    The base class from which all management commands ultimately
    derive.

    Use this class if you want access to all of the mechanisms which
    parse the command-line arguments and work out what code to call in
    response; if you don't need to change any of that behavior,
    consider using one of the subclasses defined in this file.

    If you are interested in overriding/customizing various aspects of
    the command-parsing and -execution behavior, the normal flow works
    as follows:

    1. ``django-admin`` or ``manage.py`` loads the command class
       and calls its ``run_from_argv()`` method.

    2. The ``run_from_argv()`` method calls ``create_parser()`` to get
       an ``ArgumentParser`` for the arguments, parses them, performs
       any environment changes requested by options like
       ``pythonpath``, and then calls the ``execute()`` method,
       passing the parsed arguments.

    3. The ``execute()`` method attempts to carry out the command by
       calling the ``handle()`` method with the parsed arguments; any
       output produced by ``handle()`` will be printed to standard
       output and, if the command is intended to produce a block of
       SQL statements, will be wrapped in ``BEGIN`` and ``COMMIT``.

    4. If ``handle()`` or ``execute()`` raised any exception (e.g.
       ``CommandError``), ``run_from_argv()`` will  instead print an error
       message to ``stderr``.

    Thus, the ``handle()`` method is typically the starting point for
    subclasses; many built-in commands and command types either place
    all of their logic in ``handle()``, or perform some additional
    parsing work in ``handle()`` and then delegate from it to more
    specialized methods as needed.

    Several attributes affect behavior at various steps along the way:

    ``help``
        A short description of the command, which will be printed in
        help messages.

    ``output_transaction``
        A boolean indicating whether the command outputs SQL
        statements; if ``True``, the output will automatically be
        wrapped with ``BEGIN;`` and ``COMMIT;``. Default value is
        ``False``.

    ``requires_migrations_checks``
        A boolean; if ``True``, the command prints a warning if the set of
        migrations on disk don't match the migrations in the database.

    ``requires_system_checks``
        A list or tuple of tags, e.g. [Tags.staticfiles, Tags.models]. System
        checks registered in the chosen tags will be checked for errors prior
        to executing the command. The value '__all__' can be used to specify
        that all system checks should be performed. Default value is '__all__'.

        To validate an individual application's models
        rather than all applications' models, call
        ``self.check(app_configs)`` from ``handle()``, where ``app_configs``
        is the list of application's configuration provided by the
        app registry.

    ``stealth_options``
        A tuple of any options the command uses which aren't defined by the
        argument parser.
    

## BaseCommand.help {lead}
Metadata about this command.

## BaseCommand._called_from_command_line {lead}
Configuration shortcuts that alter various logic.

## BaseCommand.output_transaction {trail}
Whether to wrap the output in a "BEGIN; COMMIT;"

## BaseCommand.base_stealth_options {lead}
Arguments, common to all commands, which aren't defined by the argument
parser.

## BaseCommand.stealth_options {lead}
Command-specific options not defined by the argument parser.

## BaseCommand.get_version {doc}

        Return the Django version, which should be correct for all built-in
        Django commands. User-supplied commands can override this method to
        return their own version.
        

## BaseCommand.create_parser {doc}

        Create and return the ``ArgumentParser`` which will be used to
        parse the arguments to this command.
        

## BaseCommand.add_arguments {doc}

        Entry point for subclassed commands to add custom arguments.
        

## BaseCommand.add_base_argument {doc}

        Call the parser's add_argument() method, suppressing the help text
        according to BaseCommand.suppressed_base_arguments.
        

## BaseCommand.print_help {doc}

        Print the help message for this command, derived from
        ``self.usage()``.
        

## BaseCommand.run_from_argv {doc}

        Set up any environment changes requested (e.g., Python path
        and Django settings), then run this command. If the
        command raises a ``CommandError``, intercept it and print it sensibly
        to stderr. If the ``--traceback`` option is present or the raised
        ``Exception`` is not ``CommandError``, raise it.
        

## BaseCommand.run_from_argv#assign:args {lead}
Move positional args out of options to mimic legacy optparse

## BaseCommand.run_from_argv#try/except:CommandError/if:isinstance(e, SystemCheckError) {lead}
SystemCheckError takes care of its own formatting.

## BaseCommand.run_from_argv#try/finally/try/except:ImproperlyConfigured/pass {lead}
Ignore if connections aren't setup at this point (e.g. no
configured settings).

## BaseCommand.execute {doc}

        Try to execute this command, performing system checks if needed (as
        controlled by the ``requires_system_checks`` attribute, except if
        force-skipped).
        

## BaseCommand.check {doc}

        Use the system check framework to validate entire Django project.
        Raise CommandError for any serious message (error or critical errors).
        If there are only light messages (like warnings), print them to stderr
        and don't raise an exception.
        

## BaseCommand.check#assign:visible_issue_count {trail}
excludes silenced warnings

## BaseCommand.check_migrations {doc}

        Print a warning if the set of migrations on disk don't match the
        migrations in the database.
        

## BaseCommand.check_migrations#try/except:ImproperlyConfigured/return {lead}
No databases are configured (or the dummy one)

## BaseCommand.handle {doc}

        The actual logic of the command. Subclasses must implement
        this method.
        

## AppCommand {doc}

    A management command which takes one or more installed application labels
    as arguments, and does something with each of them.

    Rather than implementing ``handle()``, subclasses must implement
    ``handle_app_config()``, which will be called once for each application.
    

## AppCommand.handle_app_config {doc}

        Perform the command's actions for app_config, an AppConfig instance
        corresponding to an application label given on the command line.
        

## LabelCommand {doc}

    A management command which takes one or more arbitrary arguments
    (labels) on the command line, and does something with each of
    them.

    Rather than implementing ``handle()``, subclasses must implement
    ``handle_label()``, which will be called once for each label.

    If the arguments should be names of installed applications, use
    ``AppCommand`` instead.
    

## LabelCommand.handle_label {doc}

        Perform the command's actions for ``label``, which will be the
        string as given on the command line.
        
