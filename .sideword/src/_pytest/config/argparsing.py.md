---
style: plain
---

## Parser {doc}
Parser for command line arguments and ini-file values.

    :ivar extra_info: Dict of generic param -> value to display in case
        there's an error processing the command line arguments.
    

## Parser.getgroup {doc}
Get (or create) a named option Group.

        :name: Name of the option group.
        :description: Long description for --help output.
        :after: Name of another group, used for ordering --help output.

        The returned group object has an ``addoption`` method with the same
        signature as :func:`parser.addoption <pytest.Parser.addoption>` but
        will be shown in the respective group in the output of
        ``pytest. --help``.
        

## Parser.addoption {doc}
Register a command line option.

        :opts: Option names, can be short or long options.
        :attrs: Same attributes which the ``add_argument()`` function of the
           `argparse library <https://docs.python.org/library/argparse.html>`_
           accepts.

        After command line parsing, options are available on the pytest config
        object via ``config.option.NAME`` where ``NAME`` is usually set
        by passing a ``dest`` attribute, for example
        ``addoption("--long", dest="NAME", ...)``.
        

## Parser._getparser#assign:file_or_dir_arg.completer {lead}
bash like autocompletion for dirs (appending '/')
Type ignored because typeshed doesn't know about argcomplete.

## Parser.parse_known_args {doc}
Parse and return a namespace object with known arguments at this point.

## Parser.parse_known_and_unknown_args {doc}
Parse and return a namespace object with known arguments, and
        the remaining arguments unknown at this point.

## Parser.addini {doc}
Register an ini-file option.

        :name:
            Name of the ini-variable.
        :type:
            Type of the variable. Can be:

                * ``string``: a string
                * ``bool``: a boolean
                * ``args``: a list of strings, separated as in a shell
                * ``linelist``: a list of strings, separated by line breaks
                * ``paths``: a list of :class:`pathlib.Path`, separated as in a shell
                * ``pathlist``: a list of ``py.path``, separated as in a shell

            .. versionadded:: 7.0
                The ``paths`` variable type.

            Defaults to ``string`` if ``None`` or not passed.
        :default:
            Default value if no ini-file option exists but is queried.

        The value of ini-variables can be retrieved via a call to
        :py:func:`config.getini(name) <pytest.Config.getini>`.
        

## ArgumentError {doc}
Raised if an Argument instance is created with invalid or
    inconsistent arguments.

## Argument {doc}
Class that mimics the necessary behaviour of optparse.Option.

    It's currently a least effort implementation and ignoring choices
    and integer prefixes.

    https://docs.python.org/3/library/optparse.html#optparse-standard-option-types
    

## Argument.__init__ {doc}
Store params in private vars for use in add_argument.

## Argument.__init__#try~1/else/if:isinstance(typ, str) {lead}
This might raise a keyerror as well, don't want to catch that.

## Argument.__init__#try~1/else/if:isinstance(typ, str)/if:typ == "choice"/assign:attrs["type"] {lead}
argparse expects a type here take it from
the type of the first element

## Argument.type {lead}
Used in test_parseopt -> test_parse_defaultgetter.

## Argument.default {lead}
Attribute existence is tested in Config._processopt.

## Argument.__init__#if:dest/else/try/except:IndexError/assign:self.dest {trail}
Needed for the error repr.

## Argument.attrs#assign:attrs {lead}
Update any attributes set by processopt.

## Argument.attrs#if:self._attrs.get("help")/assign:self._attrs["help"] {lead}
a = a.replace('%prog', '%(prog)s')

## Argument._set_opt_strings {doc}
Directly from optparse.

        Might not be necessary as this is passed to argparse later on.
        

## OptionGroup {doc}
A group of options shown in its own section.

## OptionGroup.addoption {doc}
Add an option to this group.

        If a shortened version of a long option is specified, it will
        be suppressed in the help. ``addoption('--twowords', '--two-words')``
        results in help showing ``--two-words`` only, but ``--twowords`` gets
        accepted **and** the automatic destination is in ``args.twowords``.
        

## MyOptionParser.extra_info {lead}
extra_info is a dict of (param -> value) to display if there's
an usage error to provide more contextual information to the user.

## MyOptionParser.error {doc}
Transform argparse error message into UsageError.

## MyOptionParser.error#if:hasattr(self._parser, "_config_source_hint")/assign:msg {lead}
Type ignored because the attribute is set dynamically.

## MyOptionParser.parse_args {lead}
Type ignored because typeshed has a very complex type in the superclass.

## MyOptionParser.parse_args {doc}
Allow splitting of positional arguments.

## MyOptionParser._parse_optional {lead}
Backport of https://github.com/python/cpython/pull/14316 so we can
disable long --argument abbreviations without breaking short flags.

## DropShorterLongHelpFormatter {doc}
Shorten help for long options that differ only in extra hyphens.

    - Collapse **long** options that are the same except for extra hyphens.
    - Shortcut if there are only two options and one of them is a short one.
    - Cache result on the action object as this is called at least 2 times.
    

## DropShorterLongHelpFormatter.__init__#if:"width" not in kwargs {lead}
Use more accurate terminal width.

## DropShorterLongHelpFormatter._format_action_invocation#if:orgstr and orgstr[0] != "-" {trail}
only optional arguments

## DropShorterLongHelpFormatter._format_action_invocation#if:len(options) == 2 and (len(options[0]) == 2 or len(options[1]) == 2)/assign:action._formatted_action_invocation {lead}
a shortcut for '-h, --help' or '--abc', '-a'

## DropShorterLongHelpFormatter._format_action_invocation#for:option in options~2 {lead}
now short_long has been filled out to the longest with dashes
**and** we keep the right option ordering from add_argument

## DropShorterLongHelpFormatter._split_lines {doc}
Wrap lines after splitting on original newlines.

        This allows to have explicit line breaks in the help text.
        
