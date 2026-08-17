---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Handles the "LaTeX" unit format.


## Latex {doc}

    Output LaTeX to display the unit based on IAU style guidelines.

    Attempts to follow the `IAU Style Manual
    <https://www.iau.org/static/publications/stylemanual1989.pdf>`_.
    

## Latex._get_unit_name#assign:name {lead}
Do not use super() to help latex_inline subclass.

## Latex._get_unit_name#if:name == unit.name/return {lead}
This doesn't escape arbitrary LaTeX strings, but it should
be good enough for unit names which are required to be alpha
+ "_" anyway.

## Latex._format_unit_power#if:power != 1/if:re.match(r".*\^{[^}]*}$", name) {lead}
If the LaTeX representation of the base unit already ends with
a superscript, we need to spell out the unit to avoid double
superscripts. For example, the logic below ensures that
`u.deg**2` returns `deg^{2}` instead of `{}^{\circ}^{2}`.

## Latex._format_unit_power#if:power != 1/if:re.match(r".*\^{[^}]*}$", name) {trail}
ends w/ superscript?

## LatexInline {doc}

    Output LaTeX to display the unit based on IAU style guidelines with negative
    powers.

    Attempts to follow the `IAU Style Manual
    <https://www.iau.org/static/publications/stylemanual1989.pdf>`_ and the
    `ApJ and AJ style guide
    <https://journals.aas.org/manuscript-preparation/>`_.
    
