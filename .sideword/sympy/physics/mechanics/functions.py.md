---
style: plain
---

## mprint {lead}
These are functions that we've moved and renamed during extracting the
basic vector calculus code from the mechanics packages.

## mechanics_printing {doc}

    Initializes time derivative printing for all SymPy objects in
    mechanics module.
    

## _crawl {doc}
Crawl the expression tree, and apply func to every node.

## _sub_func {doc}
Perform direct matching substitution, ignoring derivatives.

## _tan_repl_func {doc}
Replace tan with sin/cos.

## _smart_subs {doc}
Performs subs, checking for conditions that may result in `nan` or
    `oo`, and attempts to simplify them out.

    The expression tree is traversed twice, and the following steps are
    performed on each expression node:
    - First traverse:
        Replace all `tan` with `sin/cos`.
    - Second traverse:
        If node is a fraction, check if the denominator evaluates to 0.
        If so, attempt to simplify it out. Then if node is in sub_dict,
        sub in the corresponding value.

## _smart_subs._recurser#assign:num, den {lead}
Decompose the expression into num, den

## _smart_subs._recurser#if:den != 1/assign:denom_subbed {lead}
If there is a non trivial denominator, we need to handle it

## _smart_subs._recurser#if:den != 1/if:denom_subbed.evalf() == 0/assign:expr {lead}
If denom is 0 after this, attempt to simplify the bad expr

## _smart_subs._recurser#if:den != 1/if:denom_subbed.evalf() == 0/else/assign:num_subbed {lead}
Expression won't result in nan, find numerator

## _smart_subs._recurser#assign:val {lead}
We have to crawl the tree manually, because `expr` may have been
modified in the simplify step. First, perform subs as normal:

## _fraction_decomp {doc}
Return num, den such that expr = num/den

## _f_list_parser {doc}
Parses the provided forcelist composed of items
    of the form (obj, force).
    Returns a tuple containing:
        vel_list: The velocity (ang_vel for Frames, vel for Points) in
                the provided reference frame.
        f_list: The forces.

    Used internally in the KanesMethod and LagrangesMethod classes.
    
