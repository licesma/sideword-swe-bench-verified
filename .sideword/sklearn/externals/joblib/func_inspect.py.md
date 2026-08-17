---
style: numpy
---

## <module> {doc}

My own variation on function-specific inspect-like features.


## <module>#import:itertools {lead}
Author: Gael Varoquaux <gael dot varoquaux at normalesup dot org>
Copyright (c) 2009 Gael Varoquaux
License: BSD Style, 3 clauses.

## get_func_code {doc}
 Attempts to retrieve a reliable function code hash.

        The reason we don't use inspect.getsource is that it caches the
        source, whereas we want this to be modified on the fly when the
        function is modified.

        Returns
        -------
        func_code: string
            The function code
        source_file: string
            The path to the file in which the function is defined.
        first_line: int
            The first line of the code in the source file.

        Notes
        ------
        This function does a bit more magic than inspect, and is thus
        more robust.
    

## get_func_code#try/if:not os.path.exists(source_file)/assign:source_code {lead}
Use inspect for lambda functions and functions defined in an
interactive shell, or in doctests

## get_func_code#try/with:open_py_source(source_file) {lead}
Try to retrieve the source code.

## get_func_code#try/with:open_py_source(source_file)/assign:source_lines {lead}
All the lines after the function definition:

## get_func_code#try/except:*/if:hasattr(func, '__code__') {lead}
If the source code fails, we use the hash. This is fragile and
might change from one session to another.

## get_func_code#try/except:*/if:hasattr(func, '__code__')/return {lead}
Python 3.X

## get_func_code#try/except:*/if:hasattr(func, '__code__')/else/return {lead}
Weird objects like numpy ufunc don't have __code__
This is fragile, as quite often the id of the object is
in the repr, so it might not persist across sessions,
however it will work for ufuncs.

## _clean_win_chars {doc}
Windows cannot encode some characters in filename.

## _clean_win_chars#if:hasattr(urllib, 'quote')/else/import:urllib.parse {lead}
In Python 3, quote is elsewhere

## get_func_name {doc}
 Return the function import path (as a list of module names), and
        a name for the function.

        Parameters
        ----------
        func: callable
            The func to inspect
        resolv_alias: boolean, optional
            If true, possible local aliases are indicated.
        win_characters: boolean, optional
            If true, substitute special characters using urllib.quote
            This is useful in Windows, as it cannot encode some filenames
    

## get_func_name#if:module is None/assign:module {lead}
Happens in doctests, eg

## get_func_name#if:module == '__main__'/if:filename is not None/assign:parts {lead}
mangling of full path to filename

## get_func_name#if:module == '__main__'/if:filename is not None/if:parts[-1].startswith('<ipython-input')/assign:parts[-1] {lead}
function is defined in an IPython session. The filename
will change with every new kernel instance. This hack
always returns the same filename

## get_func_name#if:resolv_alias {lead}
Hack to detect functions not defined at the module-level

## get_func_name#if:resolv_alias/if:hasattr(func, 'func_globals') and name in func.func_globals {lead}
TODO: Maybe add a warning here?

## get_func_name#if:inspect.ismethod(func)/if:hasattr(func, 'im_class') {lead}
We need to add the name of the class

## get_func_name#if:os.name == 'nt' and win_characters/assign:name {lead}
Stupid windows can't encode certain characters in filenames

## getfullargspec {doc}
Compatibility function to provide inspect.getfullargspec in Python 2

    This should be rewritten using a backport of Python 3 signature
    once we drop support for Python 2.6. We went for a simpler
    approach at the time of writing because signature uses OrderedDict
    which is not available in Python 2.6.
    

## _signature_str {doc}
Helper function to output a function signature

## _signature_str#assign:arg_spec_for_format {lead}
inspect.formatargspec can not deal with the same
number of arguments in python 2 and 3

## _function_called_str {doc}
Helper function to output a function call

## filter_args {doc}
 Filters the given args and kwargs using a list of arguments to
        ignore, and a function specification.

        Parameters
        ----------
        func: callable
            Function giving the argument specification
        ignore_lst: list of strings
            List of arguments to ignore (either a name of an argument
            in the function spec, or '*', or '**')
        *args: list
            Positional arguments passed to the function.
        **kwargs: dict
            Keyword arguments passed to the function

        Returns
        -------
        filtered_args: list
            List of filtered positional and keyword arguments.
    

## filter_args#if:isinstance(ignore_lst, _basestring)/raise:ValueError {lead}
Catch a common mistake

## filter_args#if:not inspect.ismethod(func) and not inspect.isfunction(func) {lead}
Special case for functools.partial objects

## filter_args#if:inspect.ismethod(func)/assign:args {lead}
First argument is 'self', it has been removed by Python
we need to add it back:

## filter_args#if:inspect.ismethod(func) {post}
XXX: Maybe I need an inspect.isbuiltin to detect C-level methods, such
as on ndarrays.

## filter_args#for:arg_position, arg_name in enumerate(arg_names)/if:arg_position < len(args)/if:arg_name not in arg_spec.kwonlyargs {lead}
Positional argument or keyword argument given as positional

## filter_args#for:arg_position, arg_name in enumerate(arg_names)/if:arg_position < len(args)/else/if:arg_name in kwargs/else/try/except:(IndexError, KeyError)/raise:ValueError {lead}
Missing argument

## filter_args#for:item in ignore_lst {lead}
Now remove the arguments to be ignored

## filter_args#return {lead}
XXX: Return a sorted list of pairs?

## format_signature#assign:module, name {lead}
XXX: Should this use inspect.formatargvalues/formatargspec?

## format_call {doc}
 Returns a nicely formatted statement displaying the function
        call with the given arguments.
    

## format_call#return {post}
XXX: Not using logging framework
self.debug(msg)
