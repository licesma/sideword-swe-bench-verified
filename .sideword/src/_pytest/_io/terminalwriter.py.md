---
style: plain
---

## <module> {doc}
Helper functions for writing to terminals and files.

## get_terminal_width {lead}
This code was initially copied from py 1.8.1, file _io/terminalwriter.py.

## get_terminal_width#if:width < 40 {lead}
The Windows get_terminal_size may be bogus, let's sanify a bit.

## TerminalWriter.width_of_current_line {doc}
Return an estimate of the width so far in the current line.

## TerminalWriter.sep#if:sys.platform == "win32" {lead}
The goal is to have the line be as long as possible
under the condition that len(line) <= fullwidth.

## TerminalWriter.sep#if:sys.platform == "win32"/assign:fullwidth {lead}
If we print in the last column on windows we are on a
new line but there is no way to verify/neutralize this
(we may not know the exact line width).
So let's be defensive to avoid empty lines in the output.

## TerminalWriter.sep#if:title is not None/assign:N {lead}
we want 2 + 2*len(fill) + len(title) <= fullwidth
i.e.    2 + 2*len(sepchar)*N + len(title) <= fullwidth
        2*len(sepchar)*N <= fullwidth - len(title) - 2
        N <= (fullwidth - len(title) - 2) // (2*len(sepchar))

## TerminalWriter.sep#if:title is not None/else/assign:line {lead}
we want len(sepchar)*N <= fullwidth
i.e.    N <= fullwidth // len(sepchar)

## TerminalWriter.sep#if:len(line) + len(sepchar.rstrip()) <= fullwidth {lead}
In some situations there is room for an extra sepchar at the right,
in particular if we consider that with a sepchar like "_ " the
trailing space is not important at the end of the line.

## TerminalWriter.write#if:msg/try/except:UnicodeEncodeError/assign:msg {lead}
Some environments don't support printing general Unicode
strings, due to misconfiguration or otherwise; in that case,
print the string escaped to ASCII.
When the Unicode situation improves we should consider
letting the error propagate instead of masking it (see #7475
for one brief attempt).

## TerminalWriter._write_source {doc}
Write lines of source code possibly highlighted.

        Keeping this private for now because the API is clunky. We should discuss how
        to evolve the terminal writer so we can have more precise color support, for example
        being able to write part of a line in one color and the rest in another, and so on.
        

## TerminalWriter._highlight {doc}
Highlight the given source code if we have markup support.
