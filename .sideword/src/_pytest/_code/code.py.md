---
style: sphinx
---

## Code {doc}
 wrapper around Python code objects 

## Code.path {doc}
 return a path object pointing to source code (note that it
        might not point to an actually existing file). 

## Code.path#try/if:not p.check() {lead}
maybe don't try this checking

## Code.path#try/except:OSError/assign:p {lead}
XXX maybe try harder like the weird logic
in the standard lib [linecache.updatecache] does?

## Code.fullsource {doc}
 return a _pytest._code.Source object for the full source file of the code
        

## Code.source {doc}
 return a _pytest._code.Source object for the code object's source only
        

## Code.source#import:_pytest._code {lead}
return source only for that part of code

## Code.getargs {doc}
 return a tuple with the argument names for the code object

            if 'var' is set True also return the names of the variable and
            keyword arguments when present
        

## Code.getargs#assign:raw {lead}
handfull shortcut for getting args

## Frame {doc}
Wrapper around a Python frame holding f_locals and f_globals
    in which expressions can be evaluated.

## Frame.statement {doc}
 statement this frame is at 

## Frame.eval {doc}
 evaluate 'code' in the frame

            'vars' are optional additional local variables

            returns the result of the evaluation
        

## Frame.exec_ {doc}
 exec 'code' in the frame

            'vars' are optiona; additional local variables
        

## Frame.repr {doc}
 return a 'safe' (non-recursive, one-line) string repr for 'object'
        

## Frame.getargs {doc}
 return a list of tuples (name, value) for all arguments

            if 'var' is set True also include the variable and keyword
            arguments when present
        

## Frame.getargs#for:arg in self.code.getargs(var)/try/except:KeyError/pass {trail}
this can occur when using Psyco

## TracebackEntry {doc}
 a single entry in a traceback 

## TracebackEntry.statement {doc}
 _pytest._code.Source object for the current statement 

## TracebackEntry.path {doc}
 path to the source code 

## TracebackEntry.getfirstlinesource#return {lead}
on Jython this firstlineno can be -1 apparently

## TracebackEntry.getsource {doc}
 return failing source code. 

## TracebackEntry.getsource#import:_pytest._code.source {lead}
we use the passed in astcache to not reparse asttrees
within exception info printing

## TracebackEntry.ishidden {doc}
 return True if the current frame has a var __tracebackhide__
            resolving to True.

            If __tracebackhide__ is a callable, it gets called with the
            ExceptionInfo instance and can decide whether to hide the traceback.

            mostly for internal use
        

## Traceback {doc}
 Traceback objects encapsulate and offer higher level
        access to Traceback entries.
    

## Traceback.__init__ {doc}
 initialize from given python traceback object and ExceptionInfo 

## Traceback.cut {doc}
 return a Traceback instance wrapping part of this Traceback

            by provding any combination of path, lineno and firstlineno, the
            first frame to start the to-be-returned traceback is determined

            this allows cutting the first part of a Traceback instance e.g.
            for formatting reasons (removing some uninteresting bits that deal
            with handling of the exception/traceback)
        

## Traceback.filter {doc}
 return a Traceback instance with certain items removed

            fn is a function that gets a single argument, a TracebackEntry
            instance, and should return True when the item should be added
            to the Traceback, False when not

            by default this removes all the TracebackEntries which are hidden
            (see ishidden() above)
        

## Traceback.getcrashentry {doc}
 return last non-hidden traceback entry that lead
        to the exception of a traceback.
        

## Traceback.recursionindex {doc}
 return the index of the frame/TracebackEntry where recursion
            originates if appropriate, None if no recursion occurred
        

## Traceback.recursionindex#for:i, entry in enumerate(self)/assign:key {lead}
id for the code.raw is needed to work around
the strange metaprogramming in the decorator lib from pypi
which generates code objects that have hash/value equality
XXX needs a test

## Traceback.recursionindex#for:i, entry in enumerate(self)/assign:values {lead}
print "checking for recursion at", key

## ExceptionInfo {doc}
 wraps sys.exc_info() objects and offers
        help for navigating the traceback.
    

## ExceptionInfo.from_current {doc}
returns an ExceptionInfo matching the current traceback

        .. warning::

            Experimental API


        :param exprinfo: a text string helping to determine if we should
                         strip ``AssertionError`` from the output, defaults
                         to the exception message/``__str__()``
        

## ExceptionInfo.for_later {doc}
return an unfilled ExceptionInfo
        

## ExceptionInfo.type {doc}
the exception class

## ExceptionInfo.value {doc}
the exception value

## ExceptionInfo.tb {doc}
the exception raw traceback

## ExceptionInfo.typename {doc}
the type name of the exception

## ExceptionInfo.traceback~1 {doc}
the traceback

## ExceptionInfo.exconly {doc}
 return the exception as a string

            when 'tryshort' resolves to True, and the exception is a
            _pytest._code._AssertionError, only the actual exception part of
            the exception representation is returned (so 'AssertionError: ' is
            removed from the beginning)
        

## ExceptionInfo.errisinstance {doc}
 return True if the exception is an instance of exc 

## ExceptionInfo.getrepr {doc}

        Return str()able representation of this exception info.

        :param bool showlocals:
            Show locals per traceback entry.
            Ignored if ``style=="native"``.

        :param str style: long|short|no|native traceback style

        :param bool abspath:
            If paths should be changed to absolute or left unchanged.

        :param bool tbfilter:
            Hide entries that contain a local variable ``__tracebackhide__==True``.
            Ignored if ``style=="native"``.

        :param bool funcargs:
            Show fixtures ("funcargs" for legacy purposes) per traceback entry.

        :param bool truncate_locals:
            With ``showlocals==True``, make sure locals can be safely represented as strings.

        :param bool chain: if chained exceptions in Python 3 should be shown.

        .. versionchanged:: 3.9

            Added the ``chain`` parameter.
        

## ExceptionInfo.match {doc}

        Match the regular expression 'regexp' on the string representation of
        the exception. If it matches then True is returned (so that it is
        possible to write 'assert excinfo.match()'). If it doesn't match an
        AssertionError is raised.
        

## FormattedExcinfo {doc}
 presenting information about failing Functions and Generators. 

## FormattedExcinfo.flow_marker {lead}
for traceback entries

## FormattedExcinfo._getindent#try {lead}
figure out indent for given source

## FormattedExcinfo.get_source {doc}
 return formatted and marked up source lines. 

## FormattedExcinfo.get_exconly#assign:exlines {lead}
get the real exception information out

## FormattedExcinfo.repr_locals#if:self.showlocals/for:name in keys/if:name == "__builtins__"/else/if:self.truncate_locals {lead}
This formatting could all be handled by the
_repr() function, which is only reprlib.Repr in
disguise, so is very configurable.

## FormattedExcinfo.repr_locals#if:self.showlocals/for:name in keys/if:name == "__builtins__"/else/call:lines.append {lead}
if len(str_repr) < 70 or not isinstance(value,
                           (list, tuple, dict)):

## FormattedExcinfo.repr_locals#if:self.showlocals/for:name in keys/if:name == "__builtins__"/else/call:lines.append/arg:"%-10s = %s" % (name, str_repr) {post}
else:
   self._line("%-10s =\\" % (name,))
   # XXX
   pprint.pprint(value, stream=self.excinfowriter)

## FormattedExcinfo.repr_traceback_entry#if:source is None/else/assign:line_index {lead}
entry.getfirstlinesource() can be -1, should be 0 on jython

## FormattedExcinfo._truncate_recursive_traceback {doc}

        Truncate the given recursive traceback trying to find the starting point
        of the recursion.

        The detection is done by going through each traceback entry and finding the
        point in which the locals of the frame are equal to the locals of a previous frame (see ``recursionindex()``.

        Handle the situation where the recursion process might raise an exception (for example
        comparing numpy arrays using equality raises a TypeError), in which case we do our best to
        warn the user of the error and show a limited traceback.
        

## FormattedExcinfo.repr_excinfo#if:_PY2/else/while:e is not None and id(e) not in seen/if:excinfo/else/assign:reprtraceback {lead}
fallback to native repr if the exception doesn't have a traceback:
ExceptionInfo objects require a full traceback to work

## TerminalRepr.__unicode__#assign:io {lead}
FYI this is called from pytest-xdist's serialization of exception
information.

## ExceptionChainRepr.reprtraceback {lead}
reprcrash and reprtraceback of the outermost (the newest) exception
in the chain

## ReprTraceback.toterminal#for:i, entry in enumerate(self.reprentries) {lead}
the entries might have different styles

## ReprEntry.toterminal#if:self.style == "short"/return {lead}
tw.line("")

## ReprFileLocation.toterminal#assign:msg {lead}
filename and lineno output for each entry,
using an output format that most editors unterstand

## getrawcode {doc}
 return code object for given function. 

## <module>#if:PY35 {trail}
RecursionError introduced in 3.5

## _PLUGGY_DIR {lead}
relative paths that we use to filter traceback entries from appearing to the user;
see filter_traceback
note: if we need to add more paths than what we have now we should probably use a list
for better maintenance

## <module>#if:_PLUGGY_DIR.basename == "__init__.py" {lead}
pluggy is either a package or a single module depending on the version

## filter_traceback {doc}
Return True if a TracebackEntry instance should be removed from tracebacks:
    * dynamically generated code (no code to show up for it);
    * internal traceback from pytest or its internal libraries, py and pluggy.
    

## filter_traceback#assign:raw_filename {lead}
entry.path might sometimes return a str object when the entry
points to dynamically generated code
see https://bitbucket.org/pytest-dev/py/issues/71

## filter_traceback#assign:p {lead}
entry.path might point to a non-existing file, in which case it will
also return a str object. see #1133
