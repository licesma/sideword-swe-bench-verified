---
style: plain
---

## <module> {lead~1}
configobj.py
A config file reader/writer that supports nested sections in config files.
Copyright (C) 2005-2014:
(name) : (email)
Michael Foord: fuzzyman AT voidspace DOT org DOT uk
Nicola Larosa: nico AT tekNico DOT net
Rob Dennis: rdennis AT gmail DOT com
Eli Courtwright: eli AT courtwright DOT org

## <module> {lead~2}
This software is licensed under the terms of the BSD license.
http://opensource.org/licenses/BSD-3-Clause

## <module>#import:os {lead}
ConfigObj 5 - main repository for documentation and issue tracking:
https://github.com/DiffSK/configobj

## compiler {lead}
imported lazily to avoid startup performance hit if it isn't used

## BOMS {lead}
A dictionary mapping BOM to
the encoding to decode with, and what to set the
encoding attribute to.

## BOM_LIST {lead}
All legal variants of the BOM codecs.
TODO: the list of aliases is not meant to be exhaustive, is there a
  better way ?

## BOM_SET {lead}
Map of encodings to the BOM to write.

## squot {lead}
Quote strings used for writing values

## MISSING {lead}
Sentinel for use in getattr calls to replace hasattr

## OPTION_DEFAULTS#key:indent_type {lead}
option may be set to one of ('', ' ', '\t')

## getObj {lead}
this could be replaced if six is used for compatibility, or there are no
more assertions about items being a string

## Builder.build_Name#raise:UnknownType {lead}
An undefined Name

## unrepr#import:ast {lead}
this is supposed to be safe

## ConfigObjError {doc}

    This is the base class for all errors that ConfigObj raises.
    It is a subclass of SyntaxError.
    

## NestingError {doc}

    This error indicates a level of nesting that doesn't match.
    

## ParseError {doc}

    This error indicates that a line is badly written.
    It is neither a valid ``key = value`` line,
    nor a valid section marker line.
    

## ReloadError {doc}

    A 'reload' operation failed.
    This exception is a subclass of ``IOError``.
    

## DuplicateError {doc}

    The keyword or section specified already exists.
    

## ConfigspecError {doc}

    An error occured whilst parsing a configspec.
    

## InterpolationError {doc}
Base class for the two interpolation errors.

## InterpolationLoopError {doc}
Maximum interpolation depth exceeded in string interpolation.

## RepeatSectionError {doc}

    This error indicates additional sections in a section with a
    ``__many__`` (repeated) section.
    

## MissingInterpolationOption {doc}
A value specified for interpolation was missing.

## UnreprError {doc}
An error parsing in unrepr mode.

## InterpolationEngine {doc}

    A helper class to help perform string interpolation.

    This class is an abstract base class; its descendants perform
    the actual work.
    

## InterpolationEngine._KEYCRE {lead}
compiled regexp to use in self.interpolate()

## InterpolationEngine.section {lead}
the Section instance that "owns" this engine

## InterpolationEngine.interpolate#if:not self._cookie in value {lead}
short-cut

## InterpolationEngine.interpolate.recursive_interpolate {doc}
The function that does the actual work.

            ``value``: the string we're trying to interpolate.
            ``section``: the section in which that string was found
            ``backtrail``: a dict to keep track of where we've been,
            to detect and prevent infinite recursion loops

            This is similar to a depth-first-search algorithm.
            

## InterpolationEngine.interpolate.recursive_interpolate#if:(key, section.name) in backtrail {lead}
Have we been here already?

## InterpolationEngine.interpolate.recursive_interpolate#if:(key, section.name) in backtrail/raise:InterpolationLoopError {lead}
Yes - infinite loop detected

## InterpolationEngine.interpolate.recursive_interpolate#assign:backtrail[(key, section.name)] {lead}
Place a marker on our backtrail so we won't come back here again

## InterpolationEngine.interpolate.recursive_interpolate#assign:match {lead}
Now start the actual work

## InterpolationEngine.interpolate.recursive_interpolate#while:match/assign:k, v, s {lead}
The actual parsing of the match is implementation-dependent,
so delegate to our helper function

## InterpolationEngine.interpolate.recursive_interpolate#while:match/if:k is None/assign:replacement {lead}
That's the signal that no further interpolation is needed

## InterpolationEngine.interpolate.recursive_interpolate#while:match/if:k is None/else/assign:replacement {lead}
Further interpolation may be needed to obtain final value

## InterpolationEngine.interpolate.recursive_interpolate#while:match/assign:start, end {lead}
Replace the matched string with its final value

## InterpolationEngine.interpolate.recursive_interpolate#while:match/assign:match {lead}
Pick up the next interpolation key, if any, for next time
through the while loop

## InterpolationEngine.interpolate.recursive_interpolate#del:backtrail[(key, section.name)] {lead}
Now safe to come back here again; remove marker from backtrail

## InterpolationEngine.interpolate#assign:value {lead}
Back in interpolate(), all we have to do is kick off the recursive
function with appropriate starting values

## InterpolationEngine._fetch {doc}
Helper function to fetch values from owning section.

        Returns a 2-tuple: the value, and the section where it was found.
        

## InterpolationEngine._fetch#assign:save_interp {lead}
switch off interpolation before we try and fetch anything !

## InterpolationEngine._fetch#assign:current_section {lead}
Start at section that "owns" this InterpolationEngine

## InterpolationEngine._fetch#while:True/assign:val~1 {lead}
try the current section first

## InterpolationEngine._fetch#while:True/assign:val~2 {lead}
try "DEFAULT" next

## InterpolationEngine._fetch#while:True/if:current_section.parent is current_section {lead}
move up to parent and try again
top-level's parent is itself

## InterpolationEngine._fetch#while:True/if:current_section.parent is current_section/break {lead}
reached top level, time to give up

## InterpolationEngine._fetch#assign:self.section.main.interpolation~2 {lead}
restore interpolation to previous value before returning

## InterpolationEngine._parse_match {doc}
Implementation-dependent helper function.

        Will be passed a match object corresponding to the interpolation
        key we just found (e.g., "%(foo)s" or "$foo"). Should look up that
        key in the appropriate config file section (using the ``_fetch()``
        helper function) and return a 3-tuple: (key, value, section)

        ``key`` is the name of the key we're looking for
        ``value`` is the value found for that key
        ``section`` is a reference to the section where it was found

        ``key`` and ``section`` should be None if no further
        interpolation should be performed on the resulting value
        (e.g., if we interpolated "$$" and returned "$").
        

## ConfigParserInterpolation {doc}
Behaves like ConfigParser.

## TemplateInterpolation {doc}
Behaves like string.Template.

## TemplateInterpolation._parse_match#assign:key {lead}
Valid name (in or out of braces): fetch value from section

## TemplateInterpolation._parse_match#if:match.group('escaped') is not None {lead}
Escaped delimiter (e.g., $$): return single delimiter

## TemplateInterpolation._parse_match#if:match.group('escaped') is not None/return {lead}
Return None for key and section to indicate it's time to stop

## TemplateInterpolation._parse_match#return {lead}
Anything else: ignore completely, just return it unchanged

## __newobj__#return {lead}
Hack for pickle

## Section {doc}

    A dictionary-like object that represents a section in a config file.

    It does string interpolation if the 'interpolation' attribute
    of the 'main' object is set to True.

    Interpolation is tried first from this object, then from the 'DEFAULT'
    section of this object, next from the parent and its 'DEFAULT' section,
    and so on until the main object is reached.

    A Section will behave like an ordered dictionary - following the
    order of the ``scalars`` and ``sections`` attributes.
    You can use this to change the order of members.

    Iteration follows the order: scalars, then sections.
    

## Section.__init__ {doc}

        * parent is the section above
        * depth is the depth level of this section
        * main is the main ConfigObj
        * indict is a dictionary to initialise the section with
        

## Section.parent {lead}
used for nesting level *and* interpolation

## Section.main {lead}
used for the interpolation attribute

## Section.depth {lead}
level of nesting depth of this Section

## Section.name {lead}
purely for information

## Section.__init__#call:self._initialise {lead}


## Section.__init__#for:entry, value in indict.items() {lead}
we do this explicitly so that __setitem__ is used properly
(rather than just passing to ``dict.__init__``)

## Section.scalars {lead}
the sequence of scalar values in this Section

## Section.sections {lead}
the sequence of sections in this Section

## Section.comments {lead}
for comments :-)

## Section.configspec {lead}
the configspec

## Section.defaults {lead}
for defaults

## Section._interpolate#try/assign:engine {lead}
do we already have an interpolation engine?

## Section._interpolate#try/except:AttributeError/assign:name~1 {lead}
not yet: first time running _interpolate(), so pick the engine

## Section._interpolate#try/except:AttributeError/if:name == True {trail}
note that "if name:" would be incorrect here

## Section._interpolate#try/except:AttributeError/if:name == True/assign:name {lead}
backwards-compatibility: interpolation=True means use default

## Section._interpolate#try/except:AttributeError/assign:name~2 {trail}
so that "Template", "template", etc. all work

## Section._interpolate#try/except:AttributeError/if:class_ is None/assign:self.main.interpolation {lead}
invalid value for self.main.interpolation

## Section._interpolate#try/except:AttributeError/if:class_ is None/else/assign:engine {lead}
save reference to engine so we don't have to do this again

## Section._interpolate#return {lead}
let the engine do the actual work

## Section.__getitem__ {doc}
Fetch the item and do string interpolation.

## Section.__setitem__ {doc}

        Correctly set a value.

        Making dictionary values Section instances.
        (We have to special case 'Section' instances - which are also dicts)

        Keys must be strings.
        Values need only be strings (or lists of strings) if
        ``main.stringify`` is set.

        ``unrepr`` must be set when setting a value to a dictionary, without
        creating a new sub-section.
        

## Section.__setitem__#if:key not in self.comments {lead}
add the comment

## Section.__setitem__#if:key in self.defaults {lead}
remove the entry from defaults

## Section.__setitem__#if:isinstance(value, Section) {lead}


## Section.__setitem__#if:isinstance(value, Section)/elif:isinstance(value, collections.Mapping) and not unrepr/if:key not in self {lead}
First create the new depth level,
then create the section

## Section.__delitem__ {doc}
Remove items from the sequence when deleting.

## Section.get {doc}
A version of ``get`` that doesn't bypass string interpolation.

## Section.update {doc}

        A version of update that uses our ``__setitem__``.
        

## Section.pop {doc}

        'D.pop(k[,d]) -> v, remove specified key and return the corresponding value.
        If key is not found, d is returned if given, otherwise KeyError is raised'
        

## Section.popitem {doc}
Pops the first (key,val)

## Section.clear {doc}

        A version of clear that also affects scalars/sections
        Also clears comments and configspec.

        Leaves other attributes alone :
            depth/main/parent are not affected
        

## Section.setdefault {doc}
A version of setdefault that sets sequence if appropriate.

## Section.items {doc}
D.items() -> list of D's (key, value) pairs, as 2-tuples

## Section.keys {doc}
D.keys() -> list of D's keys

## Section.values {doc}
D.values() -> list of D's values

## Section.iteritems {doc}
D.iteritems() -> an iterator over the (key, value) items of D

## Section.iterkeys {doc}
D.iterkeys() -> an iterator over the keys of D

## Section.itervalues {doc}
D.itervalues() -> an iterator over the values of D

## Section.__repr__ {doc}
x.__repr__() <==> repr(x)

## Section.dict {lead}
Extra methods - not in a normal dictionary

## Section.dict#for:entry in self/if:isinstance(this_entry, Section)/elif:isinstance(this_entry, list)/assign:this_entry {lead}
create a copy rather than a reference

## Section.dict#for:entry in self/if:isinstance(this_entry, Section)/elif:isinstance(this_entry, tuple)/assign:this_entry {lead}
create a copy rather than a reference

## Section.rename {doc}

        Change a keyname to another, without changing position in sequence.

        Implemented so that transformations can be made on keys,
        as well as on values. (used by encode and decode)

        Also renames comments.
        

## Section.rename#assign:val {lead}


## Section.walk#for:i in range(len(self.scalars)) {lead}
scalars first

## Section.walk#for:i in range(len(self.scalars))/try/assign:entry {lead}
bound again in case name has changed

## Section.walk#for:i in range(len(self.sections)) {lead}
then sections

## Section.walk#for:i in range(len(self.sections))/if:call_on_sections/assign:entry {lead}
bound again in case name has changed

## Section.walk#for:i in range(len(self.sections))/assign:out[entry] {lead}
previous result is discarded

## Section.as_bool#if:val == True/else/try/if:not isinstance(val, str)/raise:KeyError {lead}
TODO: Why do we raise a KeyError here?

## Section.restore_default {doc}

        Restore (and return) default value for the specified key.

        This method will only work for a ConfigObj that was created
        with a configspec and has been validated.

        If there is no default value for this key, ``KeyError`` is raised.
        

## Section.restore_defaults {doc}

        Recursively restore default values to all members
        that have them.

        This method will only work for a ConfigObj that was created
        with a configspec and has been validated.

        It doesn't delete or modify entries without default values.
        

## ConfigObj {doc}
An object to read, create, and write config files.

## ConfigObj._valueexp {lead}
this regexp pulls list values out as a single string
or single values and comments
FIXME: this regex adds a '' to the end of comma terminated lists
  workaround in ``_handle_value``

## ConfigObj._listvalueexp {lead}
use findall to get the members of a list value

## ConfigObj._nolistvalue {lead}
this regexp is used for the value
when lists are switched off

## ConfigObj._single_line_single {lead}
regexes for finding triple quoted values on one line

## ConfigObj._bools {lead}
Used by the ``istrue`` Section method

## ConfigObj.__init__ {doc}

        Parse a config file or create a config file object.

        ``ConfigObj(infile=None, configspec=None, encoding=None,
                    interpolation=True, raise_errors=False, list_values=True,
                    create_empty=False, file_error=False, stringify=True,
                    indent_type=None, default_encoding=None, unrepr=False,
                    write_empty_values=False, _inspec=False)``
        

## ConfigObj.__init__#call:Section.__init__ {lead}
init the superclass

## ConfigObj.__init__#if:options is None/else/for:entry in options {lead}
TODO: check the values too.

## ConfigObj.__init__#if:_inspec {lead}
XXXX this ignores an explicit list_values = True in combination
with _inspec. The user should *never* do that anyway, but still...

## ConfigObj._load#if:isinstance(infile, str)/if:os.path.isfile(infile)/elif:self.file_error/raise:IOError {lead}
raise an error if the file doesn't exist

## ConfigObj._load#if:isinstance(infile, str)/if:os.path.isfile(infile)/else/if:self.create_empty {lead}
file doesn't already exist

## ConfigObj._load#if:isinstance(infile, str)/if:os.path.isfile(infile)/else/if:self.create_empty/with:open(infile, 'w') {lead}
this is a good test that the filename specified
isn't impossible - like on a non-existent device

## ConfigObj._load#if:isinstance(infile, str)/elif:isinstance(infile, dict)/if:isinstance(infile, ConfigObj) {lead}
initialise self
the Section class handles creating subsections

## ConfigObj._load.set_section {lead}
get a copy of our ConfigObj

## ConfigObj._load#if:isinstance(infile, str)/elif:getattr(infile, 'read', MISSING) is not MISSING/assign:content {lead}
This supports file like objects

## ConfigObj._load#if:isinstance(infile, str)/elif:getattr(infile, 'read', MISSING) is not MISSING/assign:content {post}
needs splitting into lines - but needs doing *after* decoding
in case it's not an 8 bit encoding

## ConfigObj._load#if:content/assign:content {lead}
don't do it for the empty ConfigObj

## ConfigObj._load#if:content/for:line in content {lead}
infile is now *always* a list

Set the newlines attribute (first line ending it finds)
and strip trailing '\n' or '\r' from lines

## ConfigObj._load#if:self._errors {lead}
if we had any errors, now is the time to raise them

## ConfigObj._load#if:self._errors/assign:error.errors {lead}
set the errors attribute; it's a list of tuples:
(error_type, message, line_number)

## ConfigObj._load#if:self._errors/assign:error.config {lead}
set the config attribute

## ConfigObj._load#del:self._errors {lead}
delete private attributes

## ConfigObj._initialise#assign:self.filename {lead}
initialise a few variables

## ConfigObj._initialise#call:Section._initialise {lead}
Clear section attributes as well

## ConfigObj._handle_bom {doc}

        Handle any BOM, and decode if necessary.

        If an encoding is specified, that *must* be used - but the BOM should
        still be removed (and the BOM attribute set).

        (If the encoding is wrongly specified, then a BOM for an alternative
        encoding won't be discovered or removed.)

        If an encoding is not specified, UTF8 or UTF16 BOM will be detected and
        removed. The BOM attribute will be set. UTF16 will be decoded to
        unicode.

        NOTE: This method must not be called with an empty ``infile``.

        Specifying the *wrong* encoding is likely to cause a
        ``UnicodeDecodeError``.

        ``infile`` must always be returned as a list of lines, but may be
        passed in as a single string.
        

## ConfigObj._handle_bom#if:(self.encoding is not None) and (self.encoding.lower() not in BOM_LIST)/return {lead}
No need to check for a BOM
the encoding specified doesn't have one
just decode

## ConfigObj._handle_bom#if:isinstance(line, str)/return {lead}
it's already decoded and there's no need to do anything
else, just use the _decode utility method to handle
listifying appropriately

## ConfigObj._handle_bom#if:self.encoding is not None/assign:enc {lead}
encoding explicitly supplied
And it could have an associated BOM
TODO: if encoding is just UTF16 - we ought to check for both
TODO: big endian and little endian versions.

## ConfigObj._handle_bom#if:self.encoding is not None/if:enc == 'utf_16'/for:BOM, (encoding, final_encoding) in list(BOMS.items()) {lead}
For UTF16 we try big endian and little endian

## ConfigObj._handle_bom#if:self.encoding is not None/if:enc == 'utf_16'/for:BOM, (encoding, final_encoding) in list(BOMS.items())/if:not final_encoding/continue {lead}
skip UTF8

## ConfigObj._handle_bom#if:self.encoding is not None/if:enc == 'utf_16'/for:BOM, (encoding, final_encoding) in list(BOMS.items())/if:infile.startswith(BOM)/return {lead}
\## BOM discovered
\#self.BOM = True
Don't need to remove BOM

## ConfigObj._handle_bom#if:self.encoding is not None/if:enc == 'utf_16'/return {lead}
If we get this far, will *probably* raise a DecodeError
As it doesn't appear to start with a BOM

## ConfigObj._handle_bom#if:self.encoding is not None/assign:BOM {lead}
Must be UTF8

## ConfigObj._handle_bom#if:self.encoding is not None/if:isinstance(infile, (list, tuple)) {lead}
BOM removed

## ConfigObj._handle_bom#for:BOM, (encoding, final_encoding) in list(BOMS.items()) {lead}
No encoding specified - so we need to check for UTF8/UTF16

## ConfigObj._handle_bom#for:BOM, (encoding, final_encoding) in list(BOMS.items())/if:not isinstance(line, bytes) or not line.startswith(BOM)/continue {lead}
didn't specify a BOM, or it's not a bytestring

## ConfigObj._handle_bom#for:BOM, (encoding, final_encoding) in list(BOMS.items())/if:not isinstance(line, bytes) or not line.startswith(BOM)/else/assign:self.encoding {lead}
BOM discovered

## ConfigObj._handle_bom#for:BOM, (encoding, final_encoding) in list(BOMS.items())/if:not isinstance(line, bytes) or not line.startswith(BOM)/else/if:not final_encoding/assign:newline {lead}
UTF8
remove BOM

## ConfigObj._handle_bom#for:BOM, (encoding, final_encoding) in list(BOMS.items())/if:not isinstance(line, bytes) or not line.startswith(BOM)/else/if:not final_encoding/if:isinstance(infile, str) {lead}
UTF-8

## ConfigObj._handle_bom#for:BOM, (encoding, final_encoding) in list(BOMS.items())/if:not isinstance(line, bytes) or not line.startswith(BOM)/else/return {lead}
UTF16 - have to decode

## ConfigObj._handle_bom#if:isinstance(infile, bytes) {lead}
No BOM discovered and no encoding specified, default to UTF-8

## ConfigObj._a_to_u {doc}
Decode ASCII strings to unicode if a self.encoding is specified.

## ConfigObj._decode {doc}

        Decode infile to unicode. Using the specified encoding.

        if is a string, it also needs converting to a list.
        

## ConfigObj._decode#if:isinstance(infile, bytes)/if:encoding {lead}
NOTE: Could raise a ``UnicodeDecodeError``

## ConfigObj._decode#if:encoding/for:i, line in enumerate(infile)/if:isinstance(line, bytes)/assign:infile[i] {lead}
NOTE: The isinstance test here handles mixed lists of unicode/string
NOTE: But the decode will break on any non-string values
NOTE: Or could raise a ``UnicodeDecodeError``

## ConfigObj._decode_element {doc}
Decode element to unicode if necessary.

## ConfigObj._str {lead}
TODO: this may need to be modified

## ConfigObj._str {doc}

        Used by ``stringify`` within validate, to turn non-string values
        into strings.
        

## ConfigObj._str#if:not isinstance(value, str)/return {lead}
intentially 'str' because it's just whatever the "normal"
string type is for the python version we're dealing with

## ConfigObj._parse {doc}
Actually parse the config file.

## ConfigObj._parse#while:cur_index < maxline/if:not sline or sline.startswith('#') {lead}
do we have anything on the line ?

## ConfigObj._parse#while:cur_index < maxline/if:not done_start/assign:self.initial_comment {lead}
preserve initial comment

## ConfigObj._parse#while:cur_index < maxline/assign:mat~1 {lead}
first we check if it's a section marker

## ConfigObj._parse#while:cur_index < maxline/if:mat is not None/assign:(indent, sect_open, sect_name, sect_close, comment) {lead}
is a section line

## ConfigObj._parse#while:cur_index < maxline/if:mat is not None/if:cur_depth < this_section.depth/try {lead}
the new section is dropping back to a previous level

## ConfigObj._parse#while:cur_index < maxline/if:mat is not None/if:cur_depth < this_section.depth/elif:cur_depth == this_section.depth/assign:parent {lead}
the new section is a sibling of the current section

## ConfigObj._parse#while:cur_index < maxline/if:mat is not None/if:cur_depth < this_section.depth/elif:cur_depth == this_section.depth + 1/assign:parent {lead}
the new section is a child the current section

## ConfigObj._parse#while:cur_index < maxline/if:mat is not None/assign:this_section {lead}
create the new section

## ConfigObj._parse#while:cur_index < maxline/assign:mat~2 {lead}

it's not a section marker,
so it should be a valid ``key = value`` line

## ConfigObj._parse#while:cur_index < maxline/if:mat is None/else/assign:(indent, key, value) {lead}
is a keyword value
value will include any inline comment

## ConfigObj._parse#while:cur_index < maxline/if:mat is None/else/if:value[:3] in ['"""', "'''"] {lead}
check for a multiline value

## ConfigObj._parse#while:cur_index < maxline/if:mat is None/else/if:value[:3] in ['"""', "'''"]/else/if:self.unrepr/else/try {lead}
extract comment and lists

## ConfigObj._parse#while:cur_index < maxline/if:mat is None/else/assign:key {lead}


## ConfigObj._parse#while:cur_index < maxline/if:mat is None/else/call:this_section.__setitem__ {lead}
add the key.
we set unrepr because if we have got this far we will never
be creating a new section

## ConfigObj._parse#if:self.indent_type is None {lead}


## ConfigObj._parse#if:self.indent_type is None/assign:self.indent_type {lead}
no indentation used, set the type accordingly

## ConfigObj._parse#if:not self and not self.initial_comment {lead}
preserve the final comment

## ConfigObj._match_depth {doc}

        Given a section and a depth level, walk back through the sections
        parents to see if the depth level matches a previous section.

        Return a reference to the right section,
        or raise a SyntaxError.
        

## ConfigObj._match_depth#while:depth < sect.depth/if:sect is sect.parent/raise:SyntaxError {lead}
we've reached the top level already

## ConfigObj._match_depth#raise:SyntaxError {lead}
shouldn't get here

## ConfigObj._handle_error {doc}

        Handle an error according to the error settings.

        Either raise the error or store it.
        The error will have occured at ``cur_index``
        

## ConfigObj._handle_error#if:self.raise_errors/raise:error {lead}
raise the error - parsing stops here

## ConfigObj._handle_error#call:self._errors.append {lead}
store the error
reraise when parsing has finished

## ConfigObj._unquote {doc}
Return an unquoted version of a value

## ConfigObj._unquote#if:not value/raise:SyntaxError {lead}
should only happen during parsing of lists

## ConfigObj._quote {doc}

        Return a safely quoted version of a value.

        Raise a ConfigObjError if the value cannot be safely quoted.
        If multiline is ``True`` (default) then use triple quotes
        if necessary.

        * Don't quote values that don't need it.
        * Recursively quote members of a list and return a comma joined list.
        * Multiline is ``False`` for lists.
        * Obey list syntax for empty and single member lists.

        If ``list_values=False`` then the value is only quoted if it contains
        a ``\\n`` (is multiline) or '#'.

        If ``write_empty_values`` is set, and the value is an empty string, it
        won't be quoted.
        

## ConfigObj._quote#if:multiline and self.write_empty_values and value == ''/return {lead}
Only if multiline is set, so that it is used for values not
keys, and not values that are part of a list

## ConfigObj._quote#if:not isinstance(value, str)/if:self.stringify/assign:value {lead}
intentially 'str' because it's just whatever the "normal"
string type is for the python version we're dealing with

## ConfigObj._quote#if:check_for_single/if:not self.list_values/assign:quot {lead}
we don't quote if ``list_values=False``

## ConfigObj._quote#if:check_for_single/if:not self.list_values/elif:'\n' in value {lead}
for normal values either single or double quotes will do

## ConfigObj._quote#if:check_for_single/if:not self.list_values/elif:'\n' in value/raise:ConfigObjError {lead}
will only happen if multiline is off - e.g. '\n' in key

## ConfigObj._quote#if:check_for_single/else/assign:quot {lead}
if value has '\n' or "'" *and* '"', it will need triple quotes

## ConfigObj._handle_value {doc}

        Given a value string, unquote, remove comment,
        handle lists. (including empty and single member lists)
        

## ConfigObj._handle_value#if:self._inspec/return {lead}
Parsing a configspec so don't handle comments

## ConfigObj._handle_value#if:not self.list_values {lead}
do we look for lists in values ?

## ConfigObj._handle_value#if:not self.list_values/return {lead}
NOTE: we don't unquote here

## ConfigObj._handle_value#assign:mat {lead}


## ConfigObj._handle_value#if:mat is None/raise:SyntaxError {lead}
the value is badly constructed, probably badly quoted,
or an invalid list

## ConfigObj._handle_value#if:(list_values == '') and (single is None)/raise:SyntaxError {lead}
change this if you want to accept empty values

## ConfigObj._handle_value#if:empty_list is not None {lead}
NOTE: note there is no error handling from here if the regex
is wrong: then incorrect values will slip through

## ConfigObj._handle_value#if:empty_list is not None/return {lead}
the single comma - meaning an empty list

## ConfigObj._handle_value#if:single is not None~1/if:list_values and not single {lead}
handle empty values

## ConfigObj._handle_value#if:single is not None~1/if:list_values and not single/assign:single {lead}
FIXME: the '' is a workaround because our regex now matches
  '' at the end of a list if it has a trailing comma

## ConfigObj._handle_value#if:list_values == ''/return {lead}
not a list value

## ConfigObj._multiline {doc}
Extract the value, where we are in a multiline situation.

## ConfigObj._multiline#if:mat is not None/elif:newvalue.find(quot) != -1/raise:SyntaxError {lead}
somehow the triple quote is missing

## ConfigObj._multiline#while:cur_index < maxline {lead}


## ConfigObj._multiline#while:cur_index < maxline/if:line.find(quot) == -1/else/break {lead}
end of multiline, process it

## ConfigObj._multiline#while:cur_index < maxline/else/raise:SyntaxError {lead}
we've got to the end of the config, oops...

## ConfigObj._multiline#if:mat is None/raise:SyntaxError {lead}
a badly formed line

## ConfigObj._handle_configspec {doc}
Parse the configspec.

## ConfigObj._handle_configspec#if:not isinstance(configspec, ConfigObj) {lead}
FIXME: Should we check that the configspec was created with the
       correct settings ? (i.e. ``list_values=False``)

## ConfigObj._handle_configspec#if:not isinstance(configspec, ConfigObj)/try/except:ConfigObjError/raise:ConfigspecError {lead}
FIXME: Should these errors have a reference
       to the already parsed ConfigObj ?

## ConfigObj._set_configspec {doc}

        Called by validate. Handles setting the configspec on subsections
        including sections to be validated by __many__
        

## ConfigObj._set_configspec#for:entry in configspec.sections/if:entry not in section/if:copy/assign:section.comments[entry] {lead}
copy comments

## ConfigObj._set_configspec#for:entry in configspec.sections/if:isinstance(section[entry], Section) {lead}
Could be a scalar when we expect a section

## ConfigObj._write_line {doc}
Write an individual line, for the write method

## ConfigObj._write_line#if:not self.unrepr {lead}
NOTE: the calls to self._quote here handles non-StringType values.

## ConfigObj._write_marker {doc}
Write a section marker line

## ConfigObj._handle_comment {doc}
Deal with a comment.

## ConfigObj.write {lead}
Public methods

## ConfigObj.write#if:self.indent_type is None/assign:self.indent_type {lead}
this can be true if initialised from a dictionary

## ConfigObj.write#for:entry in (section.scalars + section.sections/if:entry in section.defaults/continue {lead}
don't write out default values

## ConfigObj.write#for:entry in (section.scalars + section.sections/if:isinstance(this_entry, Section)/call:out.append {lead}
a section

## ConfigObj.write#if:(self.filename is None) and (outfile is None)/if:self.encoding {lead}
output a list of lines
might need to encode
NOTE: This will *screw* UTF16, each line will start with the BOM

## ConfigObj.write#if:(self.filename is None) and (outfile is None)/if:self.BOM and ((self.encoding is None) or (BOM_LIST.get(self.encoding.lower()) == 'utf_8'))/if:not out {lead}
Add the UTF8 BOM

## ConfigObj.write#assign:newline {lead}
Turn the list to a string, joined with correct newlines

## ConfigObj.write#if:getattr(outfile, 'mode', None) is not None and outfile.mode == 'w' and sys.platform == 'win32' and newline == '\r\n'/assign:newline {lead}
Windows specific hack to avoid writing '\r\r\n'

## ConfigObj.write#if:self.BOM and ((self.encoding is None) or match_utf8(self.encoding))/assign:output_bytes {lead}
Add the UTF8 BOM

## ConfigObj.validate {doc}

        Test the ConfigObj against a configspec.

        It uses the ``validator`` object from *validate.py*.

        To run ``validate`` on the current ConfigObj, call: ::

            test = config.validate(validator)

        (Normally having previously passed in the configspec when the ConfigObj
        was created - you can dynamically assign a dictionary of checks to the
        ``configspec`` attribute of a section though).

        It returns ``True`` if everything passes, or a dictionary of
        pass/fails (True/False). If every member of a subsection passes, it
        will just have the value ``True``. (It also returns ``False`` if all
        members fail).

        In addition, it converts the values from strings to their native
        types if their checks pass (and ``stringify`` is set).

        If ``preserve_errors`` is ``True`` (``False`` is default) then instead
        of a marking a fail with a ``False``, it will preserve the actual
        exception object. This can contain info about the reason for failure.
        For example the ``VdtValueTooSmallError`` indicates that the value
        supplied was too small. If a value (or section) is missing it will
        still be marked as ``False``.

        You must have the validate module to use ``preserve_errors=True``.

        You can then use the ``flatten_errors`` function to turn your nested
        results dictionary into a flattened list of failures - useful for
        displaying meaningful error messages.
        

## ConfigObj.validate#if:section is None/if:preserve_errors/import:validate {lead}
We do this once to remove a top level dependency on the validate module
Which makes importing configobj faster

## ConfigObj.validate#assign:configspec {lead}

section.default_values.clear() #??

## ConfigObj.validate.validate_entry#try~1/except:(KeyError, AttributeError, validator.baseErrorClass)/pass {lead}
No default, bad default or validator has no 'get_default_value'
(e.g. SimpleVal)

## ConfigObj.validate.validate_entry#try~2/except:validator.baseErrorClass/if:not preserve_errors or isinstance(e, self._vdtMissingValue)/else/assign:out[entry] {lead}
preserve the error

## ConfigObj.validate.validate_entry#try~2/else/if:self.stringify or missing/if:not self.stringify {lead}
if we are doing type conversion
or the value is a supplied default

## ConfigObj.validate.validate_entry#try~2/else/if:self.stringify or missing/if:not self.stringify/if:isinstance(check, (list, tuple))/assign:check {lead}
preserve lists

## ConfigObj.validate.validate_entry#try~2/else/if:self.stringify or missing/if:not self.stringify/if:isinstance(check, (list, tuple))/elif:missing and check is None/assign:check {lead}
convert the None from a default to a ''

## ConfigObj.validate#assign:out {lead}


## ConfigObj.validate#for:entry in configspec.scalars/if:entry in ('__many__', '___many___')/continue {lead}
reserved names

## ConfigObj.validate#for:entry in configspec.scalars/if:(not entry in section.scalars) or (entry in section.defaults)/assign:missing {lead}
missing entries
or entries from defaults

## ConfigObj.validate#for:entry in configspec.scalars/if:(not entry in section.scalars) or (entry in section.defaults)/if:copy and entry not in section.scalars/assign:section.comments[entry] {lead}
copy comments

## ConfigObj.validate#for:entry in configspec.scalars/if:(not entry in section.scalars) or (entry in section.defaults)/if:copy and entry not in section.scalars {post}


## ConfigObj.validate#for:entry in section.sections {lead}
Missing sections will have been created as empty ones when the
configspec was read.

## ConfigObj.validate#for:entry in section.sections/if:section is self and entry == 'DEFAULT' {lead}
FIXME: this means DEFAULT is not copied in copy mode

## ConfigObj.validate#if:preserve_errors and not section._created/assign:ret_false {lead}
If the section wasn't created (i.e. it wasn't missing)
then we can't return False, we need to preserve errors

## ConfigObj.validate#if:ret_false and preserve_errors and out {lead}


## ConfigObj.validate#if:ret_false and preserve_errors and out/assign:ret_false {lead}
If we are preserving errors, but all
the failures are from missing sections / values
then we can return False. Otherwise there is a
real failure that we need to preserve.

## ConfigObj.reset {doc}
Clear ConfigObj instance and restore to 'freshly created' state.

## ConfigObj.reset#assign:self.configspec {lead}
FIXME: Should be done by '_initialise', but ConfigObj constructor (and reload)
       requires an empty dictionary

## ConfigObj.reset#assign:self._original_configspec {lead}
Just to be sure ;-)

## ConfigObj.reload {doc}

        Reload a ConfigObj from file.

        This method raises a ``ReloadError`` if the ConfigObj doesn't have
        a filename attribute pointing to a file.
        

## SimpleVal {doc}

    A simple validator.
    Can be used to check that all members expected are present.

    To use it, provide a configspec with all your members in (the value given
    will be ignored). Pass an instance of ``SimpleVal`` to the ``validate``
    method of your ``ConfigObj``. ``validate`` will return ``True`` if all
    members are present, or a dictionary with True/False meaning
    present/missing. (Whole missing sections will be replaced with ``False``)
    

## SimpleVal.check {doc}
A dummy check method, always returns the value unchanged.

## flatten_errors {doc}

    An example function that will turn a nested dictionary of results
    (as returned by ``ConfigObj.validate``) into a flat list.

    ``cfg`` is the ConfigObj instance being checked, ``res`` is the results
    dictionary returned by ``validate``.

    (This is a recursive function, so you shouldn't use the ``levels`` or
    ``results`` arguments - they are used by the function.)

    Returns a list of keys that failed. Each member of the list is a tuple::

        ([list of sections...], key, result)

    If ``validate`` was called with ``preserve_errors=False`` (the default)
    then ``result`` will always be ``False``.

    *list of sections* is a flattened list of sections that the key was found
    in.

    If the section was missing (or a section was expected and a scalar provided
    - or vice-versa) then key will be ``None``.

    If the value (or section) was missing then ``result`` will be ``False``.

    If ``validate`` was called with ``preserve_errors=True`` and a value
    was present, but failed the check, then ``result`` will be the exception
    object returned. You can use this as a string that describes the failure.

    For example *The value "3" is of the wrong type*.
    

## flatten_errors#if:levels is None/assign:levels {lead}
first time called

## flatten_errors#for:(key, val) in list(res.items())/if:isinstance(cfg.get(key), collections.Mapping)/call:levels.append {lead}
Go down one level

## flatten_errors#if:levels {lead}

Go up one level

## flatten_errors#return {lead}


## get_extra_values {doc}

    Find all the values and sections not in the configspec from a validated
    ConfigObj.

    ``get_extra_values`` returns a list of tuples where each tuple represents
    either an extra section, or an extra value.

    The tuples contain two values, a tuple representing the section the value
    is in and the name of the extra values. For extra values in the top level
    section the first member will be an empty tuple. For values in the 'foo'
    section the first member will be ``('foo',)``. For members in the 'bar'
    subsection of the 'foo' section the first member will be ``('foo', 'bar')``.

    NOTE: If you call ``get_extra_values`` on a ConfigObj instance that hasn't
    been validated it will return an empty list.
    
