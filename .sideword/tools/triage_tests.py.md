---
style: plain
---

## <module> {doc}

This is a developer utility to help analyze and triage image
comparison failures.

It allows the failures to be quickly compared against the expected
results, and the new results to be either accepted (by copying the new
results to the source tree) or rejected (by copying the original
expected result to the source tree).

To start:

    If you ran the tests from the top-level of a source checkout, simply run:

        python tools/triage_tests.py

    Otherwise, you can manually select the location of `result_images`
    on the commandline.

Keys:

    left/right: Move between test, expected and diff images
    up/down:    Move between tests
    A:          Accept test.  Copy the test result to the source tree.
    R:          Reject test.  Copy the expected result to the source tree.


## BASELINE_IMAGES {lead}
matplotlib stores the baseline images under two separate subtrees,
but these are all flattened in the result_images directory.  In
order to find the source, we need to search for a match in one of
these two places.

## exts {lead}
Non-png image extensions

## Thumbnail {doc}

    Represents one of the three thumbnails at the top of the window.
    

## ListWidget {doc}

    The list of files on the left-hand side
    

## EventFilter.__init__ {lead}
A hack keypresses can be handled globally and aren't swallowed
by the individual widgets

## Dialog {doc}

    The main dialog window.
    

## Dialog.accept_test#call:self.set_entry {lead}
Auto-move to the next entry

## Dialog.reject_test#call:self.set_entry {lead}
Auto-move to the next entry

## Entry {doc}

    A model for a single image comparison test.
    

## Entry.status {lead}
This case arises from a check_figures_equal test.

## Entry.get_dest_dir {doc}

        Find the source tree directory corresponding to the given
        result_images subdirectory.
        

## Entry.display {doc}

        Get the display string for this entry.  This is the text that
        appears in the list widget.
        

## Entry.accept {doc}

        Accept this test by copying the generated result to the source tree.
        

## Entry.reject {doc}

        Reject this test by copying the expected result to the source tree.
        

## copy_file {doc}
Copy file from *a* to *b*.

## find_failing_tests {doc}

    Find all of the failing tests by looking for files with
    `-failed-diff` at the end of the basename.
    

## launch {doc}

    Launch the GUI.
    
