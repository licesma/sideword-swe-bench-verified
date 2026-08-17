---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Handles the "LaTeX" unit format.


## Latex {doc}

    Output LaTeX to display the unit based on IAU style guidelines.

    Attempts to follow the `IAU Style Manual
    <https://www.iau.org/static/publications/stylemanual1989.pdf>`_.
    

## Latex._latex_escape#return {lead}
This doesn't escape arbitrary LaTeX strings, but it should
be good enough for unit names which are required to be alpha
+ "_" anyway.

## Latex._format_unit_list#for:base, power in units/if:power == 1/else/if:re.match(r".*\^{[^}]*}$", base_latex) {lead}
If the LaTeX representation of the base unit already ends with
a superscript, we need to spell out the unit to avoid double
superscripts. For example, the logic below ensures that
`u.deg**2` returns `deg^{2}` instead of `{}^{\circ}^{2}`.

## Latex._format_unit_list#for:base, power in units/if:power == 1/else/if:re.match(r".*\^{[^}]*}$", base_latex) {trail}
ends w/ superscript?

## Latex.format_exponential_notation {doc}

        Formats a value in exponential notation for LaTeX.

        Parameters
        ----------
        val : number
            The value to be formatted

        format_spec : str, optional
            Format used to split up mantissa and exponent

        Returns
        -------
        latex_string : str
            The value in exponential notation in a format suitable for LaTeX.
        

## Latex.format_exponential_notation#if:np.isfinite(val)/else/if:np.isnan(val)/elif:val > 0/return {lead}
positive infinity

## Latex.format_exponential_notation#if:np.isfinite(val)/else/if:np.isnan(val)/else/return {lead}
negative infinity

## LatexInline {doc}

    Output LaTeX to display the unit based on IAU style guidelines with negative
    powers.

    Attempts to follow the `IAU Style Manual
    <https://www.iau.org/static/publications/stylemanual1989.pdf>`_ and the
    `ApJ and AJ style guide
    <https://journals.aas.org/manuscript-preparation/>`_.
    
