---
style: plain
---

## <module> {lead~1}
validate.py
A Validator object
Copyright (C) 2005-2014:
(name) : (email)
Michael Foord: fuzzyman AT voidspace DOT org DOT uk
Mark Andrews: mark AT la-la DOT com
Nicola Larosa: nico AT tekNico DOT net
Rob Dennis: rdennis AT gmail DOT com
Eli Courtwright: eli AT courtwright DOT org

## <module> {lead~2}
This software is licensed under the terms of the BSD license.
http://opensource.org/licenses/BSD-3-Clause

## __version__ {lead}
ConfigObj 5 - main repository for documentation and issue tracking:
https://github.com/DiffSK/configobj

## <module> {doc}

    The Validator object is used to check that supplied values
    conform to a specification.

    The value can be supplied as a string - e.g. from a config file.
    In this case the check will also *convert* the value to
    the required type. This allows you to add validation
    as a transparent layer to access data stored as strings.
    The validation checks that the data is correct *and*
    converts it to the expected type.

    Some standard checks are provided for basic data types.
    Additional checks are easy to write. They can be
    provided when the ``Validator`` is instantiated or
    added afterwards.

    The standard functions work with the following basic data types :

    * integers
    * floats
    * booleans
    * strings
    * ip_addr

    plus lists of these datatypes

    Adding additional checks is done through coding simple functions.

    The full set of standard checks are :

    * 'integer': matches integer values (including negative)
                 Takes optional 'min' and 'max' arguments : ::

                   integer()
                   integer(3, 9)  # any value from 3 to 9
                   integer(min=0) # any positive value
                   integer(max=9)

    * 'float': matches float values
               Has the same parameters as the integer check.

    * 'boolean': matches boolean values - ``True`` or ``False``
                 Acceptable string values for True are :
                   true, on, yes, 1
                 Acceptable string values for False are :
                   false, off, no, 0

                 Any other value raises an error.

    * 'ip_addr': matches an Internet Protocol address, v.4, represented
                 by a dotted-quad string, i.e. '1.2.3.4'.

    * 'string': matches any string.
                Takes optional keyword args 'min' and 'max'
                to specify min and max lengths of the string.

    * 'list': matches any list.
              Takes optional keyword args 'min', and 'max' to specify min and
              max sizes of the list. (Always returns a list.)

    * 'tuple': matches any tuple.
              Takes optional keyword args 'min', and 'max' to specify min and
              max sizes of the tuple. (Always returns a tuple.)

    * 'int_list': Matches a list of integers.
                  Takes the same arguments as list.

    * 'float_list': Matches a list of floats.
                    Takes the same arguments as list.

    * 'bool_list': Matches a list of boolean values.
                   Takes the same arguments as list.

    * 'ip_addr_list': Matches a list of IP addresses.
                     Takes the same arguments as list.

    * 'string_list': Matches a list of strings.
                     Takes the same arguments as list.

    * 'mixed_list': Matches a list with different types in
                    specific positions. List size must match
                    the number of arguments.

                    Each position can be one of :
                    'integer', 'float', 'ip_addr', 'string', 'boolean'

                    So to specify a list with two strings followed
                    by two integers, you write the check as : ::

                      mixed_list('string', 'string', 'integer', 'integer')

    * 'pass': This check matches everything ! It never fails
              and the value is unchanged.

              It is also the default if no check is specified.

    * 'option': This check matches any from a list of options.
                You specify this check with : ::

                  option('option 1', 'option 2', 'option 3')

    You can supply a default value (returned if no value is supplied)
    using the default keyword argument.

    You specify a list argument for default using a list constructor syntax in
    the check : ::

        checkname(arg1, arg2, default=list('val 1', 'val 2', 'val 3'))

    A badly formatted set of arguments will raise a ``VdtParamError``.


## <module>#if:sys.version_info < (3,) {lead}
TODO - #21 - six is part of the repo now, but we didn't switch over to it here
this could be replaced if six is used for compatibility, or there are no
more assertions about items being a string

## unicode {lead}
so tests that care about unicode on 2.x can specify unicode, and the same
tests when run on 3.x won't complain about a undefined name "unicode"
since all strings are unicode on 3.x we just want to pass it through
unchanged

## long {lead}
in python 3, all ints are equivalent to python 2 longs, and they'll
never show "L" in the repr

## _list_arg#arg:re.VERBOSE | re.DOTALL {trail}
two groups

## _list_members#arg:re.VERBOSE | re.DOTALL {trail}
one group

## <module>#try {lead}
Python pre 2.2.1 doesn't have bool

## bool {doc}
Simple boolean equivalent function. 

## dottedQuadToNum#import:socket {lead}
import here to avoid it when ip_addr values are not used

## numToDottedQuad#import:socket {lead}
import here to avoid it when ip_addr values are not used

## numToDottedQuad#if:num > long(4294967295) or num < 0 {lead}
no need to intercept here, 4294967295L is fine

## VdtMissingValue {doc}
No value was supplied to a check that needed one.

## VdtUnknownCheckError {doc}
An unknown check function was requested

## VdtParamError {doc}
An incorrect parameter was passed

## VdtTypeError {doc}
The value supplied was of the wrong type

## VdtValueError {doc}
The value supplied was of the correct type, but was not an allowed value.

## VdtValueTooSmallError {doc}
The value supplied was of the correct type, but was too small.

## VdtValueTooBigError {doc}
The value supplied was of the correct type, but was too big.

## VdtValueTooShortError {doc}
The value supplied was of the correct type, but was too short.

## VdtValueTooLongError {doc}
The value supplied was of the correct type, but was too long.

## Validator._func_re {lead}
this regex does the initial parsing of the checks

## Validator._key_arg {lead}
this regex takes apart keyword arguments

## Validator._list_arg {lead}
this regex finds keyword=list(....) type values

## Validator._list_members {lead}
this regex takes individual values out of lists - in one pass

## Validator._paramfinder {lead}
These regexes check a set of arguments for validity
and then pull the members out

## Validator.baseErrorClass {lead}
tekNico: for use by ConfigObj

## Validator.check#if:missing/if:default is None/raise:VdtMissingValue {lead}
no information needed here - to be handled by caller

## Validator._handle_none#if:value == 'None'/elif:value in ("'None'", '"None"')/assign:value {lead}
Special case a quoted None

## Validator._parse_with_caching#if:check in self._cache/assign:fun_args {lead}
We call list and dict below to work with *copies* of the data
rather than the original (which are mutable of course)

## Validator._parse_check#if:fun_match/if:arg_match is None/raise:VdtParamError {lead}
Bad syntax

## Validator._parse_check#if:fun_match/for:arg in self._paramfinder.findall(arg_string) {lead}
pull out args of group 2

## Validator._parse_check#if:fun_match/for:arg in self._paramfinder.findall(arg_string)/assign:arg {lead}
args may need whitespace removing (before removing quotes)

## Validator._parse_check#if:fun_match/for:arg in self._paramfinder.findall(arg_string)/if:keymatch/if:not val in ("'None'", '"None"')/assign:val {lead}
Special case a quoted None

## Validator._parse_check#if:fun_match/else/return {lead}
allows for function names without (args)

## Validator._parse_check#assign:default {lead}
Default must be deleted if the value is specified too,
otherwise the check function will get a spurious "default" keyword arg

## Validator._unquote {doc}
Unquote a value if necessary.

## Validator._list_handle {doc}
Take apart a ``keyword=list('val, 'val')`` type string.

## Validator.get_default_value {doc}

        Given a check, return the default value for the check
        (converted to the right type).

        If the check doesn't specify a default value then a
        ``KeyError`` will be raised.
        

## is_integer {lead}
built in checks
you can override these by setting the appropriate name
in Validator.functions
note: if the params are specified wrongly in your input string,
      you will also raise errors.

## is_integer#if:isinstance(value, string_type)/try {lead}
if it's a string - does it represent an integer ?

## is_float#if:not isinstance(value, float)/try {lead}
if it's a string - does it represent a float ?

## is_boolean#if:value == False {lead}
we do an equality test rather than an identity test
this ensures Python 2.2 compatibilty
and allows 0 and 1 to represent True and False

## <module>#if:__name__ == '__main__'/import:sys {lead}
run the code tests in doctest format
