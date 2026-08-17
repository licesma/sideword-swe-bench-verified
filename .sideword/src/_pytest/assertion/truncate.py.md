---
style: plain
---

## <module> {doc}

Utilities for truncating assertion output.

Current default behaviour is to truncate assertion explanations at
~8 terminal lines, unless running in "-vv" mode or running on CI.


## truncate_if_required {doc}

    Truncate this assertion explanation if the given test item is eligible.
    

## _should_truncate_item {doc}

    Whether or not this test item is eligible for truncation.
    

## _running_on_ci {doc}
Check if we're currently running on a CI system.

## _truncate_explanation {doc}

    Truncate given list of strings that makes up the assertion explanation.

    Truncates to either 8 lines, or 640 characters - whichever the input reaches
    first. The remaining lines will be replaced by a usage message.
    

## _truncate_explanation#assign:input_char_count {lead}
Check if truncation required

## _truncate_explanation#assign:truncated_explanation~1 {lead}
Truncate first to max_lines, and then truncate to max_chars if max_chars
is exceeded.

## _truncate_explanation#assign:truncated_explanation[-1] {lead}
Add ellipsis to final line

## _truncate_explanation#assign:truncated_line_count~1 {lead}
Append useful message to explanation

## _truncate_explanation#assign:truncated_line_count~2 {trail}
Account for the part-truncated final line

## _truncate_by_char_count#if:len("".join(input_lines)) <= max_chars {lead}
Check if truncation required

## _truncate_by_char_count#assign:iterated_char_count {lead}
Find point at which input length exceeds total allowed length

## _truncate_by_char_count#assign:truncated_result {lead}
Create truncated explanation with modified final line
