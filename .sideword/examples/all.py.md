---
style: plain
---

## this_file {lead}
add local sympy to the module path

## __import__ {doc}
An alternative to the import function so that we can import
    modules defined as strings.

    This code was taken from: http://docs.python.org/lib/examples-imp.html
    

## __import__#try~1 {lead}
Fast path: see if the module has already been imported.

## __import__#assign:module_name {lead}
If any of the following calls raises an exception,
there's a problem we can't handle -- let the caller handle it.

## __import__#try~2/finally/if:fp {lead}
Since we may exit via an exception, close fp explicitly.

## load_example_module {doc}
Loads modules based upon the given package name

## run_examples {doc}
Run all examples in the list of modules.

    Returns a boolean value indicating whether all the examples were
    successful.
    

## run_example {doc}
Run a specific example.

    Returns a boolean value indicating whether the example was successful.
    

## suppress_output {doc}
Suppresses the output of fn on sys.stdout.

## show_summary {doc}
Shows a summary detailing which examples were successful and which failed.

## main {doc}
Main script runner
