---
style: plain
---

## status_iterator#if:length == 0/else/for:i, item in enumerate(iterable, start=1)/if:single_line/call:logger.info {lead}
clear the entire line ('Erase in Line')

## status_iterator#if:length == 0/else/for:i, item in enumerate(iterable, start=1)/call:logger.info~2 {lead}
Emit the string representation of ``item``

## status_iterator#if:length == 0/else/for:i, item in enumerate(iterable, start=1)/call:logger.info~3 {lead}
If in single-line mode, emit a carriage return to move the cursor
to the start of the line.
If not, emit a newline to move the cursor to the next line.
