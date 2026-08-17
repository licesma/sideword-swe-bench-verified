---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:re {lead}
This file defines the AngleFormatterLocator class which is a class that
provides both a method for a formatter and one for a locator, for a given
label spacing. The advantage of keeping the two connected is that we need to
make sure that the formatter can correctly represent the spacing requested and
vice versa. For example, a format of dd:mm cannot work with a tick spacing
that is not a multiple of one arcminute.

## CUSTOM_UNITS {lead}
Units with custom representations - see the note where it is used inside
AngleFormatterLocator.formatter for more details.

## BaseFormatterLocator {doc}

    A joint formatter/locator
    

## AngleFormatterLocator {doc}

    A joint formatter/locator
    

## AngleFormatterLocator.locator#if:self.values is not None/return {lead}
values were manually specified

## AngleFormatterLocator.locator#if:self.values is not None/else/if:value_min == value_max {lead}
In the special case where value_min is the same as value_max, we
don't locate any ticks. This can occur for example when taking a
slice for a cube (along the dimension sliced). We return a
non-zero spacing in case the caller needs to format a single
coordinate, e.g. for mousover.

## AngleFormatterLocator.locator#if:self.values is not None/else/if:self.spacing is not None/assign:spacing_value {lead}
spacing was manually specified

## AngleFormatterLocator.locator#if:self.values is not None/else/if:self.spacing is not None/elif:self.number is not None/assign:dv {lead~1}
number of ticks was specified, work out optimal spacing

## AngleFormatterLocator.locator#if:self.values is not None/else/if:self.spacing is not None/elif:self.number is not None/assign:dv {lead~2}
first compute the exact spacing

## AngleFormatterLocator.locator#if:self.values is not None/else/if:self.spacing is not None/elif:self.number is not None/if:self.format is not None and dv < self.base_spacing/assign:spacing_value {lead}
if the spacing is less than the minimum spacing allowed by the format, simply
use the format precision instead.

## AngleFormatterLocator.locator#if:self.values is not None/else/if:self.spacing is not None/elif:self.number is not None/if:self.format is not None and dv < self.base_spacing/else/if:self.decimal {lead}
otherwise we clip to the nearest 'sensible' spacing

## AngleFormatterLocator.locator#if:self.values is not None/else/assign:values {lead}
We now find the interval values as multiples of the spacing and
generate the tick positions from this.

## AngleFormatterLocator.formatter#if:len(values) > 0/if:self.format is None/if:decimal/assign:spacing {lead}
Here we assume the spacing can be arbitrary, so for example
1.000223 degrees, in which case we don't want to have a
format that rounds to degrees. So we find the number of
decimal places we get from representing the spacing as a
string in the desired units. The easiest way to find
the smallest number of decimal places required is to
format the number as a decimal float and strip any zeros
from the end. We do this rather than just trusting e.g.
str() because str(15.) == 15.0. We format using 10 decimal
places by default before stripping the zeros since this
corresponds to a resolution of less than a microarcecond,
which should be sufficient.

## AngleFormatterLocator.formatter#if:len(values) > 0/if:decimal/if:self.show_decimal_unit {lead}
At the moment, the Angle class doesn't have a consistent way
to always convert angles to strings in decimal form with
symbols for units (instead of e.g 3arcsec). So as a workaround
we take advantage of the fact that Angle.to_string converts
the unit to a string manually when decimal=False and the unit
is not strictly u.degree or u.hourangle

## AngleFormatterLocator.formatter#if:len(values) > 0/if:decimal/else/if:unit == u.degree/else/if:format == 'ascii'/else/assign:sep {lead}
Here we still use LaTeX but this is for Matplotlib's
LaTeX engine - we can't use fmt='latex' as this
doesn't produce LaTeX output that respects the fonts.

## ScalarFormatterLocator {doc}

    A joint formatter/locator
    

## ScalarFormatterLocator.locator#if:self.values is not None/return {lead}
values were manually specified

## ScalarFormatterLocator.locator#if:self.values is not None/else/if:value_min == value_max {lead}
In the special case where value_min is the same as value_max, we
don't locate any ticks. This can occur for example when taking a
slice for a cube (along the dimension sliced).

## ScalarFormatterLocator.locator#if:self.values is not None/else/if:self.spacing is not None/assign:spacing {lead}
spacing was manually specified

## ScalarFormatterLocator.locator#if:self.values is not None/else/if:self.spacing is not None/elif:self.number is not None/assign:dv {lead~1}
number of ticks was specified, work out optimal spacing

## ScalarFormatterLocator.locator#if:self.values is not None/else/if:self.spacing is not None/elif:self.number is not None/assign:dv {lead~2}
first compute the exact spacing

## ScalarFormatterLocator.locator#if:self.values is not None/else/if:self.spacing is not None/elif:self.number is not None/if:self.format is not None and (not self.format.startswith('%')) and dv < self.base_spacing/assign:spacing {lead}
if the spacing is less than the minimum spacing allowed by the format, simply
use the format precision instead.

## ScalarFormatterLocator.locator#if:self.values is not None/else/assign:values {lead}
We now find the interval values as multiples of the spacing and
generate the tick positions from this
