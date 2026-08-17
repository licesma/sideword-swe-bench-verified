---
style: plain
---

## fixcommand {doc}
Fix Qasm command names.

    Remove all of forbidden characters from command c, and
    replace 'def' with 'qdef'.
    

## stripquotes#assign:s~1/arg:'"' {trail}
Remove second set of quotes?

## Qasm.add#for:line in nonblank(lines)/if:self.defs.get(command) {trail}
defs come first, since you can override built-in
