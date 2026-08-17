---
style: numpy
---

## <module> {doc}

Extract reference documentation from the NumPy source tree.


## Reader {doc}

    A line-based string reader.
    

## Reader.__init__ {doc}

        Parameters
        ----------
        data : str
           String with lines separated by '\n'.

        

## Reader.__init__#if:isinstance(data, list)/else/assign:self._str/arg:'\n' {trail}
store string as list of lines

## Reader._l {trail}
current line nr

## NumpyDocString._is_at_section#assign:l1 {trail}
e.g. Parameters

## NumpyDocString._is_at_section#assign:l2/arg:1 {trail}
---------- or ==========

## NumpyDocString._read_to_next_section#while:not self._is_at_section() and not self._doc.eof()/if:not self._doc.peek(-1).strip() {trail}
previous line was empty

## NumpyDocString._read_sections#while:not self._doc.eof()/if:name.startswith('..') {trail}
index section

## NumpyDocString._parse_see_also {doc}

        func_name : Descriptive text
            continued text
        another_func_name : Descriptive text
        func_name1, func_name2, :meth:`func_name`, func_name3

        

## NumpyDocString._parse_see_also.parse_item_name {doc}
Match ':role:`name`' or 'name'

## NumpyDocString._parse_index {doc}

        .. index: default
           :refguide: something, else, and more

        

## NumpyDocString._parse_summary {doc}
Grab signature (if given) and summary

## NumpyDocString._parse_summary#while:True {lead}
If several signatures present, take the last one

## NumpyDocString._parse#if:has_returns and has_yields {lead}
We could do more tests, but we are not. Arbitrarily.

## NumpyDocString._str_header {lead}
string conversion routines

## dedent_lines {doc}
Deindent a list of lines maximally

## FunctionDoc._role {trail}
e.g. "func" or "meth"

## FunctionDoc.__init__#if:not self['Signature'] and func is not None/try/if:sys.version_info[0] >= 3 {lead}
try to read signature

## ClassDoc.__init__#if:config.get('show_class_members', True)/for:field, items in [('Methods', self.methods), ('Attributes', self.properties)]/if:not self[field]/for:name in sorted(items)/try/except:AttributeError/pass {trail}
method doesn't exist

## inspect_getmembers {lead}
This function was taken verbatim from Python 2.7 inspect.getmembers() from
the standard library. The difference from Python < 2.7 is that there is the
try/except AttributeError clause added, which catches exceptions like this
one: https://gist.github.com/1471949

## inspect_getmembers {doc}

    Return all members of an object as (name, value) pairs sorted by name.
    Optionally, only return members that satisfy a given predicate.
    

## inspect_getmembers._is_show_member#if:self.show_inherited_members/return {trail}
show all class members

## inspect_getmembers._is_show_member#if:name not in self._cls.__dict__/return {trail}
class member is inherited, we do not show it
