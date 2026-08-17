---
style: numpy
---

## <module> {doc}
Extract reference documentation from the NumPy source tree.

Copyright (C) 2008 Stefan van der Walt <stefan@mentat.za.net>, Pauli Virtanen <pav@iki.fi>

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

 1. Redistributions of source code must retain the above copyright
    notice, this list of conditions and the following disclaimer.
 2. Redistributions in binary form must reproduce the above copyright
    notice, this list of conditions and the following disclaimer in
    the documentation and/or other materials provided with the
    distribution.

THIS SOFTWARE IS PROVIDED BY THE AUTHOR ``AS IS'' AND ANY EXPRESS OR
IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY DIRECT,
INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT,
STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING
IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
POSSIBILITY OF SUCH DAMAGE.



## strip_blank_lines {doc}
Remove leading and trailing blank lines from a list of lines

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

## NumpyDocString {doc}
Parses a numpydoc string to an abstract representation

    Instances define a mapping from section title to structured data.

    

## NumpyDocString._is_at_section#assign:l1 {trail}
e.g. Parameters

## NumpyDocString._is_at_section#assign:l2/arg:1 {trail}
---------- or ==========

## NumpyDocString._read_to_next_section#while:not self._is_at_section() and not self._doc.eof()/if:not self._doc.peek(-1).strip() {trail}
previous line was empty

## NumpyDocString._read_sections#while:not self._doc.eof()/if:name.startswith('..') {trail}
index section

## NumpyDocString._role {lead~1}
See also supports the following formats.

<FUNCNAME>
<FUNCNAME> SPACE* COLON SPACE+ <DESC> SPACE*
<FUNCNAME> ( COMMA SPACE+ <FUNCNAME>)+ (COMMA | PERIOD)? SPACE*
<FUNCNAME> ( COMMA SPACE+ <FUNCNAME>)* SPACE* COLON SPACE+ <DESC> SPACE*

## NumpyDocString._role {lead~2}
<FUNCNAME> is one of
  <PLAIN_FUNCNAME>
  COLON <ROLE> COLON BACKTICK <PLAIN_FUNCNAME> BACKTICK
where
  <PLAIN_FUNCNAME> is a legal function name, and
  <ROLE> is any nonempty sequence of word characters.
Examples: func_f1  :meth:`func_h1` :obj:`~baz.obj_r` :class:`class_j`
<DESC> is a string describing the function.

## NumpyDocString._line_rgx#arg:r"^\s*" + r"(?P<allfuncs>" + _funcname + r"(?P<morefuncs>([,]\s+" + _funcnamenext + r")*)" + r")" + r"(?P<trailing>[,\.])?" + _description {lead~1}
group for all function names

## NumpyDocString._line_rgx#arg:r"^\s*" + r"(?P<allfuncs>" + _funcname + r"(?P<morefuncs>([,]\s+" + _funcnamenext + r")*)" + r")" + r"(?P<trailing>[,\.])?" + _description {lead~2}
end of "allfuncs"

## NumpyDocString._line_rgx#arg:r"^\s*" + r"(?P<allfuncs>" + _funcname + r"(?P<morefuncs>([,]\s+" + _funcnamenext + r")*)" + r")" + r"(?P<trailing>[,\.])?" + _description {lead~3}
Some function lists have a trailing comma (or period)  '\s*'

## NumpyDocString.empty_description {lead}
Empty <DESC> elements are replaced with '..'

## NumpyDocString._parse_see_also {doc}

        func_name : Descriptive text
            continued text
        another_func_name : Descriptive text
        func_name1, func_name2, :meth:`func_name`, func_name3

        

## NumpyDocString._parse_see_also.parse_item_name {doc}
Match ':role:`name`' or 'name'.

## NumpyDocString._parse_index {doc}

        .. index: default
           :refguide: something, else, and more

        

## NumpyDocString._parse_summary {doc}
Grab signature (if given) and summary

## NumpyDocString._parse_summary#while:True {lead}
If several signatures present, take the last one

## NumpyDocString._parse#if:has_returns and has_yields {lead}
We could do more tests, but we are not. Arbitrarily.

## NumpyDocString._error_location#if:hasattr(self, '_obj')/try {lead}
we know where the docs came from:

## NumpyDocString._str_header {lead}
string conversion routines

## dedent_lines {doc}
Deindent a list of lines maximally

## FunctionDoc._role {trail}
e.g. "func" or "meth"

## FunctionDoc.__init__#if:not self['Signature'] and func is not None/try/try/except:(AttributeError, ValueError)/if:sys.version_info[0] >= 3 {lead}
try to read signature, backward compat for older Python

## ClassDoc.__init__#if:config.get('show_class_members', True) and _exclude is not ALL/for:field, items in [('Methods', self.methods), ('Attributes', self.properties)]/if:not self[field]/for:name in sorted(items)/try/except:AttributeError/pass {trail}
method doesn't exist

## ClassDoc._is_show_member#if:self.show_inherited_members/return {trail}
show all class members

## ClassDoc._is_show_member#if:name not in self._cls.__dict__/return {trail}
class member is inherited, we do not show it
