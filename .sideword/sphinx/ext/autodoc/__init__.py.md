---
style: plain
---

## <module> {doc}
Extension to create automatic documentation from code docstrings.

Automatically insert docstrings for functions, classes or whole modules into
the doctree, thus avoiding duplication between docstrings and documentation
for those who like elaborate docstrings.


## MethodDescriptorType {lead}
This type isn't exposed directly in any modules, but can be found
here in most Python versions

## py_ext_sig_re {lead}
: extended signature RE: with explicit module name separated by ::

## _All {doc}
A special value for :*-members: that matches to any member.

## _All.append#pass {trail}
nothing

## _Empty {doc}
A special value for :exclude-members: that never matches to any member.

## members_option {doc}
Used to convert the :members: option to auto directives.

## exclude_members_option {doc}
Used to convert the :exclude-members: option.

## inherited_members_option {doc}
Used to convert the :inherited-members: option to auto directives.

## member_order_option {doc}
Used to convert the :member-order: option to auto directives.

## class_doc_from_option {doc}
Used to convert the :class-doc-from: option to autoclass directives.

## annotation_option#if:arg in (None, True)/return {lead}
suppress showing the representation of the object

## bool_option {doc}
Used to convert flag options to auto directives.  (Instead of
    directives.flag(), which returns None).
    

## merge_members_option {doc}
Merge :private-members: and :special-members: options to the
    :members: option.
    

## merge_members_option#if:options.get('members') is ALL/return {lead}
merging is not needed when members: ALL

## cut_lines {lead}
Some useful event listener factories for autodoc-process-docstring.

## cut_lines {doc}
Return a listener that removes the first *pre* and last *post*
    lines of every docstring.  If *what* is a sequence of strings,
    only docstrings of a type in *what* will be processed.

    Use like this (e.g. in the ``setup()`` function of :file:`conf.py`)::

       from sphinx.ext.autodoc import cut_lines
       app.connect('autodoc-process-docstring', cut_lines(4, what=['module']))

    This can (and should) be used in place of :confval:`automodule_skip_lines`.
    

## cut_lines.process#if:post/if:lines and not lines[-1] {lead}
remove one trailing blank line.

## cut_lines.process#if:lines and lines[-1] {lead}
make sure there is a blank line at the end

## between {doc}
Return a listener that either keeps, or if *exclude* is True excludes,
    lines between lines that match the *marker* regular expression.  If no line
    matches, the resulting docstring would be empty, so no change will be made
    unless *keepempty* is true.

    If *what* is a sequence of strings, only docstrings of a type in *what* will
    be processed.
    

## between.process#if:lines and lines[-1] {lead}
make sure there is a blank line at the end

## Options {lead}
This class is used only in ``sphinx.ext.autodoc.directive``,
But we define this class here to keep compatibility (see #4538)

## Options {doc}
A dict/attribute hybrid that returns None on nonexisting keys.

## ObjectMember {doc}
A member of object.

    This is used for the result of `Documenter.get_module_members()` to
    represent each member of the object.

    .. Note::

       An instance of this class behaves as a tuple of (name, object)
       for compatibility to old Sphinx.  The behavior will be dropped
       in the future.  Therefore extensions should not use the tuple
       interface.
    

## Documenter {doc}

    A Documenter knows how to autodocument a single object type.  When
    registered with the AutoDirective, it will be used to document objects
    of that type when needed by autodoc.

    Its *objtype* attribute selects what auto directive it is assigned to
    (the directive name is 'auto' + objtype), and what directive it generates
    by default, though that can be overridden by an attribute called
    *directivetype*.

    A Documenter has an *option_spec* that works like a docutils directive's;
    in fact, it will be used to parse an auto directive's options that matches
    the Documenter.
    

## Documenter.objtype {lead}
: name by which the directive is called (auto...) and the default
: generated directive name

## Documenter.content_indent {lead}
: indentation by which to indent the directive content

## Documenter.priority {lead}
: priority if multiple documenters return True from can_document_member

## Documenter.member_order {lead}
: order if autodoc_member_order is set to 'groupwise'

## Documenter.titles_allowed {lead}
: true if the generated content may contain titles

## Documenter.get_attr {doc}
getattr() override for types such as Zope interfaces.

## Documenter.can_document_member {doc}
Called to see if a member can be documented by this Documenter.

## Documenter.modname {lead}
the module and object path within the module, and the fully
qualified name (all set after resolve_name succeeds)

## Documenter.args {lead}
extra signature items (arguments and return annotation,
also set after resolve_name succeeds)

## Documenter.object {lead}
the object to document (set after import_object succeeds)

## Documenter.parent {lead}
the parent/owner of the object to document

## Documenter.analyzer {lead}
the module analyzer to get at attribute docs, or None

## Documenter.documenters {doc}
Returns registered Documenter classes

## Documenter.add_line {doc}
Append one line of generated reST to the output.

## Documenter.add_line#if:line.strip() {trail}
not a blank line

## Documenter.resolve_name {doc}
Resolve the module and name of the object to document given by the
        arguments and the current module/class.

        Must return a pair of the module name and a chain of attributes; for
        example, it would return ``('zipfile', ['ZipFile', 'open'])`` for the
        ``zipfile.ZipFile.open`` method.
        

## Documenter.parse_name {doc}
Determine what module to import and what attribute to document.

        Returns True and sets *self.modname*, *self.objpath*, *self.fullname*,
        *self.args* and *self.retann* if parsing and resolving was successful.
        

## Documenter.parse_name#try {lead}
first, parse the definition -- auto directives for classes and
functions can contain a signature which is then used instead of
an autogenerated one

## Documenter.parse_name#if:explicit_modname is not None {lead}
support explicit module and class name separation via ::

## Documenter.import_object {doc}
Import the object given by *self.modname* and *self.objpath* and set
        it as *self.object*.

        Returns True if successful, False if an error occurred.
        

## Documenter.get_real_modname {doc}
Get the real module name of an object to document.

        It can differ from the name of the module through which the object was
        imported.
        

## Documenter.check_module {doc}
Check if *self.object* is really defined in the module given by
        *self.modname*.
        

## Documenter.format_args {doc}
Format the argument signature of *self.object*.

        Should return None if the object does not have a signature.
        

## Documenter.format_name {doc}
Format the name of *self.object*.

        This normally should be something that can be parsed by the generated
        directive, but doesn't need to be (Sphinx will display it unparsed
        then).
        

## Documenter.format_name#return {lead}
normally the name doesn't contain the module (except for module
directives of course)

## Documenter._call_format_args#if:kwargs/try/except:TypeError/pass {lead}
avoid chaining exceptions, by putting nothing here

## Documenter._call_format_args#return {lead}
retry without arguments for old documenters

## Documenter.format_signature {doc}
Format the signature (arguments and return annotation) of the object.

        Let the user process it via the ``autodoc-process-signature`` event.
        

## Documenter.format_signature#if:self.args is not None/assign:args {lead}
signature given explicitly

## Documenter.format_signature#if:self.args is not None/else/try {lead}
try to introspect the signature

## Documenter.add_directive_header {doc}
Add the directive header and options to the generated content.

## Documenter.add_directive_header#assign:prefix {lead}
one signature per line, indented by column

## Documenter.add_directive_header#if:self.objpath/call:self.add_line {lead}
Be explicit about the module, this is necessary since .. class::
etc. don't support a prepended module name

## Documenter.get_doc {doc}
Decode and return lines of the docstring(s) for the object.

        When it returns None, autodoc-process-docstring will not be called for this
        object.
        

## Documenter.process_doc {doc}
Let the user process the docstrings before adding them.

## Documenter.process_doc#for:docstringlines in docstrings/if:self.env.app/call:self.env.app.emit {lead}
let extensions preprocess docstrings

## Documenter.process_doc#for:docstringlines in docstrings/if:self.env.app/if:docstringlines and docstringlines[-1] != ''/call:docstringlines.append {lead}
append a blank line to the end of the docstring

## Documenter.get_sourcename#if:inspect.safe_getattr(self.object, '__module__', None) and inspect.safe_getattr(self.object, '__qualname__', None)/assign:fullname {lead}
Get the correct location of docstring from self.object
to support inherited methods

## Documenter.add_content {doc}
Add content from docstrings, attribute documentation and user.

## Documenter.add_content#assign:sourcename {lead}
set sourcename and add content from attribute documentation

## Documenter.add_content#if:self.analyzer/if:self.objpath/if:key in attr_docs/assign:docstrings {lead}
make a copy of docstring for attributes to avoid cache
the change of autodoc-process-docstring event.

## Documenter.add_content#if:docstring {lead}
add content from docstrings

## Documenter.add_content#if:docstring/if:docstrings is None/pass {lead}
Do not call autodoc-process-docstring on get_doc() returns None.

## Documenter.add_content#if:docstring/if:docstrings is None/else/if:not docstrings/call:docstrings.append {lead}
append at least a dummy docstring, so that the event
autodoc-process-docstring is fired and can add some
content if desired

## Documenter.add_content#if:more_content {lead}
add additional content (e.g. from document), if present

## Documenter.get_object_members {doc}
Return `(members_check_module, members)` where `members` is a
        list of `(membername, member)` pairs of the members of *self.object*.

        If *want_all* is True, return all members.  Else, only return those
        members given by *self.options.members* (which may also be None).
        

## Documenter.filter_members {doc}
Filter the given member list.

        Members are skipped if

        - they are private (except if given explicitly or the private-members
          option is set)
        - they are special methods (except if given explicitly or the
          special-members option is set)
        - they are undocumented (except if the undoc-members option is set)

        The user can override the skipping decision by connecting to the
        ``autodoc-skip-member`` event.
        

## Documenter.filter_members.is_filtered_inherited_member#if:inspect.isclass(self.object)/for:cls in self.object.__mro__/if:cls.__name__ in inherited_members and cls != self.object/return {lead}
given member is a member of specified *super class*

## Documenter.filter_members#assign:namespace {lead}
search for members in source code too

## Documenter.filter_members#assign:namespace/arg:self.objpath {trail}
will be empty for modules

## Documenter.filter_members#for:obj in members {lead}
process members and determine which to skip

## Documenter.filter_members#for:obj in members/try/assign:isattr {lead}
if isattr is True, the member is documented as an attribute

## Documenter.filter_members#for:obj in members/try/if:not isinstance(doc, str)/assign:doc {lead}
Ignore non-string __doc__

## Documenter.filter_members#for:obj in members/try/assign:cls {lead}
if the member __doc__ is the same as self's __doc__, it's just
inherited and therefore not the member's doc

## Documenter.filter_members#for:obj in members/try/if:isinstance(obj, ObjectMember) and obj.docstring/assign:doc {lead}
hack for ClassDocumenter to inject docstring via ObjectMember

## Documenter.filter_members#for:obj in members/try/if:'private' in metadata/assign:isprivate {lead}
consider a member private if docstring has "private" metadata

## Documenter.filter_members#for:obj in members/try/if:'private' in metadata/elif:'public' in metadata/assign:isprivate {lead}
consider a member public if docstring has "public" metadata

## Documenter.filter_members#for:obj in members/try/if:ismock(member) and (namespace, membername) not in attr_docs/pass {lead}
mocked module or object

## Documenter.filter_members#for:obj in members/try/if:ismock(member) and (namespace, membername) not in attr_docs/elif:self.options.exclude_members and membername in self.options.exclude_members/assign:keep {lead}
remove members given by exclude-members

## Documenter.filter_members#for:obj in members/try/if:ismock(member) and (namespace, membername) not in attr_docs/elif:want_all and special_member_re.match(membername)/if:self.options.special_members and membername in self.options.special_members {lead}
special __methods__

## Documenter.filter_members#for:obj in members/try/if:ismock(member) and (namespace, membername) not in attr_docs/elif:(namespace, membername) in attr_docs/if:want_all and isprivate/else/assign:keep {lead}
keep documented attributes

## Documenter.filter_members#for:obj in members/try/if:ismock(member) and (namespace, membername) not in attr_docs/else/if:self.options.members is ALL and is_filtered_inherited_member(membername, obj)/else/assign:keep {lead}
ignore undocumented members if :undoc-members: is not given

## Documenter.filter_members#for:obj in members/try/if:isinstance(obj, ObjectMember) and obj.skipped/assign:keep {lead}
forcedly skipped member (ex. a module attribute not defined in __all__)

## Documenter.filter_members#for:obj in members/try/if:self.env.app {lead}
give the user a chance to decide whether this member
should be skipped

## Documenter.filter_members#for:obj in members/try/if:self.env.app/assign:skip_user {lead}
let extensions preprocess docstrings

## Documenter.document_members {doc}
Generate reST for member documentation.

        If *all_members* is True, document all members, else those given by
        *self.options.members*.
        

## Documenter.document_members#assign:self.env.temp_data['autodoc:module']~1 {lead}
set current namespace for finding members

## Documenter.document_members#assign:members_check_module, members {lead}
find out which members are documentable

## Documenter.document_members#assign:memberdocumenters~1 {lead}
document non-skipped members

## Documenter.document_members#for:(mname, member, isattr) in self.filter_members(members, want_all)/if:not classes/continue {lead}
don't know how to document this member

## Documenter.document_members#for:(mname, member, isattr) in self.filter_members(members, want_all)/call:classes.sort {lead}
prefer the documenter with the highest priority

## Documenter.document_members#for:(mname, member, isattr) in self.filter_members(members, want_all)/assign:full_mname {lead}
give explicitly separated module name, so that members
of inner classes can be documented

## Documenter.document_members#assign:self.env.temp_data['autodoc:module']~2 {lead}
reset current objects

## Documenter.sort_members {doc}
Sort the given member list.

## Documenter.sort_members#if:order == 'groupwise'/call:documenters.sort {lead}
sort by group; alphabetically within groups

## Documenter.sort_members#if:order == 'groupwise'/elif:order == 'bysource'/if:self.analyzer {lead}
By default, member discovery order matches source order,
as dicts are insertion-ordered from Python 3.7.

## Documenter.sort_members#if:order == 'groupwise'/elif:order == 'bysource'/if:self.analyzer/assign:tagorder {lead}
sort by source order, by virtue of the module analyzer

## Documenter.sort_members#if:order == 'groupwise'/else {trail}
alphabetical

## Documenter.generate {doc}
Generate reST for the object given by *self.name*, and possibly for
        its members.

        If *more_content* is given, include that content. If *real_modname* is
        given, use that module name to find attribute docs. If *check_module* is
        True, only generate if the object is defined in the module name it is
        imported from. If *all_members* is True, document all members.
        

## Documenter.generate#if:not self.parse_name()/call:logger.warning {lead}
need a module to import

## Documenter.generate#if:not self.import_object() {lead}
now, import the module and get object to document

## Documenter.generate#assign:guess_modname {lead}
If there is no real module defined, figure out which to use.
The real module is used in the module analyzer to look up the module
where the attribute documentation would actually be found in.
This is used for situations where you have a module that collects the
functions and classes of internal submodules.

## Documenter.generate#try~1 {lead}
try to also get a source code analyzer for attribute docs

## Documenter.generate#try~1/call:self.analyzer.find_attr_docs {lead}
parse right now, to get PycodeErrors on parsing (results will
be cached anyway)

## Documenter.generate#try~1/except:PycodeError/assign:self.analyzer {lead}
no source file -- e.g. for builtin and C modules

## Documenter.generate#try~1/except:PycodeError/if:hasattr(self.module, '__file__') and self.module.__file__ {lead}
at least add the module.__file__ as a dependency

## Documenter.generate#if:self.real_modname != guess_modname/try {lead}
Add module to dependency list if target object is defined in other module.

## Documenter.generate#if:check_module {lead}
check __module__ of object (for members not given explicitly)

## Documenter.generate#call:self.add_line~1 {lead}
make sure that the result starts with an empty line.  This is
necessary for some situations where another directive preprocesses
reST and no starting newline is present

## Documenter.generate#try~2 {lead}
format the object's signature, if any

## Documenter.generate#call:self.add_directive_header {lead}
generate the directive header and options, if applicable

## Documenter.generate#assign:self.indent {lead}
e.g. the module directive doesn't have content

## Documenter.generate#call:self.add_content {lead}
add all content (from docstrings, attribute docs etc.)

## Documenter.generate#call:self.document_members {lead}
document members, if possible

## ModuleDocumenter {doc}

    Specialized Documenter subclass for modules.
    

## ModuleDocumenter.can_document_member#return {lead}
don't document submodules automatically

## ModuleDocumenter.import_object#try/except:ValueError/call:logger.warning {lead}
invalid __all__ found.

## ModuleDocumenter.add_directive_header#if:self.options.synopsis {lead}
add some module-specific options

## ModuleDocumenter.get_module_members {doc}
Get members of target module.

## ModuleDocumenter.get_module_members#for:name in inspect.getannotations(self.object) {lead}
annotation only member (ex. attr: int)

## ModuleDocumenter.get_object_members#if:want_all/if:self.__all__ is None/return {lead}
for implicit module members, check __module__ to avoid
documenting imported objects

## ModuleDocumenter.sort_members#if:order == 'bysource' and self.__all__/call:documenters.sort~1 {lead}
Sort alphabetically first (for members not listed on the __all__)

## ModuleDocumenter.sort_members.keyfunc {lead}
Sort by __all__

## ModuleLevelDocumenter {doc}

    Specialized Documenter subclass for objects on module level (functions,
    classes, data/constants).
    

## ModuleLevelDocumenter.resolve_name#if:modname is None/if:path/else/assign:modname {lead}
if documenting a toplevel object without explicit module,
it can be contained in another auto directive ...

## ModuleLevelDocumenter.resolve_name#if:modname is None/if:path/else/if:not modname {lead}
... or in the scope of a module directive

## ModuleLevelDocumenter.resolve_name#if:modname is None/if:path/else/if:not modname {post}
... else, it stays None, which means invalid

## ClassLevelDocumenter {doc}

    Specialized Documenter subclass for objects on class level (methods,
    attributes).
    

## ClassLevelDocumenter.resolve_name#if:modname is None/if:path/else/assign:mod_cls~2 {lead}
if documenting a class-level object without path,
there must be a current class, either from a parent
auto directive ...

## ClassLevelDocumenter.resolve_name#if:modname is None/if:path/else/if:mod_cls is None~1 {lead}
... or from a class directive

## ClassLevelDocumenter.resolve_name#if:modname is None/if:path/else/if:mod_cls is None~2 {lead}
... if still None, there's no way to know

## ClassLevelDocumenter.resolve_name#if:modname is None/if:not modname~1 {lead}
if the module name is still missing, get it like above

## ClassLevelDocumenter.resolve_name#if:modname is None/if:not modname~2 {post}
... else, it stays None, which means invalid

## DocstringSignatureMixin {doc}

    Mixin for FunctionDocumenter and MethodDocumenter to provide the
    feature of reading the signature from the docstring.
    

## DocstringSignatureMixin._find_signature#assign:valid_names {lead}
candidates of the object name

## DocstringSignatureMixin._find_signature#for:i, doclines in enumerate(docstrings)/for:j, line in enumerate(doclines)/if:not line/break {lead}
no lines in docstring, no match

## DocstringSignatureMixin._find_signature#for:i, doclines in enumerate(docstrings)/for:j, line in enumerate(doclines)/assign:match {lead}
match first line of docstring against signature RE

## DocstringSignatureMixin._find_signature#for:i, doclines in enumerate(docstrings)/for:j, line in enumerate(doclines)/if:base not in valid_names {lead}
the base name must match ours

## DocstringSignatureMixin._find_signature#for:i, doclines in enumerate(docstrings)/for:j, line in enumerate(doclines)/assign:tab_width {lead}
re-prepare docstring to ignore more leading indentation

## DocstringSignatureMixin._find_signature#for:i, doclines in enumerate(docstrings)/for:j, line in enumerate(doclines)/if:result is None/assign:result {lead}
first signature

## DocstringSignatureMixin._find_signature#for:i, doclines in enumerate(docstrings)/for:j, line in enumerate(doclines)/if:result is None/else/call:self._signatures.append {lead}
subsequent signatures

## DocstringSignatureMixin._find_signature#for:i, doclines in enumerate(docstrings)/if:result/break {lead}
finish the loop when signature found

## DocstringSignatureMixin.format_signature#if:self.args is None and self.config.autodoc_docstring_signature/assign:result {lead}
only act if a signature is not explicitly given already, and if
the feature is enabled

## DocstringStripSignatureMixin {doc}

    Mixin for AttributeDocumenter to provide the
    feature of stripping any function signature from the docstring.
    

## DocstringStripSignatureMixin.format_signature#if:self.args is None and self.config.autodoc_docstring_signature/assign:result {lead}
only act if a signature is not explicitly given already, and if
the feature is enabled

## DocstringStripSignatureMixin.format_signature#if:self.args is None and self.config.autodoc_docstring_signature/if:result is not None/assign:_args, self.retann {lead}
Discarding _args is a only difference with
DocstringSignatureMixin.format_signature.
Documenter.format_signature use self.args value to format.

## FunctionDocumenter {doc}

    Specialized Documenter subclass for functions.
    

## FunctionDocumenter.can_document_member#return {lead}
supports functions, builtins and bound methods exported at the module level

## FunctionDocumenter.format_args#if:self.config.strip_signature_backslash/assign:args {lead}
escape backslashes for reST

## FunctionDocumenter.format_signature#if:self.analyzer and '.'.join(self.objpath) in self.analyzer.overloads and self.config.autodoc_typehints != 'none'/assign:overloaded {lead}
Use signatures for overloaded functions instead of the implementation function.

## FunctionDocumenter.format_signature#if:inspect.is_singledispatch_function(self.object)/for:typ, func in self.object.registry.items() {lead}
append signature of singledispatch'ed functions

## FunctionDocumenter.format_signature#if:inspect.is_singledispatch_function(self.object)/for:typ, func in self.object.registry.items()/if:typ is object/pass {trail}
default implementation. skipped.

## FunctionDocumenter.merge_default_value {doc}
Merge default values of actual implementation to the overload variants.

## FunctionDocumenter.annotate_to_first_argument {doc}
Annotate type hint to the first argument of function if needed.

## FunctionDocumenter.annotate_to_first_argument#if:params[0].annotation is Parameter.empty/try/except:(AttributeError, TypeError)/return {lead}
failed to update signature (ex. built-in or extension types)

## DecoratorDocumenter {doc}

    Specialized Documenter subclass for decorator functions.
    

## DecoratorDocumenter.priority {lead}
must be lower than FunctionDocumenter

## _METACLASS_CALL_BLACKLIST {lead}
Types which have confusing metaclass signatures it would be best not to show.
These are listed by name, rather than storing the objects themselves, to avoid
needing to import the modules.

## _CLASS_NEW_BLACKLIST {lead}
Types whose __new__ signature is a pass-through.

## ClassDocumenter {doc}

    Specialized Documenter subclass for classes.
    

## ClassDocumenter.priority {lead}
Must be higher than FunctionDocumenter, ClassDocumenter, and
AttributeDocumenter as NewType can be an attribute and is a class
after Python 3.10. Before 3.10 it is a kind of function object

## ClassDocumenter.__init__#if:self.config.autodoc_class_signature == 'separated'/if:self.options.special_members is None {lead}
show __init__() method

## ClassDocumenter.import_object#if:ret {lead}
if the class is documented under another name, document it
as data/attribute

## ClassDocumenter._get_signature#if:inspect.isNewType(self.object) or isinstance(self.object, TypeVar)/return {lead}
Suppress signature

## ClassDocumenter._get_signature.get_user_defined_function_or_method {doc}
 Get the `attr` function or method from `obj`, if it is user-defined. 

## ClassDocumenter._get_signature#if:hasattr(self.object, '__signature__') and isinstance(self.object.__signature__, Signature) {lead~1}
This sequence is copied from inspect._signature_from_callable.
ValueError means that no signature could be found, so we keep going.

## ClassDocumenter._get_signature#if:hasattr(self.object, '__signature__') and isinstance(self.object.__signature__, Signature) {lead~2}
First, we check the obj has a __signature__ attribute

## ClassDocumenter._get_signature#assign:call {lead}
Next, let's see if it has an overloaded __call__ defined
in its metaclass

## ClassDocumenter._get_signature#assign:new {lead}
Now we check if the 'obj' class has a '__new__' method

## ClassDocumenter._get_signature#assign:init {lead}
Finally, we should have at least __init__ implemented

## ClassDocumenter._get_signature#call:self.env.app.emit {lead}
None of the attributes are user-defined, so fall back to let inspect
handle it.
We don't know the exact method that inspect.signature will read
the signature from, so just pass the object itself to our hook.

## ClassDocumenter._get_signature#return {lead}
Still no signature: happens e.g. for old-style classes
with __init__ in C and no `__text_signature__`.

## ClassDocumenter.format_args#try/except:TypeError/call:logger.warning {lead}
__signature__ attribute contained junk

## ClassDocumenter._find_signature#if:result is not None/assign:result {lead}
Strip a return value from signature of constructor in docstring (first entry)

## ClassDocumenter._find_signature#for:i, sig in enumerate(self._signatures)/if:sig.endswith(' -> None')/assign:self._signatures[i] {lead}
Strip a return value from signatures of constructor in docstring (subsequent
entries)

## ClassDocumenter.format_signature#if:self.config.autodoc_class_signature == 'separated'/return {lead}
do not show signatures

## ClassDocumenter.format_signature#if:overloads and self.config.autodoc_typehints != 'none'/assign:method {lead}
Use signatures for overloaded methods instead of the implementation method.

## ClassDocumenter.get_overloaded_signatures#if:self._signature_class and self._signature_method_name/for:cls in self._signature_class.__mro__/try/if:qualname in analyzer.overloads/elif:qualname in analyzer.tagorder/return {lead}
the constructor is defined in the class, but not overridden.

## ClassDocumenter.get_canonical_fullname#if:__qualname__ and '<locals>' in __qualname__/assign:__qualname__ {lead}
No valid qualname found if the object is defined as locals

## ClassDocumenter.add_directive_header#if:not self.doc_as_attr and self.options.show_inheritance {lead}
add inheritance info, if wanted

## ClassDocumenter.add_directive_header#if:not self.doc_as_attr and self.options.show_inheritance/if:inspect.getorigbases(self.object)/assign:bases {lead}
A subclass of generic types
refs: PEP-560 <https://peps.python.org/pep-0560/>

## ClassDocumenter.add_directive_header#if:not self.doc_as_attr and self.options.show_inheritance/if:inspect.getorigbases(self.object)/elif:hasattr(self.object, '__bases__') and len(self.object.__bases__)/assign:bases {lead}
A normal class

## ClassDocumenter.get_object_members#if:not want_all/assign:selected {lead}
specific members given

## ClassDocumenter.get_doc#if:self.doc_as_attr/assign:comment {lead}
Don't show the docstring of the class when it is an alias.

## ClassDocumenter.get_doc#if:classdoc_from in ('both', 'init') {lead}
for classes, what the "docstring" is can be controlled via a
config value; the default is only the class docstring

## ClassDocumenter.get_doc#if:classdoc_from in ('both', 'init')/if:initdocstring is not None and (initdocstring == object.__init__.__doc__ or initdocstring.strip() == object.__init__.__doc__) {lead~1}
for new-style classes, no __init__ means default __init__

## ClassDocumenter.get_doc#if:classdoc_from in ('both', 'init')/if:initdocstring is not None and (initdocstring == object.__init__.__doc__ or initdocstring.strip() == object.__init__.__doc__) {lead~2}
for pypy

## ClassDocumenter.get_doc#if:classdoc_from in ('both', 'init')/if:initdocstring is not None and (initdocstring == object.__init__.__doc__ or initdocstring.strip() == object.__init__.__doc__) {trail}
for !pypy

## ClassDocumenter.get_doc#if:classdoc_from in ('both', 'init')/if:not initdocstring/assign:__new__ {lead}
try __new__

## ClassDocumenter.get_doc#if:classdoc_from in ('both', 'init')/if:not initdocstring/if:initdocstring is not None and (initdocstring == object.__new__.__doc__ or initdocstring.strip() == object.__new__.__doc__) {lead~1}
for new-style classes, no __new__ means default __new__

## ClassDocumenter.get_doc#if:classdoc_from in ('both', 'init')/if:not initdocstring/if:initdocstring is not None and (initdocstring == object.__new__.__doc__ or initdocstring.strip() == object.__new__.__doc__) {lead~2}
for pypy

## ClassDocumenter.get_doc#if:classdoc_from in ('both', 'init')/if:not initdocstring/if:initdocstring is not None and (initdocstring == object.__new__.__doc__ or initdocstring.strip() == object.__new__.__doc__) {trail}
for !pypy

## ClassDocumenter.analyzer {lead}
override analyzer to obtain doccomment around its definition.

## ClassDocumenter.add_content#if:self.doc_as_attr and not self.get_variable_comment()/try/except:AttributeError/pass {trail}
Invalid class object is passed.

## ClassDocumenter.generate#return {lead}
Do not pass real_modname and use the name from the __module__
attribute of the class.
If a class gets imported into the module real_modname
the analyzer won't find the source of the class, if
it looks in real_modname.

## ExceptionDocumenter {doc}

    Specialized ClassDocumenter subclass for exceptions.
    

## ExceptionDocumenter.priority {lead}
needs a higher priority than ClassDocumenter

## DataDocumenterMixinBase.config {lead}
define types of instance variables

## DataDocumenterMixinBase.should_suppress_directive_header {doc}
Check directive header should be suppressed.

## DataDocumenterMixinBase.should_suppress_value_header {doc}
Check :value: header should be suppressed.

## DataDocumenterMixinBase.update_content {doc}
Update docstring, for example with TypeVar variance.

## GenericAliasMixin {doc}

    Mixin for DataDocumenter and AttributeDocumenter to provide the feature for
    supporting GenericAliases.
    

## UninitializedGlobalVariableMixin {doc}

    Mixin for DataDocumenter to provide the feature for supporting uninitialized
    (type annotation only) global variables.
    

## UninitializedGlobalVariableMixin.import_object#try/except:ImportError/try {lead}
annotation only instance variable (PEP-526)

## DataDocumenter {doc}

    Specialized Documenter subclass for data items.
    

## DataDocumenter.update_annotations {doc}
Update __annotations__ to support type_comment and so on.

## DataDocumenter.add_directive_header#if:self.options.annotation is SUPPRESS or self.should_suppress_directive_header()/else/if:self.config.autodoc_typehints != 'none'/assign:annotations {lead}
obtain annotation for this data

## DataDocumenter.get_doc#assign:comment {lead}
Check the variable has a docstring-comment

## DataDocumenter.analyzer {lead}
Disable analyzing variable comment on Documenter.add_content() to control it on
DataDocumenter.add_content()

## MethodDocumenter {doc}

    Specialized Documenter subclass for methods (normal, static and class).
    

## MethodDocumenter.priority {trail}
must be more than FunctionDocumenter

## MethodDocumenter.import_object#assign:obj {lead}
to distinguish classmethod/staticmethod

## MethodDocumenter.import_object#if:inspect.isclassmethod(obj) or inspect.isstaticmethod(obj, cls=self.parent, name=self.object_name)/assign:self.member_order {lead}
document class and static members before ordinary ones

## MethodDocumenter.format_args#try/if:self.object == object.__init__ and self.parent != object/assign:args {lead}
Classes not having own __init__() method are shown as no arguments.

Note: The signature of object.__init__() is (self, /, *args, **kwargs).
      But it makes users confused.

## MethodDocumenter.format_args#if:self.config.strip_signature_backslash/assign:args {lead}
escape backslashes for reST

## MethodDocumenter.format_signature#if:self.analyzer and '.'.join(self.objpath) in self.analyzer.overloads and self.config.autodoc_typehints != 'none'/assign:overloaded {lead}
Use signatures for overloaded methods instead of the implementation method.

## MethodDocumenter.format_signature#if:inspect.is_singledispatch_method(meth)/for:typ, func in meth.dispatcher.registry.items() {lead}
append signature of singledispatch'ed functions

## MethodDocumenter.format_signature#if:inspect.is_singledispatch_method(meth)/for:typ, func in meth.dispatcher.registry.items()/if:typ is object/pass {trail}
default implementation. skipped.

## MethodDocumenter.merge_default_value {doc}
Merge default values of actual implementation to the overload variants.

## MethodDocumenter.annotate_to_first_argument {doc}
Annotate type hint to the first argument of function if needed.

## MethodDocumenter.annotate_to_first_argument#if:params[1].annotation is Parameter.empty/try/except:(AttributeError, TypeError)/return {lead}
failed to update signature (ex. built-in or extension types)

## MethodDocumenter.get_doc#if:self._new_docstrings is not None/return {lead}
docstring already returned previously, then modified by
`DocstringSignatureMixin`.  Just return the previously-computed
result, so that we don't lose the processing done by
`DocstringSignatureMixin`.

## MethodDocumenter.get_doc#if:self.objpath[-1] == '__init__'/if:docstring is not None and (docstring == object.__init__.__doc__ or docstring.strip() == object.__init__.__doc__) {lead}
for pypy

## MethodDocumenter.get_doc#if:self.objpath[-1] == '__init__'/if:docstring is not None and (docstring == object.__init__.__doc__ or docstring.strip() == object.__init__.__doc__) {trail}
for !pypy

## MethodDocumenter.get_doc#if:self.objpath[-1] == '__init__'/elif:self.objpath[-1] == '__new__'/if:docstring is not None and (docstring == object.__new__.__doc__ or docstring.strip() == object.__new__.__doc__) {lead}
for pypy

## MethodDocumenter.get_doc#if:self.objpath[-1] == '__init__'/elif:self.objpath[-1] == '__new__'/if:docstring is not None and (docstring == object.__new__.__doc__ or docstring.strip() == object.__new__.__doc__) {trail}
for !pypy

## NonDataDescriptorMixin {doc}

    Mixin for AttributeDocumenter to provide the feature for supporting non
    data-descriptors.

    .. note:: This mix-in must be inherited after other mix-ins.  Otherwise, docstring
              and :value: header will be suppressed unexpectedly.
    

## NonDataDescriptorMixin.get_doc#if:getattr(self, 'non_data_descriptor', False)/return {lead}
the docstring of non datadescriptor is very probably the wrong thing
to display

## SlotsMixin {doc}

    Mixin for AttributeDocumenter to provide the feature for supporting __slots__.
    

## SlotsMixin.isslotsattribute {doc}
Check the subject is an attribute in __slots__.

## RuntimeInstanceAttributeMixin {doc}

    Mixin for AttributeDocumenter to provide the feature for supporting runtime
    instance attributes (that are defined in __init__() methods with doc-comments).

    Example:

        class Foo:
            def __init__(self):
                self.attr = None  #: This is a target of this mix-in.
    

## RuntimeInstanceAttributeMixin.is_runtime_instance_attribute {doc}
Check the subject is an attribute defined in __init__().

## RuntimeInstanceAttributeMixin.is_runtime_instance_attribute#if:self.get_attribute_comment(parent, self.objpath[-1]) {lead}
An instance variable defined in __init__().

## RuntimeInstanceAttributeMixin.is_runtime_instance_attribute_not_commented {doc}
Check the subject is an attribute defined in __init__() without comment.

## RuntimeInstanceAttributeMixin.import_object {doc}
Check the existence of runtime instance attribute after failing to import the
        attribute.

## UninitializedInstanceAttributeMixin {doc}

    Mixin for AttributeDocumenter to provide the feature for supporting uninitialized
    instance attributes (PEP-526 styled, annotation only attributes).

    Example:

        class Foo:
            attr: int  #: This is a target of this mix-in.
    

## UninitializedInstanceAttributeMixin.is_uninitialized_instance_attribute {doc}
Check the subject is an annotation only attribute.

## UninitializedInstanceAttributeMixin.import_object {doc}
Check the exisitence of uninitialized instance attribute when failed to import
        the attribute.

## AttributeDocumenter {doc}

    Specialized Documenter subclass for attributes.
    

## AttributeDocumenter.priority {lead}
must be higher than the MethodDocumenter, else it will recognize
some non-data descriptors as methods

## AttributeDocumenter.update_annotations {doc}
Update __annotations__ to support type_comment and so on.

## AttributeDocumenter.update_annotations#try/except:(AttributeError, TypeError)/pass {lead}
Failed to set __annotations__ (built-in, extensions, etc.)

## AttributeDocumenter.add_directive_header#if:self.options.annotation is SUPPRESS or self.should_suppress_directive_header()/else/if:self.config.autodoc_typehints != 'none'/assign:annotations {lead}
obtain type annotation for this attribute

## AttributeDocumenter.get_doc#assign:comment {lead}
Check the attribute has a docstring-comment

## AttributeDocumenter.get_doc#try/assign:orig {lead}
Disable `autodoc_inherit_docstring` temporarily to avoid to obtain
a docstring from the value which descriptor returns unexpectedly.
ref: https://github.com/sphinx-doc/sphinx/issues/7805

## AttributeDocumenter.analyzer {lead}
Disable analyzing attribute comment on Documenter.add_content() to control it on
AttributeDocumenter.add_content()

## PropertyDocumenter {doc}

    Specialized Documenter subclass for properties.
    

## PropertyDocumenter.priority {lead}
before AttributeDocumenter

## PropertyDocumenter.import_object {doc}
Check the exisitence of uninitialized instance attribute when failed to import
        the attribute.

## PropertyDocumenter.format_args#call:self.env.app.emit {lead}
update the annotations of the property getter

## PropertyDocumenter.format_args#return {lead}
correctly format the arguments for a property

## PropertyDocumenter._get_property_getter#if:safe_getattr(self.object, 'fget', None) {trail}
property

## PropertyDocumenter._get_property_getter#if:safe_getattr(self.object, 'func', None) {trail}
cached_property

## autodoc_attrgetter {doc}
Alternative getattr() for types
