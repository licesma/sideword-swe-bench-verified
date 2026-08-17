---
style: plain
---

## <module> {doc}
Rewrite assertion AST to produce nice error messages

## <module>#if:hasattr(imp, "get_tag") {lead}
pytest caches rewritten pycs in __pycache__.

## AssertionRewritingHook {doc}
PEP302 Import hook which rewrites asserts.

## AssertionRewritingHook._writing_pyc {lead}
flag to guard against trying to rewrite a pyc file while we are already writing another pyc file,
which might result in infinite recursion (#3506)

## AssertionRewritingHook._imp_find_module {doc}
Indirection so we can mock calls to find_module originated from the hook during testing

## AssertionRewritingHook.find_module#if:path is not None/assign:path {lead}
Starting with Python 3.3, path is a _NamespacePath(), which
causes problems if not converted to list.

## AssertionRewritingHook.find_module#if:pth is None/if:tp == imp.PY_COMPILED/if:hasattr(imp, "source_from_cache")/try/except:ValueError/assign:fn {lead}
Python 3 doesn't like orphaned but still-importable
.pyc files.

## AssertionRewritingHook.find_module#if:pth is None/if:tp == imp.PY_COMPILED/elif:tp != imp.PY_SOURCE/return {lead}
Don't know what this is.

## AssertionRewritingHook.find_module#assign:write {lead}
The requested module looks like a test file, so rewrite it. This is
the most magical part of the process: load the source, rewrite the
asserts, and load the rewritten source. We also cache the rewritten
module code in a special pyc. We must be aware of the possibility of
concurrent pytest processes rewriting and loading pycs. To avoid
tricky race conditions, we maintain the following invariant: The
cached pyc is always a complete, valid pyc. Operations on it must be
atomic. POSIX's atomic rename comes in handy.

## AssertionRewritingHook.find_module#if:write/try/except:OSError/if:e == errno.EEXIST/pass {lead}
Either the __pycache__ directory already exists (the
common case) or it's blocked by a non-dir node. In the
latter case, we'll ignore it in _write_pyc.

## AssertionRewritingHook.find_module#if:write/try/except:OSError/if:e == errno.EEXIST/elif:e in [errno.ENOENT, errno.ENOTDIR]/assign:write {lead}
One of the path components was not a directory, likely
because we're in a zip file.

## AssertionRewritingHook.find_module#assign:co {lead}
Notice that even if we're in a read-only directory, I'm going
to check for a cached pyc. This may not be optimal...

## AssertionRewritingHook.find_module#if:co is None/if:co is None/return {lead}
Probably a SyntaxError in the test.

## AssertionRewritingHook._early_rewrite_bailout {doc}

        This is a fast way to get out of rewriting modules. Profiling has
        shown that the call to imp.find_module (inside of the find_module
        from this class) is a major slowdown, so, this method tries to
        filter what we're sure won't be rewritten before getting to it.
        

## AssertionRewritingHook._early_rewrite_bailout#if:self.session is not None and not self._session_paths_checked/for:path in self.session._initialpaths/assign:parts {lead}
Make something as c:/projects/my_project/path.py ->
    ['c:', 'projects', 'my_project', 'path.py']

## AssertionRewritingHook._early_rewrite_bailout#if:self.session is not None and not self._session_paths_checked/for:path in self.session._initialpaths/call:self._basenames_to_check_rewrite.add {lead}
add 'path' to basenames to be checked.

## AssertionRewritingHook._early_rewrite_bailout#assign:parts {lead}
Note: conftest already by default in _basenames_to_check_rewrite.

## AssertionRewritingHook._early_rewrite_bailout#assign:path {lead}
For matching the name it must be as if it was a filename.

## AssertionRewritingHook._early_rewrite_bailout#for:pat in self.fnpats/if:os.path.dirname(pat) {lead}
if the pattern contains subdirectories ("tests/**.py" for example) we can't bail out based
on the name alone because we need to match against the full path

## AssertionRewritingHook._should_rewrite#assign:fn {lead}
always rewrite conftest files

## AssertionRewritingHook._should_rewrite#for:pat in self.fnpats {lead}
modules not passed explicitly on the command line are only
rewritten if they match the naming convention for test files

## AssertionRewritingHook.mark_rewrite {doc}
Mark import names as needing to be rewritten.

        The named module or package as well as any nested modules will
        be rewritten on import.
        

## AssertionRewritingHook.load_module#if:name in sys.modules/assign:mod {lead}
If there is an existing module object named 'fullname' in
sys.modules, the loader must use that existing module. (Otherwise,
the reload() builtin will not work correctly.)

## AssertionRewritingHook.load_module#if:name in sys.modules/else/assign:mod {lead}
I wish I could just call imp.load_compiled here, but __file__ has to
be set properly. In Python 3.2+, this all would be handled correctly
by load_compiled.

## AssertionRewritingHook.load_module#try/assign:mod.__cached__ {lead}
Normally, this attribute is 3.2+.

## AssertionRewritingHook.load_module#try/assign:mod.__spec__ {lead}
Normally, this attribute is 3.4+

## AssertionRewritingHook._register_with_pkg_resources {doc}

        Ensure package resources can be loaded from this loader. May be called
        multiple times, as the operation is idempotent.
        

## AssertionRewritingHook._register_with_pkg_resources#try/expr:pkg_resources.__name__ {lead}
access an attribute in case a deferred importer is present

## AssertionRewritingHook._register_with_pkg_resources#call:pkg_resources.register_loader_type {lead}
Since pytest tests are always located in the file system, the
 DefaultProvider is appropriate.

## AssertionRewritingHook.get_data {doc}
Optional PEP302 get_data API.
        

## _write_pyc#try {lead}
Technically, we don't have to have the same pyc format as
(C)Python, since these "pycs" should never be seen by builtin
import. However, there's little reason deviate, and I hope
sometime to be able to use imp.load_compiled to load them. (See
the comment in load_module above.)

## _write_pyc#try/with:atomicwrites.atomic_write(pyc, mode="wb", overwrite=True)/assign:mtime {lead}
as of now, bytecode header expects 32-bit numbers for size and mtime (#4903)

## _write_pyc#try/with:atomicwrites.atomic_write(pyc, mode="wb", overwrite=True)/call:fp.write~2 {lead}
"<LL" stands for 2 unsigned longs, little-ending

## _write_pyc#try/except:EnvironmentError/return {lead}
we ignore any failure to write the cache file
there are many reasons, permission-denied, __pycache__ being a
file etc.

## _rewrite_test {doc}
Try to read and rewrite *fn* and return the code object.

## _rewrite_test#if:ASCII_IS_DEFAULT_ENCODING/assign:end1 {lead}
ASCII is the default encoding in Python 2. Without a coding
declaration, Python 2 will complain about any bytes in the file
outside the ASCII range. Sadly, this behavior does not extend to
compile() or ast.parse(), which prefer to interpret the bytes as
latin-1. (At least they properly handle explicit coding cookies.) To
preserve this error behavior, we could force ast.parse() to use ASCII
as the encoding by inserting a coding cookie. Unfortunately, that
messes up line numbers. Thus, we have to check ourselves if anything
is outside the ASCII range in the case no encoding is explicitly
declared. For more context, see issue #269. Yay for Python 3 which
gets this right.

## _rewrite_test#if:ASCII_IS_DEFAULT_ENCODING/if:not source.startswith(BOM_UTF8) and cookie_re.match(source[0:end1]) is None and cookie_re.match(source[end1 + 1 : end2]) is None/if:hasattr(state, "_indecode")/return {lead}
encodings imported us again, so don't rewrite.

## _rewrite_test#if:ASCII_IS_DEFAULT_ENCODING/if:not source.startswith(BOM_UTF8) and cookie_re.match(source[0:end1]) is None and cookie_re.match(source[end1 + 1 : end2]) is None/try/try/except:UnicodeDecodeError/return {lead}
Let it fail in real import.

## _rewrite_test#try~2/except:SyntaxError/call:state.trace {lead}
Let this pop up again in the real import.

## _rewrite_test#try~3/except:SyntaxError/call:state.trace {lead}
It's possible that this error is from some bug in the
assertion rewriting, but I don't know of a fast way to tell.

## _read_pyc {doc}
Possibly read a pytest pyc containing rewritten code.

    Return rewritten code if successful or None if not.
    

## _read_pyc#with:fp/if:len(data) != 12 or data[:4] != imp.get_magic() or struct.unpack("<LL", data[4:]) != (mtime & 0xFFFFFFFF, size & 0xFFFFFFFF) {lead}
Check for invalid or out of date pyc file.

## rewrite_asserts {doc}
Rewrite the assert statements in mod.

## _saferepr {doc}
Get a safe repr of an object for assertion error messages.

    The assertion formatting (util.format_explanation()) requires
    newlines to be escaped since they are a special character for it.
    Normally assertion.util.format_explanation() does this but for a
    custom repr it is possible to contain one of the special escape
    sequences, especially '\n{' and '\n}' are likely to be present in
    JSON reprs.

    

## _saferepr#if:isinstance(r, bytes) {lead}
only occurs in python2.x, repr must return text in python3+

## _saferepr#if:isinstance(r, bytes)/assign:r {lead}
Represent unprintable bytes as `\x##`

## _format_assertmsg {doc}
Format the custom assertion message given.

    For strings this simply replaces newlines with '\n~' so that
    util.format_explanation() will preserve them instead of escaping
    newlines.  For other objects saferepr() is used first.

    

## _format_assertmsg#assign:replaces {lead}
reprlib appears to have a bug which means that if a string
contains a newline it gets escaped, however if an object has a
.__repr__() which contains newlines it does not get escaped.
However in either case we want to preserve the newline.

## binop_map#key:ast.Mod {trail}
escaped for string formatting

## <module>#try {lead}
Python 3.5+ compatibility

## <module>#if:hasattr(ast, "NameConstant") {lead}
Python 3.4+ compatibility

## set_location {doc}
Set node location information recursively.

## AssertionRewriter {doc}
Assertion rewriting implementation.

    The main entrypoint is to call .run() with an ast.Module instance,
    this will then find all the assert statements and rewrite them to
    provide intermediate values and a detailed assertion error.  See
    http://pybites.blogspot.be/2011/07/behind-scenes-of-pytests-new-assertion.html
    for an overview of how this works.

    The entry point here is .run() which will iterate over all the
    statements in an ast.Module and for each ast.Assert statement it
    finds call .visit() with it.  Then .visit_Assert() takes over and
    is responsible for creating new ast statements to replace the
    original assert statement: it rewrites the test of an assertion
    to provide intermediate values and replace it with an if statement
    which raises an assertion error with a detailed explanation in
    case the expression is false.

    For this .visit_Assert() uses the visitor pattern to visit all the
    AST nodes of the ast.Assert.test field, each visit call returning
    an AST node and the corresponding explanation string.  During this
    state is kept in several instance attributes:

    :statements: All the AST statements which will replace the assert
       statement.

    :variables: This is populated by .variable() with each variable
       used by the statements so that they can all be set to None at
       the end of the statements.

    :variable_counter: Counter to create new unique variables needed
       by statements.  Variables are created using .variable() and
       have the form of "@py_assert0".

    :on_failure: The AST statements which will be executed if the
       assertion test fails.  This is the code which will construct
       the failure message and raises the AssertionError.

    :explanation_specifiers: A dict filled by .explanation_param()
       with %-formatting placeholders and their corresponding
       expressions to use in the building of an assertion message.
       This is used by .pop_format_context() to build a message.

    :stack: A stack of the explanation_specifiers dicts maintained by
       .push_format_context() and .pop_format_context() which allows
       to build another %-formatted string while already building one.

    This state is reset on every new assert statement visited and used
    by the other visitors.

    

## AssertionRewriter.run {doc}
Find all assert statements in *mod* and rewrite them.

## AssertionRewriter.run#if:not mod.body/return {lead}
Nothing to do.

## AssertionRewriter.run#assign:aliases {lead}
Insert some special imports at the top of the module but after any
docstrings and __future__ imports.

## AssertionRewriter.run#assign:nodes {lead}
Collect asserts.

## AssertionRewriter.run#while:nodes/for:name, field in ast.iter_fields(node)/if:isinstance(field, list)/for:i, child in enumerate(field)/if:isinstance(child, ast.Assert)/call:new.extend {lead}
Transform assert.

## AssertionRewriter.run#while:nodes/for:name, field in ast.iter_fields(node)/if:isinstance(field, list)/elif:isinstance(field, ast.AST) and not isinstance(field, ast.expr)/call:nodes.append {lead}
Don't recurse into expressions as they can't contain
asserts.

## AssertionRewriter.variable {doc}
Get a new variable.

## AssertionRewriter.variable#assign:name {lead}
Use a character invalid in python identifiers to avoid clashing.

## AssertionRewriter.assign {doc}
Give *expr* a name.

## AssertionRewriter.display {doc}
Call saferepr on the expression.

## AssertionRewriter.helper {doc}
Call a helper in this module.

## AssertionRewriter.builtin {doc}
Return the builtin called *name*.

## AssertionRewriter.explanation_param {doc}
Return a new named %-formatting placeholder for expr.

        This creates a %-formatting placeholder for expr in the
        current formatting context, e.g. ``%(py0)s``.  The placeholder
        and expr are placed in the current format context so that it
        can be used on the next call to .pop_format_context().

        

## AssertionRewriter.push_format_context {doc}
Create a new formatting context.

        The format context is used for when an explanation wants to
        have a variable value formatted in the assertion message.  In
        this case the value required can be added using
        .explanation_param().  Finally .pop_format_context() is used
        to format a string of %-formatted values as added by
        .explanation_param().

        

## AssertionRewriter.pop_format_context {doc}
Format the %-formatted string with current format context.

        The expl_expr should be an ast.Str instance constructed from
        the %-placeholders created by .explanation_param().  This will
        add the required code to format said string to .on_failure and
        return the ast.Name instance of the formatted string.

        

## AssertionRewriter.generic_visit {doc}
Handle expressions we don't have custom code for.

## AssertionRewriter.visit_Assert {doc}
Return the AST statements to replace the ast.Assert instance.

        This rewrites the test of an assertion to provide
        intermediate values and replace it with an if statement which
        raises an assertion error with a detailed explanation in case
        the expression is false.

        

## AssertionRewriter.visit_Assert#assign:top_condition, explanation {lead}
Rewrite assert into a bunch of statements.

## AssertionRewriter.visit_Assert#if:self.module_path is not None {lead}
If in a test module, check if directly asserting None, in order to warn [Issue #3191]

## AssertionRewriter.visit_Assert#assign:body {lead}
Create failure message.

## AssertionRewriter.visit_Assert#if:self.variables {lead}
Clear temporary variables by setting them to None.

## AssertionRewriter.visit_Assert#for:stmt in self.statements {lead}
Fix line numbers.

## AssertionRewriter.warn_about_none_ast {doc}

        Returns an AST issuing a warning if the value of node is `None`.
        This is used to warn the user when asserting a function that asserts
        internally already.
        See issue #3191 for more details.
        

## AssertionRewriter.warn_about_none_ast#assign:AST_NONE {lead}
Using parse because it is different between py2 and py3.

## AssertionRewriter.visit_Name#assign:locs {lead}
Display the repr of the name if it's a local variable or
_should_repr_global_name() thinks it's acceptable.

## AssertionRewriter.visit_BoolOp#for:i, v in enumerate(boolop.values) {lead}
Process each operand, short-circuting if needed.

## AssertionRewriter.visit_BoolOp#for:i, v in enumerate(boolop.values)/if:i/call:self.on_failure.append {lead}
cond is set in a prior loop iteration below

## AssertionRewriter.visit_Call_35 {doc}

        visit `ast.Call` nodes on Python3.5 and after
        

## AssertionRewriter.visit_Call_35#for:keyword in call.keywords/if:keyword.arg/else {trail}
**args have `arg` keywords with an .arg of None

## AssertionRewriter.visit_Starred#assign:res, expl {lead}
From Python 3.5, a Starred node can appear in a function call

## AssertionRewriter.visit_Call_legacy {doc}

        visit `ast.Call nodes on 3.4 and below`
        

## AssertionRewriter#if:sys.version_info >= (3, 5) {lead}
ast.Call signature changed on 3.5,
conditionally change  which methods is named
visit_Call depending on Python version

## AssertionRewriter.visit_Compare#assign:expl_call {lead}
Use pytest.assertion.util._reprcompare if that's available.
