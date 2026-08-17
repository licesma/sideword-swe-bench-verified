---
style: plain
---

## <module> {doc}
Helpers to check build environment before actual build of scikit-learn

## compile_test_program {doc}
Check that some C code can be compiled and run

## compile_test_program#if:callable(extra_preargs) {lead}
extra_(pre/post)args can be a callable to make it possible to get its
value from the compiler

## compile_test_program#with:tempfile.TemporaryDirectory()/try/with:open("test_program.c", "w") {lead}
Write test program

## compile_test_program#with:tempfile.TemporaryDirectory()/try/call:ccompiler.compile {lead}
Compile, test program

## compile_test_program#with:tempfile.TemporaryDirectory()/try/assign:objects {lead}
Link test program

## compile_test_program#with:tempfile.TemporaryDirectory()/try/if:"PYTHON_CROSSENV" not in os.environ/assign:output~1 {lead}
Run test program if not cross compiling
will raise a CalledProcessError if return code was non-zero

## compile_test_program#with:tempfile.TemporaryDirectory()/try/if:"PYTHON_CROSSENV" not in os.environ/else/assign:output {lead}
Return an empty output if we are cross compiling
as we cannot run the test_program

## basic_check_build {doc}
Check basic compilation and linking of C code

## basic_check_build#if:"PYODIDE_PACKAGE_ABI" in os.environ/return {lead}
The following check won't work in pyodide
