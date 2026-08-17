---
style: numpy
---

## <module> {doc}

This class is defined to override standard pickle functionality

The goals of it follow:
-Serialize lambdas and nested functions to compiled byte code
-Deal with main module correctly
-Deal with other non-serializable objects

It does not include an unpickler, as standard python unpickling suffices.

This module was extracted from the `cloud` package, developed by `PiCloud, Inc.
<https://web.archive.org/web/20140626004012/http://www.picloud.com/>`_.

Copyright (c) 2012, Regents of the University of California.
Copyright (c) 2009 `PiCloud, Inc. <https://web.archive.org/web/20140626004012/http://www.picloud.com/>`_.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:
    * Redistributions of source code must retain the above copyright
      notice, this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright
      notice, this list of conditions and the following disclaimer in the
      documentation and/or other materials provided with the distribution.
    * Neither the name of the University of California, Berkeley nor the
      names of its contributors may be used to endorse or promote
      products derived from this software without specific prior written
      permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED
TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR
PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF
LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING
NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.


## DEFAULT_PROTOCOL {lead}
cloudpickle is meant for inter process communication: we expect all
communicating processes to run the same Python version hence we favor
communication speed over compatibility:

## _dynamic_modules_globals {lead}
Container for the global namespace to ensure consistent unpickling of
functions defined in dynamic modules (modules not registed in sys.modules).

## _DynamicModuleFuncGlobals {doc}
Global variables referenced by a function defined in a dynamic module

    To avoid leaking references we store such context in a WeakValueDictionary
    instance.  However instances of python builtin types such as dict cannot
    be used directly as values in such a construct, hence the need for a
    derived class.
    

## _make_cell_set_template_code {doc}
Get the Python compiler to emit LOAD_FAST(arg); STORE_DEREF

    Notes
    -----
    In Python 3, we could use an easier function:

    .. code-block:: python

       def f():
           cell = None

           def _stub(value):
               nonlocal cell
               cell = value

           return _stub

        _cell_set_template_code = f()

    This function is _only_ a LOAD_FAST(arg); STORE_DEREF, but that is
    invalid syntax on Python 2. If we use this function we also don't need
    to do the weird freevars/cellvars swap below
    

## _make_cell_set_template_code.inner#expr:lambda: cell {trail}
make ``cell`` a closure so that we get a STORE_DEREF

## _make_cell_set_template_code#if:not PY3 {lead}
NOTE: we are marking the cell variable as a free variable intentionally
so that we simulate an inner function instead of the outer function. This
is what gives us the ``nonlocal`` behavior in a Python 2 compatible way.

## _make_cell_set_template_code#if:not PY3/return/arg:co.co_cellvars {trail}
this is the trickery

## _make_cell_set_template_code#if:not PY3/else/return/arg:co.co_cellvars {trail}
this is the trickery

## cell_set {doc}
Set the value of a closure cell.
    

## STORE_GLOBAL {lead}
relevant opcodes

## _get_dict_new {lead}
NOTE: These need to be module globals so that they're pickleable as globals.

## _BUILTIN_TYPE_CONSTRUCTORS {lead}
Pre-defined set of builtin_function_or_method instances that can be
serialized.

## _walk_global_ops~1 {doc}

        Yield (opcode, argument number) tuples for all
        global-referencing instructions in *code*.
        

## _walk_global_ops~2 {doc}

        Yield (opcode, argument number) tuples for all
        global-referencing instructions in *code*.
        

## CloudPickler.modules {lead}
set of modules to unpickle

## CloudPickler.globals_ref {lead}
map ids to dictionary. used to ensure that functions can share global env

## CloudPickler.save_module {doc}

        Save a module as an import
        

## CloudPickler.save_codeobject {doc}

        Save a code object
        

## CloudPickler.save_function {doc}
 Registered with the dispatch to handle all function types.

        Determines what kind of function obj is (e.g. lambda, defined at
        interactive prompt, etc) and handles the pickling appropriately.
        

## CloudPickler.save_function#try~1/except:TypeError/assign:should_special_case {lead}
Methods of builtin types aren't hashable in python 2.

## CloudPickler.save_function#if:should_special_case/return {lead}
We keep a special-cased cache of built-in type constructors at
global scope, because these functions are structured very
differently in different python versions and implementations (for
example, they're instances of types.BuiltinFunctionType in
CPython, but they're ordinary types.FunctionType instances in
PyPy).

If the function we've received is in that cache, we just
serialize it as a lookup into the cache.

## CloudPickler.save_function#try~2/assign:modname {lead}
whichmodule() could fail, see
https://bitbucket.org/gutworth/six/issues/63/importing-six-breaks-pickling

## CloudPickler.save_function#try~3 {lead}
print('which gives %s %s %s' % (modname, obj, name))

## CloudPickler.save_function#try~3/except:KeyError/assign:modname {lead}
eval'd items such as namedtuple give invalid items for their function __module__

## CloudPickler.save_function#if:not hasattr(obj, '__code__') {lead}
a builtin_function_or_method which comes in as an attribute of some
object (e.g., itertools.chain.from_iterable) will end
up with modname "__main__" and so end up here. But these functions
have no __code__ attribute in CPython, so the handling for
user-defined functions below will fail.
So we pickle them here using save_reduce; have to do it differently
for different python versions.

## CloudPickler.save_function#if:islambda(obj) or getattr(obj.__code__, 'co_filename', None) == '<stdin>' or themodule is None {lead}
if func is lambda, def'ed at prompt, is in main, or is nested, then
we'll pickle the actual function object rather than simply saving a
reference (as is done in default pickler), via save_function_tuple.

## CloudPickler.save_function#if:islambda(obj) or getattr(obj.__code__, 'co_filename', None) == '<stdin>' or themodule is None/else/if:lookedup_by_name is None or lookedup_by_name is not obj {lead}
func is nested

## CloudPickler.save_function#if:obj.__dict__/call:self.save~1 {lead}
essentially save_reduce, but workaround needed to avoid recursion

## CloudPickler._save_subimports {doc}

        Ensure de-pickler imports any package child-modules that
        are needed by the function
        

## CloudPickler._save_subimports#for:x in top_level_dependencies {lead}
check if any known dependency is an imported package

## CloudPickler._save_subimports#for:x in top_level_dependencies/if:isinstance(x, types.ModuleType) and hasattr(x, '__package__') and x.__package__/assign:prefix {lead}
check if the package has any currently loaded sub-imports

## CloudPickler._save_subimports#for:x in top_level_dependencies/if:isinstance(x, types.ModuleType) and hasattr(x, '__package__') and x.__package__/for:name in list(sys.modules) {lead}
A concurrent thread could mutate sys.modules,
make sure we iterate over a copy to avoid exceptions

## CloudPickler._save_subimports#for:x in top_level_dependencies/if:isinstance(x, types.ModuleType) and hasattr(x, '__package__') and x.__package__/for:name in list(sys.modules)/if:name is not None and name.startswith(prefix) {lead}
Older versions of pytest will add a "None" module to sys.modules.

## CloudPickler._save_subimports#for:x in top_level_dependencies/if:isinstance(x, types.ModuleType) and hasattr(x, '__package__') and x.__package__/for:name in list(sys.modules)/if:name is not None and name.startswith(prefix)/assign:tokens {lead}
check whether the function can address the sub-module

## CloudPickler._save_subimports#for:x in top_level_dependencies/if:isinstance(x, types.ModuleType) and hasattr(x, '__package__') and x.__package__/for:name in list(sys.modules)/if:name is not None and name.startswith(prefix)/if:not tokens - set(code.co_names)/call:self.save {lead}
ensure unpickler executes this import

## CloudPickler._save_subimports#for:x in top_level_dependencies/if:isinstance(x, types.ModuleType) and hasattr(x, '__package__') and x.__package__/for:name in list(sys.modules)/if:name is not None and name.startswith(prefix)/if:not tokens - set(code.co_names)/call:self.write {lead}
then discards the reference to it

## CloudPickler.save_dynamic_class {doc}

        Save a class that can't be stored as module global.

        This method is used to serialize classes that are defined inside
        functions, or that otherwise can't be serialized as attribute lookups
        from global modules.
        

## CloudPickler.save_dynamic_class#assign:clsdict/arg:obj.__dict__ {trail}
copy dict proxy to a dict

## CloudPickler.save_dynamic_class#if:"_abc_impl" in clsdict {lead}
For ABCMeta in python3.7+, remove _abc_impl as it is not picklable.
This is a fix which breaks the cache but this only makes the first
calls to issubclass slower.

## CloudPickler.save_dynamic_class#assign:type_kwargs {lead}
On PyPy, __doc__ is a readonly attribute, so we need to include it in
the initial skeleton class.  This is safe because we know that the
doc can't participate in a cycle with the original class.

## CloudPickler.save_dynamic_class#assign:__dict__ {lead}
If type overrides __dict__ as a property, include it in the type kwargs.
In Python 2, we can't set this attribute after construction.

## CloudPickler.save_dynamic_class#call:save~1 {lead~1}
We write pickle instructions explicitly here to handle the
possibility that the type object participates in a cycle with its own
__dict__. We first write an empty "skeleton" version of the class and
memoize it before writing the class' __dict__ itself. We then write
instructions to "rehydrate" the skeleton class by restoring the
attributes from the __dict__.

A type can appear in a cycle with its __dict__ if an instance of the
type appears in the type's __dict__ (which happens for the stdlib
Enum class), or if the type defines methods that close over the name
of the type, (which is common for Python 2-style super() calls).

## CloudPickler.save_dynamic_class#call:save~1 {lead~2}
Push the rehydration function.

## CloudPickler.save_dynamic_class#call:write~1 {lead}
Mark the start of the args tuple for the rehydration function.

## CloudPickler.save_dynamic_class#assign:tp {lead}
Create and memoize an skeleton class with obj's name and bases.

## CloudPickler.save_dynamic_class#call:save~2 {lead}
Now save the rest of obj's __dict__. Any references to obj
encountered while saving will point to the skeleton class.

## CloudPickler.save_dynamic_class#call:write~2 {lead}
Write a tuple of (skeleton_class, clsdict).

## CloudPickler.save_dynamic_class#call:write~3 {lead}
Call _rehydrate_skeleton_class(skeleton_class, clsdict)

## CloudPickler.save_function_tuple {doc}
  Pickles an actual func object.

        A func comprises: code, globals, defaults, closure, and dict.  We
        extract and save these, injecting reducing functions at certain points
        to recreate the func object.  Keep in mind that some of these pieces
        can contain a ref to the func itself.  Thus, a naive save on these
        pieces could trigger an infinite loop of save's.  To get around that,
        we first create a skeleton func object using just the code (this is
        safe, since this won't contain a ref to the func), and memoize it as
        soon as it's created.  The other stuff can then be filled in later.
        

## CloudPickler.save_function_tuple#call:save~1/arg:_fill_function {trail}
skeleton function updater

## CloudPickler.save_function_tuple#call:write~1/arg:pickle.MARK {trail}
beginning of tuple that _fill_function expects

## CloudPickler.save_function_tuple#call:save~2 {lead}
create a skeleton function object and memoize it

## CloudPickler.save_function_tuple#assign:state {lead}
save the rest of the func data needed by _fill_function

## CloudPickler.save_function_tuple#call:write~4/arg:pickle.REDUCE {trail}
applies _fill_function on the tuple

## CloudPickler.extract_code_globals {doc}

        Find all globals names read or written to by codeblock co
        

## CloudPickler.extract_code_globals#if:out_names is None/try/except:AttributeError/assign:out_names {lead}
PyPy "builtin-code" object

## CloudPickler.extract_code_globals#if:out_names is None/try/else/if:co.co_consts {lead}
see if nested function have any global refs

## CloudPickler.extract_func_data {doc}

        Turn the function into a tuple of data necessary to recreate it:
            code, globals, defaults, closure_values, dict
        

## CloudPickler.extract_func_data#assign:func_global_refs {lead}
extract all global ref's

## CloudPickler.extract_func_data#assign:f_globals {lead}
process all variables referenced by global environment

## CloudPickler.extract_func_data#assign:defaults {lead}
defaults requires no processing

## CloudPickler.extract_func_data#assign:closure {lead}
process closure

## CloudPickler.extract_func_data#assign:dct {lead}
save the dict

## CloudPickler.extract_func_data#if:base_globals is None/if:hasattr(func, '__module__') and func.__module__ is not None {lead}
For functions defined in a well behaved module use
vars(func.__module__) for base_globals. This is necessary to
share the global variables across multiple pickled functions from
this module.

## CloudPickler.save_global {doc}

        Save a "global".

        The name of this method is somewhat misleading: all types get
        dispatched here.
        

## CloudPickler.save_instancemethod#if:obj.__self__ is None {lead}
Memoization rarely is ever useful due to python bounding

## CloudPickler.save_inst {doc}
Inner logic to save instance. Based off pickle.save_inst

## CloudPickler.save_inst#assign:f {lead}
Try the dispatch table (pickle module doesn't do it)

## CloudPickler.save_inst#if:f/call:f/arg:self {trail}
Call unbound method with explicit self

## CloudPickler.save_inst#if:hasattr(obj, '__getinitargs__')/call:len/arg:args {trail}
XXX Assert it's a sequence

## CloudPickler.save_property#call:self.save_reduce {lead}
properties not correctly saved in python

## CloudPickler.save_itemgetter {doc}
itemgetter serializer (needed for namedtuple support)

## CloudPickler.save_attrgetter {doc}
attrgetter serializer

## CloudPickler.save_file {doc}
Save a file

## CloudPickler.save_file#try~1/import:StringIO {trail}
we can't use cStringIO as it lacks the name attribute

## CloudPickler.save_file#try~2/assign:curloc {lead}
Read the whole file

## CloudPickler#try {trail}
Python 2

## CloudPickler#try/except:NameError {trail}
Python 3

## CloudPickler.inject_addons {doc}
Plug in system. Register additional pickling functions if modules already loaded

## is_tornado_coroutine {lead}
Tornado support

## is_tornado_coroutine {doc}

    Return whether *func* is a Tornado coroutine function.
    Running coroutines are not supported.
    

## is_tornado_coroutine#if:not hasattr(gen, "is_coroutine_function")/return {lead}
Tornado version is too old

## dump {lead}
Shorthands for legacy support

## dump {doc}
Serialize obj as bytes streamed into file

    protocol defaults to cloudpickle.DEFAULT_PROTOCOL which is an alias to
    pickle.HIGHEST_PROTOCOL. This setting favors maximum communication speed
    between processes running the same Python version.

    Set protocol=pickle.DEFAULT_PROTOCOL instead if you need to ensure
    compatibility with older versions of Python.
    

## dumps {doc}
Serialize obj as a string of bytes allocated in memory

    protocol defaults to cloudpickle.DEFAULT_PROTOCOL which is an alias to
    pickle.HIGHEST_PROTOCOL. This setting favors maximum communication speed
    between processes running the same Python version.

    Set protocol=pickle.DEFAULT_PROTOCOL instead if you need to ensure
    compatibility with older versions of Python.
    

## load {lead}
including pickles unloading functions in this namespace

## subimport {lead}
hack for __import__ not working as desired

## _restore_attr {lead}
restores function attributes

## _modules_to_main {doc}
Force every module in modList to be placed into main

## _genpartial {lead}
object generators:

## _get_cell_contents#try/except:ValueError/return {lead}
sentinel used by ``_fill_function`` which will leave the cell empty

## instance {doc}
Create a new instance of a class.

    Parameters
    ----------
    cls : type
        The class to create an instance of.

    Returns
    -------
    instance : cls
        A new instance of ``cls``.
    

## _empty_cell_value {doc}
sentinel for empty closures
    

## _fill_function {doc}
Fills in the rest of function data into the skeleton function object

    The skeleton itself is create by _make_skel_func().
    

## _fill_function#if:len(args) == 2/elif:len(args) == 5/assign:func {lead}
Backwards compat for cloudpickle v0.4.0, after which the `module`
argument was introduced

## _fill_function#if:len(args) == 2/elif:len(args) == 6/assign:func {lead}
Backwards compat for cloudpickle v0.4.1, after which the function
state was passed as a dict to the _fill_function it-self.

## _fill_function#for:k, v in state['globals'].items() {lead}
Only set global variables that do not exist.

## _make_empty_cell#if:False/assign:cell {lead}
trick the compiler into creating an empty cell in our lambda

## _make_skel_func {doc}
 Creates a skeleton function object that contains just the provided
        code and the correct number of cells in func_closure.  All other
        func attributes (e.g. func_globals) are empty.
    

## _make_skel_func#if:base_globals is None/elif:isinstance(base_globals, str)/try/assign:base_globals {lead}
First try to reuse the globals from the module containing the
function. If it is not possible to retrieve it, fallback to an
empty dictionary.

## _rehydrate_skeleton_class {doc}
Put attributes from `class_dict` back on `skeleton_class`.

    See CloudPickler.save_dynamic_class for more info.
    

## _is_dynamic {doc}

    Return True if the module is special module that cannot be imported by its
    name.
    

## _is_dynamic#if:hasattr(module, '__file__') {lead}
Quick check: module that have __file__ attribute are not dynamic modules.

## _is_dynamic#if:hasattr(module, '__spec__')/else/import:imp {lead}
Backward compat for Python 2
