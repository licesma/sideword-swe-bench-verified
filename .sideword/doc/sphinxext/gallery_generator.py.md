---
style: plain
---

## <module> {doc}

Sphinx plugin to run example scripts and create a gallery page.

Lightly modified from the mpld3 project.



## execfile {lead}
Python 3 has no execfile

## indent {doc}
indent a string

## ExampleGenerator {doc}
Tools for generating an example page from a file

## ExampleGenerator.__init__#assign:file_mtime {lead}
Only actually run it if the output RST file doesn't
exist or it was modified less recently than the example

## ExampleGenerator.extract_docstring {doc}
 Extract a module-level docstring
        

## ExampleGenerator.extract_docstring#for:tok_type, tok_content, _, (erow, _), _ in tokens/if:tok_type in ('NEWLINE', 'COMMENT', 'NL', 'INDENT', 'DEDENT')/elif:tok_type == 'STRING'/assign:paragraphs {lead}
If the docstring is formatted with several paragraphs,
extract the first one:

## main#for:filename in sorted(glob.glob(op.join(source_dir, "*.py"))) {lead}
Write individual example files

## main#assign:index_file {lead}
write index file
