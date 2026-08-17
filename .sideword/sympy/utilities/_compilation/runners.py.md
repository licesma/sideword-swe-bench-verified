---
style: plain
---

## CompilerRunner {doc}
 CompilerRunner base class.

    Parameters
    ==========

    sources : list of str
        Paths to sources.
    out : str
    flags : iterable of str
        Compiler flags.
    run_linker : bool
    compiler_name_exe : (str, str) tuple
        Tuple of compiler name &  command to call.
    cwd : str
        Path of root of relative paths.
    include_dirs : list of str
        Include directories.
    libraries : list of str
        Libraries to link against.
    library_dirs : list of str
        Paths to search for shared libraries.
    std : str
        Standard string, e.g. ``'c++11'``, ``'c99'``, ``'f2003'``.
    define: iterable of strings
        macros to define
    undef : iterable of strings
        macros to undefine
    preferred_vendor : string
        name of preferred vendor e.g. 'gnu' or 'intel'

    Methods
    =======

    run():
        Invoke compilation as a subprocess.

    

## CompilerRunner.compiler_dict {trail}
Subclass to vendor/binary dict

## CompilerRunner.standards {lead}
Standards should be a tuple of supported standards
(first one will be the default)

## CompilerRunner.std_formater {trail}
Subclass to dict of binary/formater-callback

## CompilerRunner.compiler_name_vendor_mapping {lead}
subclass to be e.g. {'gcc': 'gnu', ...}

## CompilerRunner.__init__#if:compiler/else/if:preferred_vendor is None {lead}
Find a compiler

## CompilerRunner.__init__#if:self.run_linker/assign:self.flags {lead}
both gnu and intel compilers use '-c' for disabling linker

## CompilerRunner.__init__#if:strict_aliasing is not None/if:strict_aliasing is True/if:any(map(nsa_re.match, flags))/elif:any(map(sa_re.match, flags))/pass {trail}
already enforced

## CompilerRunner.__init__#if:strict_aliasing is not None/if:strict_aliasing is True/elif:strict_aliasing is False/if:any(map(nsa_re.match, flags))/pass {trail}
already disabled

## CompilerRunner.find_compiler {doc}
 Identify a suitable C/fortran/other compiler. 

## CompilerRunner.cmd {doc}
 List of arguments (str) to be passed to e.g. ``subprocess.Popen``. 

## CompilerRunner.run#call:self.flags.extend {lead}
Append output flag and name to tail of flags

## CompilerRunner.run#assign:p {lead}
NOTE: intel compilers seems to need shell=True

## CompilerRunner.run#if:sys.version_info[0] == 2/else/try/except:UnicodeDecodeError/assign:self.cmd_outerr/arg:'iso-8859-1' {trail}
win32

## CompilerRunner.run#if:self.cmd_returncode != 0 {lead}
Error handling

## CCompilerRunner.standards#item:'c89' {trail}
First is default

## _mk_flag_filter {trail}
helper for class initialization

## _mk_flag_filter#assign:not_welcome/key:g++/item:"Wimplicit-interface" {trail}
"Wstrict-prototypes",)}

## CppCompilerRunner.standards {lead}
First is the default, c++0x == c++11

## FortranCompilerRunner.std_formater#key:ifort {trail}
f2008 => f08
