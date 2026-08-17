---
style: numpy
---

## <module> {lead~1}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module's main purpose is to act as a script to create new versions
of erfa.c when ERFA is updated (or this generator is enhanced).

`Jinja2 <http://jinja.pocoo.org/>`_ must be installed for this
module/script to function.

Note that this does *not* currently automate the process of creating structs
or dtypes for those structs.  They should be added manually in the template file.


## <module> {lead~2}
note that we do *not* use unicode_literals here, because that makes the
generated code's strings have u'' in them on py 2.x

## Return.nd_dtype {doc}

        This if the return type has a multi-dimensional output, like
        double[3][3]
        

## Function {doc}

    A class representing a C function.

    Parameters
    ----------
    name : str
        The name of the function
    source_path : str
        Either a directory, which means look for the function in a
        stand-alone file (like for the standard ERFA distribution), or a
        file, which means look for the function in that file (as for the
        astropy-packaged single-file erfa.c).
    match_line : str, optional
        If given, searching of the source file will skip until it finds
        a line matching this string, and start from there.
    

## Function.args_by_inout {doc}

        Gives all of the arguments and/or returned values, depending on whether
        they are inputs, outputs, etc.

        The value for `inout_filter` should be a string containing anything
        that arguments' `inout_state` attribute produces.  Currently, that can be:

          * "in" : input
          * "out" : output
          * "inout" : something that's could be input or output (e.g. a struct)
          * "ret" : the return value of the C function
          * "stat" : the return value of the C function if it is a status code

        It can also be a "|"-separated string giving inout states to OR
        together.
        

## ExtraFunction {doc}

    An "extra" function - e.g. one not following the SOFA/ERFA standard format.

    Parameters
    ----------
    cname : str
        The name of the function in C
    prototype : str
        The prototype for the function (usually derived from the header)
    pathfordoc : str
        The path to a file that contains the prototype, with the documentation
        as a multiline string *before* it.
    

## main#assign:env {lead}
Prepare the jinja2 templating environment

## main#if:os.path.isdir(srcdir) {lead}
Extract all the ERFA function names from erfa.h

## main#for:section, subsection, functions in section_subsection_functions/if:(section == "Astronomy") or (subsection == "AngleOps") or (subsection == "SphericalCartesian") or (subsection == "MatrixVectorProducts")/for:name in func_names/if:multifilserc/assign:funcs[name] {lead}
easy because it just looks in the file itself

## main#for:section, subsection, functions in section_subsection_functions/if:(section == "Astronomy") or (subsection == "AngleOps") or (subsection == "SphericalCartesian") or (subsection == "MatrixVectorProducts")/for:name in func_names/if:multifilserc/else/for:line in functions.split(r'\n') {lead}
Have to tell it to look for a declaration matching
the start of the header declaration, otherwise it
might find a *call* of the function instead of the
definition

## main#for:section, subsection, functions in section_subsection_functions/if:(section == "Astronomy") or (subsection == "AngleOps") or (subsection == "SphericalCartesian") or (subsection == "MatrixVectorProducts")/for:name in func_names/if:multifilserc/else/for:line in functions.split(r'\n')/if:name in line/assign:match_line {lead}
[:-1] is to remove trailing semicolon, and
splitting on '(' is because the header and
C files don't necessarily have to match
argument names and line-breaking or
whitespace

## main#assign:erfamhfn {lead}
Extract all the ERFA constants from erfam.h

## main#call:print_~1 {lead}
TODO: re-enable this when const char* return values and non-status code integer rets are possible
\#Add in any "extra" functions from erfaextra.h
erfaextrahfn = os.path.join(srcdir, 'erfaextra.h')
with open(erfaextrahfn, 'r') as f:
    for l in f:
        ls = l.strip()
        match = re.match('.* (era.*)\(', ls)
        if match:
            print_("Extra:  {0} ...".format(match.group(1)))
            funcs.append(ExtraFunction(match.group(1), ls, erfaextrahfn))
