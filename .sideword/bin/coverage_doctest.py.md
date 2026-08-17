---
style: plain
---

## <module>#try/except:ImportError/import:html.parser {lead}
It's html.parser in Python 3

## color_templates {lead}
Load color templates, duplicated from sympy/testing/runtests.py

## print_coverage {doc}
 Prints details (depending on verbose) of a module 

## print_coverage#if:verbose~2/if:not c/else/if:c_indirect_doctest/call:print_header {lead}
Use "# indirect doctest" in the docstring to
suppress this warning.

## _is_indirect {doc}
 Given string repr of doc and member checks if the member
    contains indirect documentation 

## _get_arg_list {doc}
 Given a function object, constructs a list of arguments
    and their defaults. Takes care of varargs and kwargs 

## _get_arg_list#assign:trunc {trail}
Sometimes argument length can be huge

## _get_arg_list#if:argspec.defaults {lead}
Now add the defaults

## _get_arg_list#call:arg_list.reverse~2 {lead}
Get the list in right order

## _get_arg_list#if:argspec.varargs {lead}
Add var args

## _get_arg_list#assign:arg_list~2 {lead}
Truncate long arguments

## _get_arg_list#assign:str_param {lead}
Construct the parameter string (enclosed in brackets)

## get_mod_name {doc}
 Gets a module name, given the path of file/dir and base
    dir of sympy 

## get_mod_name#assign:rel_path, ign {lead}
Remove the file extension

## get_mod_name#assign:file_module {lead}
Replace separators by . for module path

## find_sphinx#if:mod_path in found {trail}
Cache results

## process_function {doc}

    Processes a function to get information regarding documentation.
    It is assume that the function calling this subrouting has already
    verified that it is a valid module function.
    

## process_function#assign:add_missing_doc {lead}
We add in the end, as inspect.getsourcelines is slow

## process_function#if:name.startswith('_')/else/if:isinstance(doc, str)/elif:doc is None/assign:f_doctest {lead}
this was a function defined in the docstring

## process_function#if:add_missing_doc or add_missing_doctest or add_indirect_doctest or not in_sphinx/try/except:IOError/return {lead}
Raised when source does not exist
which means the function is not there.

## process_class {doc}

    Extracts information about the class regarding documentation.
    It is assumed that the function calling this subroutine has already
    checked that the class is valid.
    

## process_class#if:c_name.startswith('_') {lead}
Skip class case

## process_class#try {lead}
Get the line number of class

## process_class#try/except:IOError/return {lead}
Raised when source does not exist
which means the class is not there.

## process_class#if:isinstance(doc, str)/elif:doc is None/assign:c_dt {lead}
this was a class defined in the docstring

## process_class#if:isinstance(doc, str)/elif:isinstance(doc, property)/call:c_skip.append {lead}
skip class with dynamic doc

## coverage {doc}
 Given a module path, builds an index of all classes and functions
    contained. It then goes through each of the classes/functions to get
    the docstring and doctest coverage of the module. 

## coverage#assign:m {lead}
Import the package and find members

## coverage#try/except:Exception/call:print {lead}
Most likely cause, absence of __init__

## coverage#assign:m_members {lead}
Get the list of members

## coverage#for:member in m_members/if:member in skip_members {lead}
Check for skipped functions first, they throw nasty errors
when combined with getattr

## coverage#for:member in m_members/assign:obj {lead}
Identify if the member (class/def) is a part of this module

## coverage#for:member in m_members/if:not obj_mod or not obj_mod.__name__ == module_path {lead}
Function not a part of this module

## coverage#for:member in m_members/if:inspect.isfunction(obj) or inspect.ismethod(obj) {lead}
If it's a function

## coverage#for:member in m_members/if:inspect.isfunction(obj) or inspect.ismethod(obj)/elif:inspect.isclass(obj) {lead}
If it's a class, look at it's methods too

## coverage#for:member in m_members/if:inspect.isfunction(obj) or inspect.ismethod(obj)/elif:inspect.isclass(obj)/assign:c_dt, c, source {lead}
Process the class first

## coverage#for:member in m_members/if:inspect.isfunction(obj) or inspect.ismethod(obj)/elif:inspect.isclass(obj)/for:f_name in obj.__dict__ {lead}
Iterate through it's members

## coverage#for:member in m_members/if:inspect.isfunction(obj) or inspect.ismethod(obj)/elif:inspect.isclass(obj)/for:f_name in obj.__dict__/if:not ("def " + f_name) in ' '.join(source) {lead}
Check if def funcname appears in source

## coverage#for:member in m_members/if:inspect.isfunction(obj) or inspect.ismethod(obj)/elif:inspect.isclass(obj)/for:f_name in obj.__dict__/assign:f_obj {lead}
Identify the module of the current class member

## coverage#for:member in m_members/if:inspect.isfunction(obj) or inspect.ismethod(obj)/elif:inspect.isclass(obj)/for:f_name in obj.__dict__/if:not obj_mod or not obj_mod.__name__ == module_path {lead}
Function not a part of this module

## coverage#for:member in m_members/if:inspect.isfunction(obj) or inspect.ismethod(obj)/elif:inspect.isclass(obj)/for:f_name in obj.__dict__/if:inspect.isfunction(f_obj) or inspect.ismethod(f_obj) {lead}
If it's a function

## coverage#assign:total_doctests {lead}
Evaluate the percent coverage

## coverage#assign:c_missing_doc~2 {lead}
Sort functions/classes by line number

## go#assign:skip_paths {lead}
file names containing any string in skip_paths will be skipped,

## go#return {lead}
Relpath for constructing the module name

## bintest_dir#arg:os.path.dirname(__file__)/arg:__file__ {trail}
bin/cover...

## sympy_top#arg:bintest_dir {trail}
../

## sympy_dir#arg:sympy_top {trail}
../sympy/
