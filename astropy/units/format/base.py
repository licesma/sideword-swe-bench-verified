from . import utils


class Base:

    registry = {}
    _space = " "
    _scale_unit_separator = " "

    def __new__(cls, *args, **kwargs):
        return cls

    def __init_subclass__(cls, **kwargs):
        if "name" not in cls.__dict__:
            cls.name = cls.__name__.lower()

        Base.registry[cls.name] = cls
        super().__init_subclass__(**kwargs)

    @classmethod
    def _get_unit_name(cls, unit):
        return unit.get_format_name(cls.name)

    @classmethod
    def format_exponential_notation(cls, val, format_spec="g"):
        return format(val, format_spec)

    @classmethod
    def _format_superscript(cls, number):
        return f"({number})" if "/" in number or "." in number else number

    @classmethod
    def _format_unit_power(cls, unit, power=1):
        name = cls._get_unit_name(unit)
        if power != 1:
            name += cls._format_superscript(utils.format_power(power))
        return name

    @classmethod
    def _format_unit_list(cls, units):
        return cls._space.join(
            cls._format_unit_power(base_, power) for base_, power in units
        )

    @classmethod
    def _format_fraction(cls, scale, numerator, denominator, *, fraction="inline"):
        if not (fraction is True or fraction == "inline"):
            raise ValueError(
                "format {cls.name!r} only supports inline fractions,"
                f"not fraction={fraction!r}."
            )

        if cls._space in denominator:
            denominator = f"({denominator})"
        if scale and numerator == "1":
            return f"{scale}/ {denominator}"
        return f"{scale}{numerator} / {denominator}"

    @classmethod
    def to_string(cls, unit, *, fraction=True):
        if unit.scale == 1:
            s = ""
        else:
            s = cls.format_exponential_notation(unit.scale)

        if len(unit.bases):
            if s:
                s += cls._scale_unit_separator
            if fraction:
                numerator, denominator = utils.get_grouped_by_powers(
                    unit.bases, unit.powers
                )
            else:
                numerator = list(zip(unit.bases, unit.powers))
                denominator = []
            if len(denominator):
                if len(numerator):
                    numerator = cls._format_unit_list(numerator)
                else:
                    numerator = "1"
                denominator = cls._format_unit_list(denominator)
                s = cls._format_fraction(s, numerator, denominator, fraction=fraction)
            else:
                s += cls._format_unit_list(numerator)

        return s

    @classmethod
    def parse(cls, s):
        raise NotImplementedError(f"Can not parse with {cls.__name__} format")
