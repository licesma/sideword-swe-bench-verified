---
style: sphinx
---

## Code {doc}
Wrapper around Python code objects.

## Code.__hash__ {lead}
Ignore type because of https://github.com/python/mypy/issues/4266.

## Code.path {doc}
Return a path object pointing to source code, or an ``str`` in
        case of ``OSError`` / non-existing file.

## Code.path#try/if:not p.exists() {lead}
maybe don't try this checking

## Code.path#try/except:OSError/return {lead}
XXX maybe try harder like the weird logic
in the standard lib [linecache.updatecache] does?

## Code.fullsource {doc}
Return a _pytest._code.Source object for the full source file of the code.

## Code.source {doc}
Return a _pytest._code.Source object for the code object's source only.

## Code.source#return {lead}
return source only for that part of code

## Code.getargs {doc}
Return a tuple with the argument names for the code object.

        If 'var' is set True also return the names of the variable and
        keyword arguments when present.
        

## Code.getargs#assign:raw {lead}
Handy shortcut for getting args.

## Frame {doc}
Wrapper around a Python frame holding f_locals and f_globals
    in which expressions can be evaluated.

## Frame.statement {doc}
Statement this frame is at.

## Frame.eval {doc}
Evaluate 'code' in the frame.

        'vars' are optional additional local variables.

        Returns the result of the evaluation.
        

## Frame.repr {doc}
Return a 'safe' (non-recursive, one-line) string repr for 'object'.

## Frame.getargs {doc}
Return a list of tuples (name, value) for all arguments.

        If 'var' is set True, also include the variable and keyword arguments
        when present.
        

## Frame.getargs#for:arg in self.code.getargs(var)/try/except:KeyError/pass {trail}
this can occur when using Psyco

## TracebackEntry {doc}
A single entry in a Traceback.

## TracebackEntry.statement {doc}
_pytest._code.Source object for the current statement.

## TracebackEntry.path {doc}
Path to the source code.

## TracebackEntry.locals {doc}
Locals of underlying frame.

## TracebackEntry.getsource {doc}
Return failing source code.

## TracebackEntry.getsource#assign:source {lead}
we use the passed in astcache to not reparse asttrees
within exception info printing

## TracebackEntry.ishidden {doc}
Return True if the current frame has a var __tracebackhide__
        resolving to True.

        If __tracebackhide__ is a callable, it gets called with the
        ExceptionInfo instance and can decide whether to hide the traceback.

        Mostly for internal use.
        

## TracebackEntry.ishidden#for:maybe_ns_dct in (self.frame.f_locals, self.frame.f_globals)/try {lead}
in normal cases, f_locals and f_globals are dictionaries
however via `exec(...)` / `eval(...)` they can be other types
(even incorrect types!).
as such, we suppress all exceptions while accessing __tracebackhide__

## TracebackEntry.__str__#return {lead}
This output does not quite match Python's repr for traceback entries,
but changing it to do so would break certain plugins.  See
https://github.com/pytest-dev/pytest/pull/7535/ for details.

## TracebackEntry.name {doc}
co_name of underlying code.

## Traceback {doc}
Traceback objects encapsulate and offer higher level access to Traceback entries.

## Traceback.__init__ {doc}
Initialize from given python traceback object and ExceptionInfo.

## Traceback.cut {doc}
Return a Traceback instance wrapping part of this Traceback.

        By providing any combination of path, lineno and firstlineno, the
        first frame to start the to-be-returned traceback is determined.

        This allows cutting the first part of a Traceback instance e.g.
        for formatting reasons (removing some uninteresting bits that deal
        with handling of the exception/traceback).
        

## Traceback.filter {doc}
Return a Traceback instance with certain items removed

        fn is a function that gets a single argument, a TracebackEntry
        instance, and should return True when the item should be added
        to the Traceback, False when not.

        By default this removes all the TracebackEntries which are hidden
        (see ishidden() above).
        

## Traceback.getcrashentry {doc}
Return last non-hidden traceback entry that lead to the exception of a traceback.

## Traceback.recursionindex {doc}
Return the index of the frame/TracebackEntry where recursion originates if
        appropriate, None if no recursion occurred.

## Traceback.recursionindex#for:i, entry in enumerate(self)/assign:key {lead}
id for the code.raw is needed to work around
the strange metaprogramming in the decorator lib from pypi
which generates code objects that have hash/value equality
XXX needs a test

## Traceback.recursionindex#for:i, entry in enumerate(self)/assign:values {lead}
print "checking for recursion at", key

## ExceptionInfo {doc}
Wraps sys.exc_info() objects and offers help for navigating the traceback.

## ExceptionInfo.from_exc_info {doc}
Return an ExceptionInfo for an existing exc_info tuple.

        .. warning::

            Experimental API

        :param exprinfo:
            A text string helping to determine if we should strip
            ``AssertionError`` from the output. Defaults to the exception
            message/``__str__()``.
        

## ExceptionInfo.from_current {doc}
Return an ExceptionInfo matching the current traceback.

        .. warning::

            Experimental API

        :param exprinfo:
            A text string helping to determine if we should strip
            ``AssertionError`` from the output. Defaults to the exception
            message/``__str__()``.
        

## ExceptionInfo.for_later {doc}
Return an unfilled ExceptionInfo.

## ExceptionInfo.fill_unfilled {doc}
Fill an unfilled ExceptionInfo created with ``for_later()``.

## ExceptionInfo.type {doc}
The exception class.

## ExceptionInfo.value {doc}
The exception value.

## ExceptionInfo.tb {doc}
The exception raw traceback.

## ExceptionInfo.typename {doc}
The type name of the exception.

## ExceptionInfo.traceback~1 {doc}
The traceback.

## ExceptionInfo.exconly {doc}
Return the exception as a string.

        When 'tryshort' resolves to True, and the exception is an
        AssertionError, only the actual exception part of the exception
        representation is returned (so 'AssertionError: ' is removed from
        the beginning).
        

## ExceptionInfo.errisinstance {doc}
Return True if the exception is an instance of exc.

        Consider using ``isinstance(excinfo.value, exc)`` instead.
        

## ExceptionInfo.getrepr {doc}
Return str()able representation of this exception info.

        :param bool showlocals:
            Show locals per traceback entry.
            Ignored if ``style=="native"``.

        :param str style:
            long|short|no|native|value traceback style.

        :param bool abspath:
            If paths should be changed to absolute or left unchanged.

        :param bool tbfilter:
            Hide entries that contain a local variable ``__tracebackhide__==True``.
            Ignored if ``style=="native"``.

        :param bool funcargs:
            Show fixtures ("funcargs" for legacy purposes) per traceback entry.

        :param bool truncate_locals:
            With ``showlocals==True``, make sure locals can be safely represented as strings.

        :param bool chain:
            If chained exceptions in Python 3 should be shown.

        .. versionchanged:: 3.9

            Added the ``chain`` parameter.
        

## ExceptionInfo.match {doc}
Check whether the regular expression `regexp` matches the string
        representation of the exception using :func:`python:re.search`.

        If it matches `True` is returned, otherwise an `AssertionError` is raised.
        

## ExceptionInfo.match#return {lead}
Return True to allow for "assert excinfo.match()".

## FormattedExcinfo {doc}
Presenting information about failing Functions and Generators.

## FormattedExcinfo.flow_marker {lead}
for traceback entries

## FormattedExcinfo._getindent#try {lead}
Figure out indent for the given source.

## FormattedExcinfo.get_source {doc}
Return formatted and marked up source lines.

## FormattedExcinfo.get_exconly#assign:exlines {lead}
Get the real exception information out.

## FormattedExcinfo.repr_locals#if:self.showlocals/for:name in keys/if:name == "__builtins__"/else/if:self.truncate_locals {lead}
This formatting could all be handled by the
_repr() function, which is only reprlib.Repr in
disguise, so is very configurable.

## FormattedExcinfo.repr_locals#if:self.showlocals/for:name in keys/if:name == "__builtins__"/else/call:lines.append {lead}
if len(str_repr) < 70 or not isinstance(value, (list, tuple, dict)):

## FormattedExcinfo.repr_locals#if:self.showlocals/for:name in keys/if:name == "__builtins__"/else/call:lines.append/arg:f"{name:<10} = {str_repr}" {post}
else:
   self._line("%-10s =\\" % (name,))
   # XXX
   pprint.pprint(value, stream=self.excinfowriter)

## FormattedExcinfo._truncate_recursive_traceback {doc}
Truncate the given recursive traceback trying to find the starting
        point of the recursion.

        The detection is done by going through each traceback entry and
        finding the point in which the locals of the frame are equal to the
        locals of a previous frame (see ``recursionindex()``).

        Handle the situation where the recursion process might raise an
        exception (for example comparing numpy arrays using equality raises a
        TypeError), in which case we do our best to warn the user of the
        error and show a limited traceback.
        

## FormattedExcinfo._truncate_recursive_traceback#try/except:Exception/assign:traceback {lead}
Type ignored because adding two instances of a List subtype
currently incorrectly has type List instead of the subtype.

## FormattedExcinfo.repr_excinfo#while:e is not None and id(e) not in seen/if:excinfo_/else/assign:reprtraceback {lead}
Fallback to native repr if the exception doesn't have a traceback:
ExceptionInfo objects require a full traceback to work.

## TerminalRepr.__str__#assign:io {lead}
FYI this is called from pytest-xdist's serialization of exception
information.

## ExceptionRepr#decorator:attr.s {lead}
This class is abstract -- only subclasses are instantiated.

## ExceptionRepr.reprcrash {lead}
Provided by subclasses.

## ExceptionChainRepr.reprtraceback {lead}
reprcrash and reprtraceback of the outermost (the newest) exception
in the chain.

## ReprTraceback.toterminal#for:i, entry in enumerate(self.reprentries) {lead}
The entries might have different styles.

## ReprEntry._write_entry_lines {doc}
Write the source code portions of a list of traceback entries with syntax highlighting.

        Usually entries are lines like these:

            "     x = 1"
            ">    assert x == 2"
            "E    assert 1 == 2"

        This function takes care of rendering the "source" portions of it (the lines without
        the "E" prefix) using syntax highlighting, taking care to not highlighting the ">"
        character, as doing so might break line continuations.
        

## ReprEntry._write_entry_lines#assign:fail_marker {lead}
separate indents and source lines that are not failures: we want to
highlight the code but not the indentation, which may contain markers
such as ">   assert 0"

## ReprEntry._write_entry_lines#for:index, line in enumerate(self.lines)/if:is_failure_line/call:failure_lines.extend {lead}
from this point on all lines are considered part of the failure

## ReprEntry._write_entry_lines#for:line in failure_lines {lead}
failure lines are always completely red and bold

## ReprFileLocation.toterminal#assign:msg {lead}
Filename and lineno output for each entry, using an output format
that most editors understand.

## getfslineno {doc}
Return source location (path, lineno) for the given object.

    If the source cannot be determined return ("", -1).

    The line number is 0-based.
    

## getfslineno#assign:obj {lead}
xxx let decorators etc specify a sane ordering
NOTE: this used to be done in _pytest.compat.getfslineno, initially added
      in 6ec13a2b9.  It ("place_as") appears to be something very custom.

## _PLUGGY_DIR {lead}
Relative paths that we use to filter traceback entries from appearing to the user;
see filter_traceback.
note: if we need to add more paths than what we have now we should probably use a list
for better maintenance.

## <module>#if:_PLUGGY_DIR.name == "__init__.py" {lead}
pluggy is either a package or a single module depending on the version

## filter_traceback {doc}
Return True if a TracebackEntry instance should be included in tracebacks.

    We hide traceback entries of:

    * dynamically generated code (no code to show up for it);
    * internal traceback from pytest or its internal libraries, py and pluggy.
    

## filter_traceback#assign:raw_filename {lead}
entry.path might sometimes return a str object when the entry
points to dynamically generated code.
See https://bitbucket.org/pytest-dev/py/issues/71.

## filter_traceback#assign:p {lead}
entry.path might point to a non-existing file, in which case it will
also return a str object. See #1133.
