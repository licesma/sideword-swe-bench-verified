

import re

from . import console, utils


class Latex(console.Console):

    _space = r"\,"
    _scale_unit_separator = r"\,"
    _times = r" \times "

    @classmethod
    def _get_unit_name(cls, unit):
        name = unit.get_format_name("latex")
        if name == unit.name:
            return name.replace("_", r"\_")
        else:
            return name

    @classmethod
    def _format_mantissa(cls, m):
        return m.replace("nan", r"{\rm NaN}").replace("inf", r"\infty")

    @classmethod
    def _format_superscript(cls, number):
        return f"^{{{number}}}"

    @classmethod
    def _format_unit_power(cls, unit, power=1):
        name = cls._get_unit_name(unit)
        if power != 1:
            if re.match(r".*\^{[^}]*}$", name):
                name = unit.short_names[0]
            name += cls._format_superscript(utils.format_power(power))
        return name

    @classmethod
    def _format_fraction(cls, scale, numerator, denominator, *, fraction="multiline"):
        if fraction != "multiline":
            return super()._format_fraction(
                scale, numerator, denominator, fraction=fraction
            )

        return rf"{scale}\frac{{{numerator}}}{{{denominator}}}"

    @classmethod
    def to_string(cls, unit, fraction="multiline"):
        s = super().to_string(unit, fraction=fraction)
        return rf"$\mathrm{{{s}}}$"


class LatexInline(Latex):

    name = "latex_inline"

    @classmethod
    def to_string(cls, unit, fraction=False):
        return super().to_string(unit, fraction=fraction)
