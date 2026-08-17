---
style: plain
---

## <module> {doc}
For reading in DIMACS file format

www.cs.ubc.ca/~hoos/SATLIB/Benchmarks/SAT/satformat.ps



## load#while:len(lines) > 0/if:not pComment.match(line) {lead}
Only deal with lines that aren't comments

## load_file {doc}
Loads a boolean expression from a file.
