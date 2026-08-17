---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
A similarities / code duplication command line tool and pylint checker.

The algorithm is based on comparing the hash value of n successive lines of a file.
First the files are read and any line that doesn't fulfill requirement are removed (comments, docstrings...)
Those stripped lines are stored in the LineSet class which gives access to them.
Then each index of the stripped lines collection is associated with the hash of n successive entries of the stripped lines starting at the current index
(n is the minimum common lines option).
The common hashes between both linesets are then looked for. If there are matches, then the match indices in both linesets are stored and associated
with the corresponding couples (start line number/end line number) in both files.
This association is then post-processed to handle the case of successive matches. For example if the minimum common lines setting is set to four, then
the hashes are computed with four lines. If one of match indices couple (12, 34) is the successor of another one (11, 33) then it means that there are
in fact five lines which are common.
Once post-processed the values of association table are the result looked for, i.e start and end lines numbers of common lines in both files.


## Index {lead}
Index defines a location in a LineSet stripped lines collection

## LineNumber {lead}
LineNumber defines a location in a LinesSet real lines collection (the whole file lines)

## LineSpecifs {lead}
LineSpecifs holds characteristics of a line in a file

## HashToIndex_T {lead}
Links LinesChunk object to the starting indices (in lineset's stripped lines)
of the different chunk of lines that are used to compute the hash

## IndexToLines_T {lead}
Links index in the lineset's stripped lines to the real lines in the file

## STREAM_TYPES {lead}
The types the streams read by pylint can take. Originating from astroid.nodes.Module.stream() and open()

## CplSuccessiveLinesLimits {doc}
Holds a SuccessiveLinesLimits object for each file compared and a
    counter on the number of common lines between both stripped lines collections extracted from both files.
    

## CplIndexToCplLines_T {lead}
Links the indices to the starting line in both lineset's stripped lines to
the start and end lines in both files

## LinesChunk {doc}
The LinesChunk object computes and stores the hash of some consecutive stripped lines of a lineset.

## SuccessiveLinesLimits {doc}
A class to handle the numbering of begin and end of successive lines.

    :note: Only the end line number can be updated.
    

## LineSetStartCouple {doc}
Indices in both linesets that mark the beginning of successive lines.

## hash_lineset {doc}
Return two dicts.

    The first associates the hash of successive stripped lines of a lineset
    to the indices of the starting lines.
    The second dict, associates the index of the starting line in the lineset's stripped lines to the
    couple [start, end] lines number in the corresponding file.

    :param lineset: lineset object (i.e the lines in a file)
    :param min_common_lines: number of successive lines that are used to compute the hash
    :return: a dict linking hashes to corresponding start index and a dict that links this
             index to the start and end lines in the file
    

## hash_lineset#assign:lines {lead}
Comments, docstring and other specific patterns maybe excluded -> call to stripped_lines
to get only what is desired

## hash_lineset#assign:shifted_lines {lead}
Need different iterators on same lines but each one is shifted 1 from the precedent

## filter_noncode_lines {doc}
Return the effective number of common lines between lineset1
    and lineset2 filtered from non code lines.

    That is to say the number of common successive stripped
    lines except those that do not contain code (for example
    a line with only an ending parenthesis)

    :param ls_1: first lineset
    :param stindex_1: first lineset starting index
    :param ls_2: second lineset
    :param stindex_2: second lineset starting index
    :param common_lines_nb: number of common successive stripped lines before being filtered from non code lines
    :return: the number of common successive stripped lines that contain code
    

## Similar {doc}
Finds copy-pasted lines of code in a project.

## Similar.__init__#if:isinstance(self, BaseChecker) {lead}
If we run in pylint mode we link the namespace objects

## Similar.append_stream {doc}
Append a file to search for similarities.

## Similar.run {doc}
Start looking for similarities and display results on stdout.

## Similar._compute_sims {doc}
Compute similarities in appended files.

## Similar._display_sims {doc}
Display computed similarities on stdout.

## Similar._get_similarity_report {doc}
Create a report from similarities.

## Similar._find_common {doc}
Find similarities in the two given linesets.

        This the core of the algorithm.
        The idea is to compute the hashes of a minimal number of successive lines of each lineset and then compare the hashes.
        Every match of such comparison is stored in a dict that links the couple of starting indices in both linesets to
        the couple of corresponding starting and ending lines in both files.
        Last regroups all successive couples in a bigger one. It allows to take into account common chunk of lines that have more
        than the minimal number of successive lines required.
        

## Similar._find_common#assign:all_couples {lead}
all_couples is a dict that links the couple of indices in both linesets that mark the beginning of
successive common lines, to the corresponding starting and ending number lines in both files

## Similar._iter_sims {doc}
Iterate on similarities among all files, by making a Cartesian
        product.
        

## Similar.get_map_data {doc}
Returns the data we can use for a map/reduce process.

        In this case we are returning this instance's Linesets, that is all file
        information that will later be used for vectorisation.
        

## Similar.combine_mapreduce_data {doc}
Reduces and recombines data into a format that we can report on.

        The partner function of get_map_data()
        

## stripped_lines {doc}
Return tuples of line/line number/line type with leading/trailing white-space and any ignored code features removed.

    :param lines: a collection of lines
    :param ignore_comments: if true, any comment in the lines collection is removed from the result
    :param ignore_docstrings: if true, any line that is a docstring is removed from the result
    :param ignore_imports: if true, any line that is an import is removed from the result
    :param ignore_signatures: if true, any line that is part of a function signature is removed from the result
    :param line_enabled_callback: If called with "R0801" and a line number, a return value of False will disregard the line
    :return: the collection of line/line number/line type tuples
    

## stripped_lines._get_functions {doc}
Recursively get all functions including nested in the classes from the tree.

## LineSet {doc}
Holds and indexes all the lines of a single source file.

    Allows for correspondence between real lines of the source file and stripped ones, which
    are the real ones from which undesired patterns have been removed.
    

## report_similarities {doc}
Make a layout with some stats about duplication.

## SimilarChecker {lead}
wrapper to get a pylint checker from the similar class

## SimilarChecker {doc}
Checks for similarities and duplicated code.

    This computation may be memory / CPU intensive, so you
    should disable it if you experience some problems.
    

## SimilarChecker.name {lead}
configuration section name

## SimilarChecker.msgs {lead}
messages

## SimilarChecker.options {lead}
configuration options
for available dict keys/values see the optik parser 'add_option' method

## SimilarChecker.reports {lead}
reports

## SimilarChecker.open {doc}
Init the checkers: reset linesets and statistics information.

## SimilarChecker.process_module {doc}
Process a module.

        the module's content is accessible via the stream object

        stream must implement the readlines method
        

## SimilarChecker.close {doc}
Compute and display similarities on closing (i.e. end of parsing).

## SimilarChecker.get_map_data {doc}
Passthru override.

## SimilarChecker.reduce_map_data {doc}
Reduces and recombines data into a format that we can report on.

        The partner function of get_map_data()
        

## usage {doc}
Display command line usage information.

## Run {doc}
Standalone command line access point.
