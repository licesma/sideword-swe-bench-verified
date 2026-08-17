---
style: plain
---

## <module> {doc}
Quickly setup documentation source to work with Sphinx.

## <module>#try {lead}
try to import readline, unix specific enhancement

## <module>#try/if:TYPE_CHECKING and sys.platform == "win32" {trail}
always false, for type checking

## COLOR_QUESTION {lead}
On Windows, show questions as bold because of color scheme of PowerShell (refs: #5294).

## term_input {lead}
function to get input from terminal -- overridden by the test suite

## term_input#if:sys.platform == 'win32'/call:print {lead}
Important: On windows, readline is not enabled by default.  In these
           environment, escape sequences have been broken.  To avoid the
           problem, quickstart uses ``print()`` to show prompt.

## ValidationError {doc}
Raised for validation errors.

## do_prompt#while:True/if:USE_LIBEDIT/pass {lead}
Note: libedit has a problem for combination of ``input()`` and escape
sequence (see #5335).  To avoid the problem, all prompts are not colored
on libedit.

## do_prompt#while:True/if:USE_LIBEDIT/elif:READLINE_AVAILABLE/assign:prompt {lead}
pass input_mode=True if readline available

## QuickstartRenderer._has_custom_template {doc}
Check if custom template file exists.

        Note: Please don't use this function from extensions.
              It will be removed in the future without deprecation period.
        

## ask_user {doc}
Ask the user for quickstart values missing from *d*.

    Values are:

    * path:      root path
    * sep:       separate source and build dirs (bool)
    * dot:       replacement for dot in _templates etc.
    * project:   project name
    * author:    author names
    * version:   version of project
    * release:   release of project
    * language:  document language
    * suffix:    source file suffix
    * master:    master document name
    * extensions:  extensions to use (list)
    * makefile:  make Makefile
    * batchfile: make command file
    

## ask_user#if:'extensions' not in d/if:{'sphinx.ext.imgmath', 'sphinx.ext.mathjax'}.issubset(d['extensions']) {lead}
Handle conflicting options

## generate {doc}
Generate project based on values in *d*.

## generate#if:d['makefile'] is True/call:write_file {lead}
use binary mode, to avoid writing \r\n on Windows

## main#assign:parser {lead}
parse options

## main#assign:d~2 {lead}
delete None or False value

## main#call:d.setdefault {lead}
handle use of CSV-style extension values

## main#try~2/if:{'quiet', 'project', 'author'}.issubset(d)/call:d.setdefault~1 {lead}
quiet mode with all required params satisfied, use default

## main#try~2/except:(KeyboardInterrupt, EOFError)/return {trail}
128 + SIGINT
