---
style: plain
---

## <module> {doc}
Distutils based setup script for SymPy.

This uses Distutils (https://python.org/sigs/distutils-sig/) the standard
python mechanism for installing packages. Optionally, you can use
Setuptools (https://setuptools.readthedocs.io/en/latest/)
to automatically handle dependencies. For the easiest installation
just type the command (you'll probably need root privileges for that):

    python setup.py install

This will install the library in the default location. For instructions on
how to customize the install procedure read the output of:

    python setup.py --help install

In addition, there are some other commands:

    python setup.py clean -> will clean all trash (*.pyc and stuff)
    python setup.py test  -> will run the complete test suite
    python setup.py bench -> will run the complete benchmark suite
    python setup.py audit -> will run pyflakes checker on source code

To get a full list of available commands, read the output of:

    python setup.py --help-commands

Or, if all else fails, feel free to write to the sympy list at
sympy@googlegroups.com and ask for help.


## dir_setup {lead}
This directory

## <module>#try/except:ImportError/import:distutils.version {lead}
handle mpmath deps in the hard way:

## <module>#if:(sys.version_info[0] == 2 and sys.version_info[1] < 7) or (sys.version_info[0] == 3 and sys.version_info[1] < 4) {lead}
Make sure I have the right Python version.

## modules {lead}
Check that this list is uptodate against the result of the command:
python bin/generate_module_list.py

## audit {doc}
Audits SymPy's source code for following issues:
        - Names which are used but not defined or used before they are defined.
        - Names which are redefined without having been used.
    

## clean {doc}
Cleans *.pyc and debian trashs, so you should get the same copy as
    is in the VCS.
    

## test_sympy {doc}
Runs all tests under the sympy/ folder
    

## test_sympy.user_options {trail}
distutils complains if this is not here.

## test_sympy.args {trail}
so we can pass it to other classes

## test_sympy.initialize_options {trail}
distutils wants this

## test_sympy.finalize_options {trail}
this too

## run_benchmarks {doc}
Runs all SymPy benchmarks

## run_benchmarks.user_options {trail}
distutils complains if this is not here.

## run_benchmarks.args {trail}
so we can pass it to other classes

## run_benchmarks.initialize_options {trail}
distutils wants this

## run_benchmarks.finalize_options {trail}
this too

## run_benchmarks.run {lead}
we use py.test like architecture:

o collector   -- collects benchmarks
o runner      -- executes benchmarks
o presenter   -- displays benchmarks results

this is done in sympy.utilities.benchmarking on top of py.test

## antlr {doc}
Generate code with antlr4

## antlr.user_options {trail}
distutils complains if this is not here.

## antlr.args {trail}
so we can pass it to other classes

## antlr.initialize_options {trail}
distutils wants this

## antlr.finalize_options {trail}
this too

## tests {lead}
Check that this list is uptodate against the result of the command:
python bin/generate_test_list.py

## <module>#with:open(os.path.join(dir_setup, 'sympy', 'release.py'))/call:exec {lead}
Defines __version__
