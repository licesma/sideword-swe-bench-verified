---
style: plain
---

## <module> {doc}
Format colored console output.

## <module>#try/import:colorama {lead}
check if colorama is installed to support color on Windows

## terminal_safe {doc}
Safely encode a string for printing to the terminal.

## get_terminal_width {doc}
Return the width of the terminal in columns.

## term_width_line#if:not codes/return {lead}
if no coloring, don't output fancy backspaces

## term_width_line#if:not codes/else/return {lead}
codes are not displayed, this must be taken into account

## colorize.escseq#assign:escape {lead}
Wrap escape sequence with ``\1`` and ``\2`` to let readline know
it is non-printable characters
ref: https://tiswww.case.edu/php/chet/readline/readline.html

Note: This hack does not work well in Windows (see #5059)
