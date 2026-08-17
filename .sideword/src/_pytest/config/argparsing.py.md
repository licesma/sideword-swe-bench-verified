---
style: plain
---

## Parser {doc}
 Parser for command line arguments and ini-file values.

    :ivar extra_info: dict of generic param -> value to display in case
        there's an error processing the command line arguments.
    

## Parser.getgroup {doc}
 get (or create) a named option Group.

        :name: name of the option group.
        :description: long description for --help output.
        :after: name of other group, used for ordering --help output.

        The returned group object has an ``addoption`` method with the same
        signature as :py:func:`parser.addoption
        <_pytest.config.Parser.addoption>` but will be shown in the
        respective group in the output of ``pytest. --help``.
        

## Parser.addoption {doc}
 register a command line option.

        :opts: option names, can be short or long options.
        :attrs: same attributes which the ``add_option()`` function of the
           `argparse library
           <http://docs.python.org/2/library/argparse.html>`_
           accepts.

        After command line parsing options are available on the pytest config
        object via ``config.option.NAME`` where ``NAME`` is usually set
        by passing a ``dest`` attribute, for example
        ``addoption("--long", dest="NAME", ...)``.
        

## Parser._getparser#assign:optparser.add_argument(FILE_OR_DIR, nargs="*").completer {lead}
bash like autocompletion for dirs (appending '/')

## Parser.parse_known_args {doc}
parses and returns a namespace object with known arguments at this
        point.
        

## Parser.parse_known_and_unknown_args {doc}
parses and returns a namespace object with known arguments, and
        the remaining arguments unknown at this point.
        

## Parser.addini {doc}
 register an ini-file option.

        :name: name of the ini-variable
        :type: type of the variable, can be ``pathlist``, ``args``, ``linelist``
               or ``bool``.
        :default: default value if no ini-file option exists but is queried.

        The value of ini-variables can be retrieved via a call to
        :py:func:`config.getini(name) <_pytest.config.Config.getini>`.
        

## ArgumentError {doc}

    Raised if an Argument instance is created with invalid or
    inconsistent arguments.
    

## Argument {doc}
class that mimics the necessary behaviour of optparse.Option

    it's currently a least effort implementation
    and ignoring choices and integer prefixes
    https://docs.python.org/3/library/optparse.html#optparse-standard-option-types
    

## Argument.__init__ {doc}
store parms in private vars for use in add_argument

## Argument.__init__#try~1/else/if:isinstance(typ, six.string_types) {lead}
this might raise a keyerror as well, don't want to catch that

## Argument.__init__#try~1/else/if:isinstance(typ, six.string_types)/if:typ == "choice"/assign:attrs["type"] {lead}
argparse expects a type here take it from
the type of the first element

## Argument.type {lead}
used in test_parseopt -> test_parse_defaultgetter

## Argument.default {lead}
attribute existence is tested in Config._processopt

## Argument.attrs#assign:attrs {lead}
update any attributes set by processopt

## Argument.attrs#if:self._attrs.get("help")/assign:self._attrs["help"] {lead}
a = a.replace('%prog', '%(prog)s')

## Argument._set_opt_strings {doc}
directly from optparse

        might not be necessary as this is passed to argparse later on

## OptionGroup.addoption {doc}
 add an option to this group.

        if a shortened version of a long option is specified it will
        be suppressed in the help. addoption('--twowords', '--two-words')
        results in help showing '--two-words' only, but --twowords gets
        accepted **and** the automatic destination is in args.twowords
        

## MyOptionParser.extra_info {lead}
extra_info is a dict of (param -> value) to display if there's
an usage error to provide more contextual information to the user

## MyOptionParser.error {doc}
Transform argparse error message into UsageError.

## MyOptionParser.parse_args {doc}
allow splitting of positional arguments

## DropShorterLongHelpFormatter {doc}
shorten help for long options that differ only in extra hyphens

    - collapse **long** options that are the same except for extra hyphens
    - special action attribute map_long_option allows surpressing additional
      long options
    - shortcut if there are only two options and one of them is a short one
    - cache result on action object as this is called at least 2 times
    

## DropShorterLongHelpFormatter._format_action_invocation#if:orgstr and orgstr[0] != "-" {trail}
only optional arguments

## DropShorterLongHelpFormatter._format_action_invocation#if:len(options) == 2 and (len(options[0]) == 2 or len(options[1]) == 2)/assign:action._formatted_action_invocation {lead}
a shortcut for '-h, --help' or '--abc', '-a'

## DropShorterLongHelpFormatter._format_action_invocation#for:option in options~2 {lead}
now short_long has been filled out to the longest with dashes
**and** we keep the right option ordering from add_argument
