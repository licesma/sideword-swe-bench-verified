---
style: numpy
---

## <module> {doc}

Represent an exception with a lot of information.

Provides 2 useful functions:

format_exc: format an exception into a complete traceback, with full
            debugging instruction.

format_outer_frames: format the current position in the stack call.

Adapted from IPython's VerboseTB.


## <module> {lead}
Authors: Gael Varoquaux < gael dot varoquaux at normalesup dot org >
         Nathaniel Gray <n8gray@caltech.edu>
         Fernando Perez <fperez@colorado.edu>
Copyright: 2010, Gael Varoquaux
           2001-2004, Fernando Perez
           2001 Nathaniel Gray
License: BSD 3 clause

## <module>#try {trail}
Python 2

## <module>#try/except:AttributeError {trail}
Python 3

## safe_repr {lead}
\##############################################################################
some internal-use functions

## safe_repr {doc}
Hopefully pretty robust repr equivalent.

## safe_repr#try {lead}
this is pretty horrible but should always return *something*

## safe_repr#try/except:*/try/except:*/try/assign:name {lead}
all still in an except block so we catch
getattr raising

## safe_repr#try/except:*/try/except:*/try/if:name/return {lead}
ick, recursion

## uniq_stable {lead}
\##############################################################################

## uniq_stable {doc}
uniq_stable(elems) -> list

    Return from an iterable, a list of all the unique elements in the input,
    but maintaining the order in which they first appear.

    A naive solution to this problem which just makes a dictionary with the
    elements as keys fails to respect the stability condition, since
    dictionaries are unsorted by nature.

    Note: All elements in the input must be hashable.
    

## fix_frame_records_filenames {lead}
\##############################################################################

## fix_frame_records_filenames {doc}
Try to fix the filenames in each record from inspect.getinnerframes().

    Particularly, modules loaded from within zip files have useless filenames
    attached to their code object, and inspect.getinnerframes() just uses it.
    

## fix_frame_records_filenames#for:frame, filename, line_no, func_name, lines, index in records/assign:better_fn {lead}
Look inside the frame's globals dictionary for __file__, which should
be better.

## fix_frame_records_filenames#for:frame, filename, line_no, func_name, lines, index in records/if:isinstance(better_fn, str)/assign:filename {lead}
Check the type just in case someone did something weird with
__file__. It might also be None if the error occurred during
import.

## _fixed_getframes#assign:rec_check {lead}
If the error is at the console, don't build any context, since it would
otherwise produce 5 blank lines printed out (there is no file at the
console)

## _format_traceback_lines#for:line in lines/if:i == lnum/assign:pad {lead}
This is the line with the error

## format_records {trail}
, print_globals=False):

## format_records#assign:frames {lead}
Loop over all records printing context and info

## format_records#for:frame, file, lnum, func, lines, index in records/try~1/except:OSError/pass {lead}
if file is '<console>' or something not in the filesystem,
the abspath call will throw an OSError.  Just ignore it and
keep the original file string.

## format_records#for:frame, file, lnum, func, lines, index in records/if:func == '?'/else/try {lead}
Decide whether to include variable details or not

## format_records#for:frame, file, lnum, func, lines, index in records/if:func == '?'/else/try/except:KeyError/call:print {lead}
Very odd crash from inspect.formatargvalues().  The
scenario under which it appeared was a call to
view(array,scale) in NumTut.view.view(), where scale had
been defined as a scalar (it should be a tuple). Somehow
inspect messes up resolving the argument list of view()
and barfs out. At some point I should dig into this one
and file a bug report about it.

## format_records#for:frame, file, lnum, func, lines, index in records/assign:names {lead}
Initialize a list of names on the current line, which the
tokenizer below will populate.

## format_records.tokeneater {doc}
Stateful tokeneater which builds dotted names.

            The list of names it appends to (from the enclosing scope) can
            contain repeated composite names.  This is unavoidable, since
            there is no way to disambiguate partial dotted structures until
            the full list is known.  The caller is responsible for pruning
            the final list of duplicates before using it.

## format_records.tokeneater#if:token == '.' {lead}
build composite names

## format_records.tokeneater#if:token == '.'/try/assign:tokeneater.name_cont {lead}
store state so the next token is added for x.y.z names

## format_records.tokeneater#if:token_type == tokenize.NAME and token not in keyword.kwlist/if:tokeneater.name_cont/assign:names[-1] {lead}
Dotted names

## format_records.tokeneater#if:token_type == tokenize.NAME and token not in keyword.kwlist/if:tokeneater.name_cont/else/call:names.append {lead}
Regular new names.  We append everything, the caller
will be responsible for pruning the list later.  It's
very tricky to try to prune as we go, b/c composite
names can fool us.  The pruning at the end is easy
to do (or the caller can print a list with repeated
names if so desired.

## format_records#for:frame, file, lnum, func, lines, index in records/assign:tokeneater.name_cont {lead}
we need to store a bit of state in the tokenizer to build
dotted names

## format_records#for:frame, file, lnum, func, lines, index in records/try~2 {lead}
Build the list of names on this line of code where the exception
occurred.

## format_records#for:frame, file, lnum, func, lines, index in records/try~2/for:token in generate_tokens(linereader) {lead}
This builds the names list in-place by capturing it from the
enclosing scope.

## format_records#for:frame, file, lnum, func, lines, index in records/try~2/except:(IndexError, UnicodeDecodeError, SyntaxError)/pass {lead}
signals exit of tokenizer
SyntaxError can happen when trying to tokenize
a compiled (e.g. .so or .pyd) extension

## format_records#for:frame, file, lnum, func, lines, index in records/assign:unique_names {lead}
prune names list of duplicates, but keep the right order

## format_records#for:frame, file, lnum, func, lines, index in records/assign:lvals {lead}
Start loop over vars

## format_records#for:frame, file, lnum, func, lines, index in records/for:name_full in unique_names/if:name_base in frame.f_code.co_varnames {post}
elif print_globals:
   if frame.f_globals.has_key(name_base):
       try:
           value = safe_repr(eval(name_full,frame.f_globals))
       except:
           value = "undefined"
   else:
       value = "undefined"
   name = 'global %s' % name_full
   lvals.append('%s = %s' % (name,value))

## format_exc {lead}
\##############################################################################

## format_exc {doc}
 Return a nice text document describing the traceback.

        Parameters
        -----------
        etype, evalue, etb: as returned by sys.exc_info
        context: number of lines of the source file to plot
        tb_offset: the number of stack frame not to use (0 = use all)

    

## format_exc#try~1 {lead}
some locals

## format_exc#assign:pyver {lead}
Header with the exception type, python version, and date

## format_exc#assign:records {lead}
Drop topmost frames if requested

## format_exc#try~2 {lead}
Get (safely) a string form of the exception info

## format_exc#try~2/except:BaseException/assign:etype, evalue {lead}
User exception is improperly defined.

## format_exc#assign:exception {lead}
... and format it

## format_outer_frames {lead}
\##############################################################################

## format_outer_frames#for:i, (frame, filename, line_no, func_name, lines, index) in enumerate(records)/assign:better_fn {lead}
Look inside the frame's globals dictionary for __file__, which should
be better.

## format_outer_frames#for:i, (frame, filename, line_no, func_name, lines, index) in enumerate(records)/if:isinstance(better_fn, str)/assign:filename {lead}
Check the type just in case someone did something weird with
__file__. It might also be None if the error occurred during
import.

## format_outer_frames#for:i, (frame, filename, line_no, func_name, lines, index) in enumerate(records)/if:ignore_ipython/if:os.path.basename(filename) in ('iplib.py', 'py3compat.py') and func_name in ('execfile', 'safe_execfile', 'runcode') {lead}
Hack to avoid printing the internals of IPython
