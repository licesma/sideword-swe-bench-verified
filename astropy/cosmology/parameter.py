
import copy

import astropy.units as u
from astropy.utils.decorators import deprecated_attribute, deprecated_renamed_argument

__all__ = ["Parameter"]


class Parameter:
    r"""Cosmological parameter (descriptor).

    Should only be used with a :class:`~astropy.cosmology.Cosmology` subclass.

    Parameters
    ----------
    derived : bool (optional, keyword-only)
        Whether the Parameter is 'derived', default `False`.
        Derived parameters behave similarly to normal parameters, but are not
        sorted by the |Cosmology| signature (probably not there) and are not
        included in all methods. For reference, see ``Ode0`` in
        ``FlatFLRWMixin``, which removes :math:`\Omega_{de,0}`` as an
        independent parameter (:math:`\Omega_{de,0} \equiv 1 - \Omega_{tot}`).
    unit : unit-like or None (optional, keyword-only)
        The `~astropy.units.Unit` for the Parameter. If None (default) no
        unit as assumed.
    equivalencies : `~astropy.units.Equivalency` or sequence thereof
        Unit equivalencies for this Parameter.
    fvalidate : callable[[object, object, Any], Any] or str (optional, keyword-only)
        Function to validate the Parameter value from instances of the
        cosmology class. If "default", uses default validator to assign units
        (with equivalencies), if Parameter has units.
        For other valid string options, see ``Parameter._registry_validators``.
        'fvalidate' can also be set through a decorator with
        :meth:`~astropy.cosmology.Parameter.validator`.
    fmt : str (optional, keyword-only)
        `format` specification, used when making string representation
        of the containing Cosmology.
        See https://docs.python.org/3/library/string.html#formatspec

        .. deprecated::  5.1

    doc : str or None (optional, keyword-only)
        Parameter description.

    Examples
    --------
    For worked examples see :class:`~astropy.cosmology.FLRW`.
    """

    _registry_validators = {}

    @deprecated_renamed_argument("fmt", None, since="5.1")
    def __init__(
        self,
        *,
        derived=False,
        unit=None,
        equivalencies=[],
        fvalidate="default",
        fmt="",
        doc=None,
    ):
        self._attr_name = self._attr_name_private = None

        self._derived = derived
        self._format_spec = str(fmt)
        self.__doc__ = doc

        self._unit = u.Unit(unit) if unit is not None else None
        self._equivalencies = equivalencies

        self._fvalidate_in = fvalidate
        if callable(fvalidate):
            pass
        elif fvalidate in self._registry_validators:
            fvalidate = self._registry_validators[fvalidate]
        elif isinstance(fvalidate, str):
            raise ValueError(
                f"`fvalidate`, if str, must be in {self._registry_validators.keys()}"
            )
        else:
            raise TypeError(
                f"`fvalidate` must be a function or {self._registry_validators.keys()}"
            )
        self._fvalidate = fvalidate

    def __set_name__(self, cosmo_cls, name):
        self._attr_name = name
        self._attr_name_private = "_" + name

    @property
    def name(self):
        return self._attr_name

    @property
    def unit(self):
        return self._unit

    @property
    def equivalencies(self):
        return self._equivalencies

    format_spec = deprecated_attribute("format_spec", since="5.1")

    @property
    def derived(self):
        return self._derived


    def __get__(self, cosmology, cosmo_cls=None):
        if cosmology is None:
            return self
        return getattr(cosmology, self._attr_name_private)

    def __set__(self, cosmology, value):
        if hasattr(cosmology, self._attr_name_private):
            raise AttributeError(f"can't set attribute {self._attr_name} again")

        value = self.validate(cosmology, copy.deepcopy(value))

        if hasattr(value, "setflags"):
            value.setflags(write=False)

        setattr(cosmology, self._attr_name_private, value)


    @property
    def fvalidate(self):
        return self._fvalidate

    def validator(self, fvalidate):
        return self.clone(fvalidate=fvalidate)

    def validate(self, cosmology, value):
        return self.fvalidate(cosmology, self, value)

    @classmethod
    def register_validator(cls, key, fvalidate=None):
        if key in cls._registry_validators:
            raise KeyError(f"validator {key!r} already registered with Parameter.")

        if fvalidate is not None:
            cls._registry_validators[key] = fvalidate
            return fvalidate

        def register(fvalidate):
            cls._registry_validators[key] = fvalidate
            return fvalidate

        return register


    def _get_init_arguments(self, processed=False):
        kw = {
            "derived": self.derived,
            "unit": self.unit,
            "equivalencies": self.equivalencies,
            "fvalidate": self.fvalidate if processed else self._fvalidate_in,
            "doc": self.__doc__,
        }
        if self._format_spec:
            kw["fmt"] = self._format_spec
        return kw

    def clone(self, **kw):
        """Clone this `Parameter`, changing any constructor argument.

        Parameters
        ----------
        **kw
            Passed to constructor. The current values, eg. ``fvalidate`` are
            used as the default values, so an empty ``**kw`` is an exact copy.

        Examples
        --------
        >>> p = Parameter()
        >>> p
        Parameter(derived=False, unit=None, equivalencies=[],
                  fvalidate='default', doc=None)

        >>> p.clone(unit="km")
        Parameter(derived=False, unit=Unit("km"), equivalencies=[],
                  fvalidate='default', doc=None)
        """
        kwargs = {**self._get_init_arguments(), **kw}
        cloned = type(self)(**kwargs)
        cloned._attr_name = self._attr_name
        cloned._attr_name_private = self._attr_name_private

        return cloned

    def __eq__(self, other):
        """Check Parameter equality. Only equal to other Parameter objects.

        Returns
        -------
        NotImplemented or True
            `True` if equal, `NotImplemented` otherwise. This allows `other` to
            be check for equality with ``other.__eq__``.

        Examples
        --------
        >>> p1, p2 = Parameter(unit="km"), Parameter(unit="km")
        >>> p1 == p2
        True

        >>> p3 = Parameter(unit="km / s")
        >>> p3 == p1
        False

        >>> p1 != 2
        True
        """
        if not isinstance(other, Parameter):
            return NotImplemented
        return (self._get_init_arguments(True) == other._get_init_arguments(True)) and (
            self.name == other.name
        )

    def __repr__(self):
        return "Parameter({})".format(
            ", ".join(f"{k}={v!r}" for k, v in self._get_init_arguments().items())
        )




@Parameter.register_validator("default")
def _validate_with_unit(cosmology, param, value):
    if param.unit is not None:
        with u.add_enabled_equivalencies(param.equivalencies):
            value = u.Quantity(value, param.unit)
    return value


@Parameter.register_validator("float")
def _validate_to_float(cosmology, param, value):
    value = _validate_with_unit(cosmology, param, value)
    return float(value)


@Parameter.register_validator("scalar")
def _validate_to_scalar(cosmology, param, value):
    value = _validate_with_unit(cosmology, param, value)
    if not value.isscalar:
        raise ValueError(f"{param.name} is a non-scalar quantity")
    return value


@Parameter.register_validator("non-negative")
def _validate_non_negative(cosmology, param, value):
    value = _validate_to_float(cosmology, param, value)
    if value < 0.0:
        raise ValueError(f"{param.name} cannot be negative.")
    return value
