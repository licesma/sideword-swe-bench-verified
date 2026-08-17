---
style: plain
---

## <module> {doc}

Functions for reversing a regular expression (used in reverse URL resolving).
Used internally by Django and not intended for external use.

This is not, and is not intended to be, a complete reg-exp decompiler. It
should be good enough for a large class of URLS, however.


## ESCAPE_MAPPINGS {lead}
Mapping of an escape character to a representative of that class. So, e.g.,
"\w" is replaced by "x" in a reverse URL. A value of None means to ignore
this sequence. Any missing key is mapped to itself.

## Choice {doc}

    Used to represent multiple possibilities at this point in a pattern string.
    We use a distinguished type, rather than a list, so that the usage in the
    code is clear.
    

## Group {doc}

    Used to represent a capturing group in the pattern string.
    

## NonCapture {doc}

    Used to represent a non-capturing group in the pattern string.
    

## normalize {doc}

    Given a reg-exp pattern, normalizes it to an iterable of forms that
    suffice for reverse matching. This does the following:

    (1) For any repeating sections, keeps the minimum number of occurrences
        permitted (this means zero for optional groups).
    (2) If an optional group includes parameters, include one occurrence of
        that group (along with the zero occurrence case from step (1)).
    (3) Select the first (essentially an arbitrary) element from any character
        class. Select an arbitrary character for any unordered class (e.g. '.'
        or '\w') in the pattern.
    (4) Ignore comments, look-ahead and look-behind assertions, and any of the
        reg-exp flags that won't change what we construct ("iLmsu"). "(?x)" is
        an error, however.
    (5) Raise an error on any disjunctive ('|') constructs.

    Django's URLs for forward resolving are either all positional arguments or
    all keyword arguments. That is assumed here, as well. Although reverse
    resolving can be done using positional args when keyword args are
    specified, the two cannot be mixed in the same reverse() call.
    

## normalize#assign:result {lead}
Do a linear scan to work out the special features of this pattern. The
idea is that we scan once here and collect all the information we need to
make future decisions.

## normalize#try~1 {lead}
A "while" loop is used here because later on we need to be able to peek
at the next character and possibly go around without consuming another
one at the top of the loop.

## normalize#try~2/while:True/if:escaped/elif:ch == '.'/call:result.append {lead}
Replace "any character" with an arbitrary representative.

## normalize#try~2/while:True/if:escaped/elif:ch == '|'/raise:NotImplementedError {lead}
FIXME: One day we'll should do this, but not in 1.0.

## normalize#try~2/while:True/if:escaped/elif:ch == ')'/assign:start {lead}
This can only be the end of a non-capturing group, since all
other unescaped parentheses are handled by the grouping
section later (and the full group is handled there).

We regroup everything inside the capturing group so that it
can be quantified, if necessary.

## normalize#try~2/while:True/if:escaped/elif:ch == '['/assign:ch, escaped~1 {lead}
Replace ranges with the first character in the range.

## normalize#try~2/while:True/if:escaped/elif:ch == '('/assign:ch, escaped {lead}
Some kind of group.

## normalize#try~2/while:True/if:escaped/elif:ch == '('/if:ch != '?' or escaped/assign:name {lead}
A positional group

## normalize#try~2/while:True/if:escaped/elif:ch == '('/if:ch != '?' or escaped/else/if:ch in "iLmsu#!=<"/call:walk_to_end {lead}
All of these are ignorable. Walk to the end of the
group.

## normalize#try~2/while:True/if:escaped/elif:ch == '('/if:ch != '?' or escaped/else/if:ch in "iLmsu#!=<"/elif:ch == ':'/call:non_capturing_groups.append {lead}
Non-capturing group

## normalize#try~2/while:True/if:escaped/elif:ch == '('/if:ch != '?' or escaped/else/if:ch in "iLmsu#!=<"/elif:ch != 'P'/raise:ValueError {lead}
Anything else, other than a named group, is something
we cannot reverse.

## normalize#try~2/while:True/if:escaped/elif:ch == '('/if:ch != '?' or escaped/else/if:ch in "iLmsu#!=<"/else/if:ch == '<' {lead}
We are in a named capturing group. Extra the name and
then skip to the end.

## normalize#try~2/while:True/if:escaped/elif:ch == '('/if:ch != '?' or escaped/else/if:ch in "iLmsu#!=<"/else/if:ch == '<'/else {lead}
We are in a named backreference.

## normalize#try~2/while:True/if:escaped/elif:ch == '('/if:ch != '?' or escaped/else/if:ch in "iLmsu#!=<"/else/if:terminal_char != ')' {lead}
Named backreferences have already consumed the
parenthesis.

## normalize#try~2/while:True/if:escaped/elif:ch in "*?+{"/assign:count, ch {lead}
Quantifiers affect the previous item in the result list.

## normalize#try~2/while:True/if:escaped/elif:ch in "*?+{"/if:ch/assign:consume_next {lead}
We had to look ahead, but it wasn't need to compute the
quantifier, so use this character next time around the
main loop.

## normalize#try~2/while:True/if:escaped/elif:ch in "*?+{"/if:count == 0/if:contains(result[-1], Group)/assign:result[-1] {lead}
If we are quantifying a capturing group (or
something containing such a group) and the minimum is
zero, we must also handle the case of one occurrence
being present. All the quantifiers (except {0,0},
which we conveniently ignore) that have a 0 minimum
also allow a single occurrence.

## normalize#try~2/while:True/if:escaped/else/call:result.append {lead}
Anything else is a literal.

## normalize#try~2/except:NotImplementedError/return {lead}
A case of using the disjunctive form. No results for you!

## next_char {doc}

    An iterator that yields the next character from "pattern_iter", respecting
    escape sequences. An escaped character is replaced by a representative of
    its class (e.g. \w -> "x"). If the escaped character is one that is
    skipped, it is not returned (the next character is returned instead).

    Yields the next character, along with a boolean indicating whether it is a
    raw (unescaped) character or not.
    

## walk_to_end {doc}

    The iterator is currently inside a capturing group. We want to walk to the
    close of this group, skipping over any nested groups and handling escaped
    parentheses correctly.
    

## get_quantifier {doc}

    Parse a quantifier from the input, where "ch" is the first character in the
    quantifier.

    Returns the minimum number of occurrences permitted by the quantifier and
    either None or the next character from the input_iter if the next character
    is not part of the quantifier.
    

## get_quantifier#try {lead}
Consume the trailing '?', if necessary.

## contains {doc}

    Returns True if the "source" contains an instance of "inst". False,
    otherwise.
    

## flatten_result {doc}

    Turns the given source sequence into a list of reg-exp possibilities and
    their arguments. Returns a list of strings and a list of argument lists.
    Each of the two lists will be of the same length.
    
