---
style: plain
---

## <module> {doc}

=====================
Fixing too many ticks
=====================

One common cause for unexpected tick behavior is passing a list of strings
instead of numbers or datetime objects. This can easily happen without notice
when reading in a comma-delimited text file. Matplotlib treats lists of strings
as *categorical* variables
(:doc:`/gallery/lines_bars_and_markers/categorical_variables`), and by default
puts one tick per category, and plots them in the order in which they are
supplied.  If this is not desired, the solution is to convert the strings to
a numeric type as in the following examples.



## <module>#import:matplotlib.pyplot {lead}
\###########################################################################
Example 1: Strings can lead to an unexpected order of number ticks
------------------------------------------------------------------

## <module>#assign:x~2 {lead}
convert to numbers:

## <module>#assign:fig, ax~2 {lead}
\###########################################################################
Example 2: Strings can lead to very many ticks
----------------------------------------------
If *x* has 100 elements, all strings, then we would have 100 (unreadable)
ticks, and again the solution is to convert the strings to floats:

## <module>#assign:fig, ax~3 {lead}
\###########################################################################
Example 3: Strings can lead to an unexpected order of datetime ticks
--------------------------------------------------------------------
A common case is when dates are read from a CSV file, they need to be
converted from strings to datetime objects to get the proper date locators
and formatters.

## <module>#assign:x~5 {lead}
convert to datetime64
