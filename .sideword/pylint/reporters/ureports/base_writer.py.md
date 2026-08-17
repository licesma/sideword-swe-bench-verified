---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Universal report objects and some formatting drivers.

A way to create simple reports using python objects, primarily designed to be
formatted as text and html.


## BaseWriter {doc}
Base class for ureport writers.

## BaseWriter.format {doc}
Format and write the given layout into the stream object.

        unicode policy: unicode strings may be found in the layout;
        try to call 'stream.write' with it, but give it back encoded using
        the given encoding if it fails
        

## BaseWriter.format_children {doc}
Recurse on the layout children and call their accept method
        (see the Visitor pattern).
        

## BaseWriter.writeln {doc}
Write a line in the output buffer.

## BaseWriter.write {doc}
Write a string in the output buffer.

## BaseWriter.begin_format {doc}
Begin to format a layout.

## BaseWriter.end_format {doc}
Finished formatting a layout.

## BaseWriter.get_table_content {doc}
Trick to get table content without actually writing it.

        return an aligned list of lists containing table cells values as string
        

## BaseWriter.get_table_content#assign:result[-1] {lead}
fill missing cells

## BaseWriter.compute_content {doc}
Trick to compute the formatting of children layout before actually
        writing it.

        return an iterator on strings (one for each child element)
        

## BaseWriter.compute_content#assign:out {lead}
Patch the underlying output stream with a fresh-generated stream,
which is used to store a temporary representation of a child
node.
