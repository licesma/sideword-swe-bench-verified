---
style: plain
---

## <module> {lead}
ply: ygen.py

This is a support program that auto-generates different versions of the YACC parsing
function with different features removed for the purposes of performance.

Users should edit the method LRParser.parsedebug() in yacc.py.   The source code
for that method is then used to create the other methods.   See the comments in
yacc.py for further details.

## main#assign:orig_lines {lead}
Get the original source

## main#assign:parseopt_lines {lead}
Filter the DEBUG sections out

## main#assign:parseopt_notrack_lines {lead}
Filter the TRACKING sections out

## main#assign:lines[parseopt_notrack_start:parseopt_notrack_end] {lead}
Replace the parser source sections with updated versions
