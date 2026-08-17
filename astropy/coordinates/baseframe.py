

import copy
import inspect
import warnings
from collections import defaultdict, namedtuple

import numpy as np

from astropy import units as u
from astropy.utils import ShapedLikeNDArray, check_broadcast

from astropy.utils.decorators import deprecated, format_doc, lazyproperty
from astropy.utils.exceptions import AstropyDeprecationWarning, AstropyWarning

from . import representation as r
from .angles import Angle
from .attributes import Attribute
from .transformations import TransformGraph

__all__ = [
    "BaseCoordinateFrame",
    "frame_transform_graph",
    "GenericFrame",
    "RepresentationMapping",
]


frame_transform_graph = TransformGraph()


def _get_repr_cls(value):
    if value in r.REPRESENTATION_CLASSES:
        value = r.REPRESENTATION_CLASSES[value]
    elif not isinstance(value, type) or not issubclass(value, r.BaseRepresentation):
        raise ValueError(
            f"Representation is {value!r} but must be a BaseRepresentation class "
            f"or one of the string aliases {list(r.REPRESENTATION_CLASSES)}"
        )
    return value


def _get_diff_cls(value):
    if value in r.DIFFERENTIAL_CLASSES:
        value = r.DIFFERENTIAL_CLASSES[value]
    elif not isinstance(value, type) or not issubclass(value, r.BaseDifferential):
        raise ValueError(
            f"Differential is {value!r} but must be a BaseDifferential class "
            f"or one of the string aliases {list(r.DIFFERENTIAL_CLASSES)}"
        )
    return value


def _get_repr_classes(base, **differentials):
    base = _get_repr_cls(base)
    repr_classes = {"base": base}

    for name, differential_type in differentials.items():
        if differential_type == "base":
            differential_type = r.DIFFERENTIAL_CLASSES.get(base.get_name(), None)

        elif differential_type in r.DIFFERENTIAL_CLASSES:
            differential_type = r.DIFFERENTIAL_CLASSES[differential_type]

        elif differential_type is not None and (
            not isinstance(differential_type, type)
            or not issubclass(differential_type, r.BaseDifferential)
        ):
            raise ValueError(
                "Differential is {differential_type!r} but must be a BaseDifferential"
                f" class or one of the string aliases {list(r.DIFFERENTIAL_CLASSES)}"
            )
        repr_classes[name] = differential_type
    return repr_classes


_RepresentationMappingBase = namedtuple(
    "RepresentationMapping", ("reprname", "framename", "defaultunit")
)


class RepresentationMapping(_RepresentationMappingBase):

    def __new__(cls, reprname, framename, defaultunit="recommended"):
        return super().__new__(cls, reprname, framename, defaultunit)


base_doc = """{__doc__}
    Parameters
    ----------
    data : `~astropy.coordinates.BaseRepresentation` subclass instance
        A representation object or ``None`` to have no data (or use the
        coordinate component arguments, see below).
    {components}
    representation_type : `~astropy.coordinates.BaseRepresentation` subclass, str, optional
        A representation class or string name of a representation class. This
        sets the expected input representation class, thereby changing the
        expected keyword arguments for the data passed in. For example, passing
        ``representation_type='cartesian'`` will make the classes expect
        position data with cartesian names, i.e. ``x, y, z`` in most cases
        unless overridden via ``frame_specific_representation_info``. To see this
        frame's names, check out ``<this frame>().representation_info``.
    differential_type : `~astropy.coordinates.BaseDifferential` subclass, str, dict, optional
        A differential class or dictionary of differential classes (currently
        only a velocity differential with key 's' is supported). This sets the
        expected input differential class, thereby changing the expected keyword
        arguments of the data passed in. For example, passing
        ``differential_type='cartesian'`` will make the classes expect velocity
        data with the argument names ``v_x, v_y, v_z`` unless overridden via
        ``frame_specific_representation_info``. To see this frame's names,
        check out ``<this frame>().representation_info``.
    copy : bool, optional
        If `True` (default), make copies of the input coordinate arrays.
        Can only be passed in as a keyword argument.
    {footer}
"""

_components = """
    *args, **kwargs
        Coordinate components, with names that depend on the subclass.
"""


@format_doc(base_doc, components=_components, footer="")
class BaseCoordinateFrame(ShapedLikeNDArray):

    default_representation = None
    default_differential = None

    frame_specific_representation_info = {}

    frame_attributes = {}

    def __init_subclass__(cls, **kwargs):
        default_repr = getattr(cls, "default_representation", None)
        default_diff = getattr(cls, "default_differential", None)
        repr_info = getattr(cls, "frame_specific_representation_info", None)
        if default_repr is None or isinstance(default_repr, property):
            default_repr = getattr(cls, "_default_representation", None)

        if default_diff is None or isinstance(default_diff, property):
            default_diff = getattr(cls, "_default_differential", None)

        if repr_info is None or isinstance(repr_info, property):
            repr_info = getattr(cls, "_frame_specific_representation_info", None)

        repr_info = cls._infer_repr_info(repr_info)

        cls._create_readonly_property(
            "default_representation",
            default_repr,
            "Default representation for position data",
        )
        cls._create_readonly_property(
            "default_differential",
            default_diff,
            "Default representation for differential data (e.g., velocity)",
        )
        cls._create_readonly_property(
            "frame_specific_representation_info",
            copy.deepcopy(repr_info),
            "Mapping for frame-specific component names",
        )

        frame_attrs = {}
        for basecls in reversed(cls.__bases__):
            if issubclass(basecls, BaseCoordinateFrame):
                frame_attrs.update(basecls.frame_attributes)

        for k, v in cls.__dict__.items():
            if isinstance(v, Attribute):
                frame_attrs[k] = v

        cls.frame_attributes = frame_attrs

        if not hasattr(cls, "name"):
            cls.name = cls.__name__.lower()
        elif BaseCoordinateFrame not in cls.__bases__ and cls.name in [
            getattr(base, "name", None) for base in cls.__bases__
        ]:
            cls.name = cls.__name__.lower()

        cls._frame_class_cache = {}

        super().__init_subclass__(**kwargs)

        cls.get_frame_attr_defaults()

    def __init__(
        self,
        *args,
        copy=True,
        representation_type=None,
        differential_type=None,
        **kwargs,
    ):
        self._attr_names_with_defaults = []

        self._representation = self._infer_representation(
            representation_type, differential_type
        )
        self._data = self._infer_data(args, copy, kwargs)


        values = {}
        for fnm, fdefault in self.get_frame_attr_defaults().items():

            if fnm in kwargs:
                value = kwargs.pop(fnm)
                setattr(self, "_" + fnm, value)
                values[fnm] = getattr(self, fnm)
            else:
                setattr(self, "_" + fnm, fdefault)
                self._attr_names_with_defaults.append(fnm)

        if kwargs:
            raise TypeError(
                f"Coordinate frame {self.__class__.__name__} got unexpected "
                f"keywords: {list(kwargs)}"
            )

        if self._data is None:
            shapes = {
                fnm: value.shape
                for fnm, value in values.items()
                if getattr(value, "shape", ())
            }
            if shapes:
                if len(shapes) > 1:
                    try:
                        self._no_data_shape = check_broadcast(*shapes.values())
                    except ValueError as err:
                        raise ValueError(
                            f"non-scalar attributes with inconsistent shapes: {shapes}"
                        ) from err

                    for fnm in shapes:
                        getattr(self, fnm)
                else:
                    self._no_data_shape = shapes.popitem()[1]

            else:
                self._no_data_shape = ()

        if self._data is not None:
            if "s" in self._data.differentials:
                key = (
                    self._data.__class__.__name__,
                    self._data.differentials["s"].__class__.__name__,
                    False,
                )
            else:
                key = (self._data.__class__.__name__, False)

            self.cache["representation"][key] = self._data

    def _infer_representation(self, representation_type, differential_type):
        if representation_type is None and differential_type is None:
            return {"base": self.default_representation, "s": self.default_differential}

        if representation_type is None:
            representation_type = self.default_representation

        if inspect.isclass(differential_type) and issubclass(
            differential_type, r.BaseDifferential
        ):
            differential_type = {"s": differential_type}

        elif isinstance(differential_type, str):
            diff_cls = r.DIFFERENTIAL_CLASSES[differential_type]
            differential_type = {"s": diff_cls}

        elif differential_type is None:
            if representation_type == self.default_representation:
                differential_type = {"s": self.default_differential}
            else:
                differential_type = {"s": "base"}

        return _get_repr_classes(representation_type, **differential_type)

    def _infer_data(self, args, copy, kwargs):
        representation_data = None
        differential_data = None

        args = list(args)
        if args and (isinstance(args[0], r.BaseRepresentation) or args[0] is None):
            representation_data = args.pop(0)
            if len(args) > 0:
                raise TypeError(
                    "Cannot create a frame with both a representation object "
                    "and other positional arguments"
                )

            if representation_data is not None:
                diffs = representation_data.differentials
                differential_data = diffs.get("s", None)
                if (differential_data is None and len(diffs) > 0) or (
                    differential_data is not None and len(diffs) > 1
                ):
                    raise ValueError(
                        "Multiple differentials are associated with the representation"
                        " object passed in to the frame initializer. Only a single"
                        f" velocity differential is supported. Got: {diffs}"
                    )

        else:
            representation_cls = self.get_representation_cls()
            repr_kwargs = {}
            for nmkw, nmrep in self.representation_component_names.items():
                if len(args) > 0:
                    repr_kwargs[nmrep] = args.pop(0)
                elif nmkw in kwargs:
                    repr_kwargs[nmrep] = kwargs.pop(nmkw)


            if repr_kwargs:
                if repr_kwargs.get("distance", True) is None:
                    del repr_kwargs["distance"]

                if (
                    issubclass(representation_cls, r.SphericalRepresentation)
                    and "distance" not in repr_kwargs
                ):
                    representation_cls = representation_cls._unit_representation

                try:
                    representation_data = representation_cls(copy=copy, **repr_kwargs)
                except TypeError as e:
                    try:
                        representation_data = representation_cls._unit_representation(
                            copy=copy, **repr_kwargs
                        )
                    except Exception:
                        msg = str(e)
                        names = self.get_representation_component_names()
                        for frame_name, repr_name in names.items():
                            msg = msg.replace(repr_name, frame_name)
                        msg = msg.replace("__init__()", f"{self.__class__.__name__}()")
                        e.args = (msg,)
                        raise e

            differential_cls = self.get_representation_cls("s")
            diff_component_names = self.get_representation_component_names("s")
            diff_kwargs = {}
            for nmkw, nmrep in diff_component_names.items():
                if len(args) > 0:
                    diff_kwargs[nmrep] = args.pop(0)
                elif nmkw in kwargs:
                    diff_kwargs[nmrep] = kwargs.pop(nmkw)

            if diff_kwargs:
                if (
                    hasattr(differential_cls, "_unit_differential")
                    and "d_distance" not in diff_kwargs
                ):
                    differential_cls = differential_cls._unit_differential

                elif len(diff_kwargs) == 1 and "d_distance" in diff_kwargs:
                    differential_cls = r.RadialDifferential

                try:
                    differential_data = differential_cls(copy=copy, **diff_kwargs)
                except TypeError as e:
                    msg = str(e)
                    names = self.get_representation_component_names("s")
                    for frame_name, repr_name in names.items():
                        msg = msg.replace(repr_name, frame_name)
                    msg = msg.replace("__init__()", f"{self.__class__.__name__}()")
                    e.args = (msg,)
                    raise

        if len(args) > 0:
            raise TypeError(
                "{}.__init__ had {} remaining unhandled arguments".format(
                    self.__class__.__name__, len(args)
                )
            )

        if representation_data is None and differential_data is not None:
            raise ValueError(
                "Cannot pass in differential component data "
                "without positional (representation) data."
            )

        if differential_data:
            for comp in representation_data.components:
                if (diff_comp := f"d_{comp}") in differential_data.components:
                    current_repr_unit = representation_data._units[comp]
                    current_diff_unit = differential_data._units[diff_comp]
                    expected_unit = current_repr_unit / u.s
                    if not current_diff_unit.is_equivalent(expected_unit):
                        for (
                            key,
                            val,
                        ) in self.get_representation_component_names().items():
                            if val == comp:
                                current_repr_name = key
                                break
                        for key, val in self.get_representation_component_names(
                            "s"
                        ).items():
                            if val == diff_comp:
                                current_diff_name = key
                                break
                        raise ValueError(
                            f'{current_repr_name} has unit "{current_repr_unit}" with'
                            f' physical type "{current_repr_unit.physical_type}", but'
                            f" {current_diff_name} has incompatible unit"
                            f' "{current_diff_unit}" with physical type'
                            f' "{current_diff_unit.physical_type}" instead of the'
                            f' expected "{(expected_unit).physical_type}".'
                        )

            representation_data = representation_data.with_differentials(
                {"s": differential_data}
            )

        return representation_data

    @classmethod
    def _infer_repr_info(cls, repr_info):
        if repr_info is None:
            repr_info = {}

        for cls_or_name in tuple(repr_info.keys()):
            if isinstance(cls_or_name, str):
                _cls = _get_repr_cls(cls_or_name)
                repr_info[_cls] = repr_info.pop(cls_or_name)

        repr_info.setdefault(
            r.SphericalRepresentation,
            [RepresentationMapping("lon", "lon"), RepresentationMapping("lat", "lat")],
        )

        sph_component_map = {
            m.reprname: m.framename for m in repr_info[r.SphericalRepresentation]
        }

        repr_info.setdefault(
            r.SphericalCosLatDifferential,
            [
                RepresentationMapping(
                    "d_lon_coslat",
                    "pm_{lon}_cos{lat}".format(**sph_component_map),
                    u.mas / u.yr,
                ),
                RepresentationMapping(
                    "d_lat", "pm_{lat}".format(**sph_component_map), u.mas / u.yr
                ),
                RepresentationMapping("d_distance", "radial_velocity", u.km / u.s),
            ],
        )

        repr_info.setdefault(
            r.SphericalDifferential,
            [
                RepresentationMapping(
                    "d_lon", "pm_{lon}".format(**sph_component_map), u.mas / u.yr
                ),
                RepresentationMapping(
                    "d_lat", "pm_{lat}".format(**sph_component_map), u.mas / u.yr
                ),
                RepresentationMapping("d_distance", "radial_velocity", u.km / u.s),
            ],
        )

        repr_info.setdefault(
            r.CartesianDifferential,
            [
                RepresentationMapping("d_x", "v_x", u.km / u.s),
                RepresentationMapping("d_y", "v_y", u.km / u.s),
                RepresentationMapping("d_z", "v_z", u.km / u.s),
            ],
        )

        repr_info.setdefault(
            r.UnitSphericalRepresentation, repr_info[r.SphericalRepresentation]
        )

        repr_info.setdefault(
            r.UnitSphericalCosLatDifferential, repr_info[r.SphericalCosLatDifferential]
        )

        repr_info.setdefault(
            r.UnitSphericalDifferential, repr_info[r.SphericalDifferential]
        )

        return repr_info

    @classmethod
    def _create_readonly_property(cls, attr_name, value, doc=None):
        private_attr = "_" + attr_name

        def getter(self):
            return getattr(self, private_attr)

        setattr(cls, private_attr, value)
        setattr(cls, attr_name, property(getter, doc=doc))

    @lazyproperty
    def cache(self):
        return defaultdict(dict)

    @property
    def data(self):
        if self._data is None:
            raise ValueError(
                f'The frame object "{self!r}" does not have associated data'
            )
        return self._data

    @property
    def has_data(self):
        return self._data is not None

    @property
    def shape(self):
        return self.data.shape if self.has_data else self._no_data_shape

    def __len__(self):
        return len(self.data)

    def __bool__(self):
        return self.has_data and self.size > 0

    @property
    def size(self):
        return self.data.size

    @property
    def isscalar(self):
        return self.has_data and self.data.isscalar

    @classmethod
    def get_frame_attr_defaults(cls):
        return {name: getattr(cls, name) for name in cls.frame_attributes}

    @deprecated(
        "5.2",
        alternative="get_frame_attr_defaults",
        message=(
            "The {func}() {obj_type} is deprecated and may be removed in a future"
            " version. Use {alternative}() to obtain a dict of frame attribute names"
            " and default values."
            " The fastest way to obtain the names is frame_attributes.keys()"
        ),
    )
    @classmethod
    def get_frame_attr_names(cls):
        return cls.get_frame_attr_defaults()

    def get_representation_cls(self, which="base"):
        if which is not None:
            return self._representation[which]
        else:
            return self._representation

    def set_representation_cls(self, base=None, s="base"):
        if base is None:
            base = self._representation["base"]
        self._representation = _get_repr_classes(base=base, s=s)

    representation_type = property(
        fget=get_representation_cls,
        fset=set_representation_cls,
        doc="""The representation class used for this frame's data.

        This will be a subclass from `~astropy.coordinates.BaseRepresentation`.
        Can also be *set* using the string name of the representation. If you
        wish to set an explicit differential class (rather than have it be
        inferred), use the ``set_representation_cls`` method.
        """,
    )

    @property
    def differential_type(self):
        return self.get_representation_cls("s")

    @differential_type.setter
    def differential_type(self, value):
        self.set_representation_cls(s=value)

    @classmethod
    def _get_representation_info(cls):

        if (
            cls._frame_class_cache.get("last_reprdiff_hash", None)
            != r.get_reprdiff_cls_hash()
        ):
            repr_attrs = {}
            for repr_diff_cls in list(r.REPRESENTATION_CLASSES.values()) + list(
                r.DIFFERENTIAL_CLASSES.values()
            ):
                repr_attrs[repr_diff_cls] = {"names": [], "units": []}
                for c, c_cls in repr_diff_cls.attr_classes.items():
                    repr_attrs[repr_diff_cls]["names"].append(c)
                    rec_unit = u.deg if issubclass(c_cls, Angle) else None
                    repr_attrs[repr_diff_cls]["units"].append(rec_unit)

            for (
                repr_diff_cls,
                mappings,
            ) in cls._frame_specific_representation_info.items():
                nms = repr_attrs[repr_diff_cls]["names"]
                uns = repr_attrs[repr_diff_cls]["units"]
                comptomap = {m.reprname: m for m in mappings}
                for i, c in enumerate(repr_diff_cls.attr_classes.keys()):
                    if c in comptomap:
                        mapp = comptomap[c]
                        nms[i] = mapp.framename

                        if not (
                            isinstance(mapp.defaultunit, str)
                            and mapp.defaultunit == "recommended"
                        ):
                            uns[i] = mapp.defaultunit

                repr_attrs[repr_diff_cls]["names"] = tuple(nms)
                repr_attrs[repr_diff_cls]["units"] = tuple(uns)

            cls._frame_class_cache["representation_info"] = repr_attrs
            cls._frame_class_cache["last_reprdiff_hash"] = r.get_reprdiff_cls_hash()
        return cls._frame_class_cache["representation_info"]

    @lazyproperty
    def representation_info(self):
        return self._get_representation_info()

    def get_representation_component_names(self, which="base"):
        out = {}
        repr_or_diff_cls = self.get_representation_cls(which)
        if repr_or_diff_cls is None:
            return out
        data_names = repr_or_diff_cls.attr_classes.keys()
        repr_names = self.representation_info[repr_or_diff_cls]["names"]
        for repr_name, data_name in zip(repr_names, data_names):
            out[repr_name] = data_name
        return out

    def get_representation_component_units(self, which="base"):
        out = {}
        repr_or_diff_cls = self.get_representation_cls(which)
        if repr_or_diff_cls is None:
            return out
        repr_attrs = self.representation_info[repr_or_diff_cls]
        repr_names = repr_attrs["names"]
        repr_units = repr_attrs["units"]
        for repr_name, repr_unit in zip(repr_names, repr_units):
            if repr_unit:
                out[repr_name] = repr_unit
        return out

    representation_component_names = property(get_representation_component_names)

    representation_component_units = property(get_representation_component_units)

    def _replicate(self, data, copy=False, **kwargs):
        if inspect.isclass(data):
            raise TypeError(
                "Class passed as data instead of a representation instance. If you"
                " called frame.representation, this returns the representation class."
                " frame.data returns the instantiated object - you may want to  use"
                " this instead."
            )
        if copy and data is not None:
            data = data.copy()

        for attr in self.frame_attributes:
            if attr not in self._attr_names_with_defaults and attr not in kwargs:
                value = getattr(self, attr)
                if copy:
                    value = value.copy()

                kwargs[attr] = value

        return self.__class__(data, copy=False, **kwargs)

    def replicate(self, copy=False, **kwargs):
        return self._replicate(self.data, copy=copy, **kwargs)

    def replicate_without_data(self, copy=False, **kwargs):
        return self._replicate(None, copy=copy, **kwargs)

    def realize_frame(self, data, **kwargs):
        return self._replicate(data, **kwargs)

    def represent_as(self, base, s="base", in_frame_units=False):
        """
        Generate and return a new representation of this frame's `data`
        as a Representation object.

        Note: In order to make an in-place change of the representation
        of a Frame or SkyCoord object, set the ``representation``
        attribute of that object to the desired new representation, or
        use the ``set_representation_cls`` method to also set the differential.

        Parameters
        ----------
        base : subclass of BaseRepresentation or string
            The type of representation to generate.  Must be a *class*
            (not an instance), or the string name of the representation
            class.
        s : subclass of `~astropy.coordinates.BaseDifferential`, str, optional
            Class in which any velocities should be represented. Must be
            a *class* (not an instance), or the string name of the
            differential class.  If equal to 'base' (default), inferred from
            the base class.  If `None`, all velocity information is dropped.
        in_frame_units : bool, keyword-only
            Force the representation units to match the specified units
            particular to this frame

        Returns
        -------
        newrep : BaseRepresentation-derived object
            A new representation object of this frame's `data`.

        Raises
        ------
        AttributeError
            If this object had no `data`

        Examples
        --------
        >>> from astropy import units as u
        >>> from astropy.coordinates import SkyCoord, CartesianRepresentation
        >>> coord = SkyCoord(0*u.deg, 0*u.deg)
        >>> coord.represent_as(CartesianRepresentation)  # doctest: +FLOAT_CMP
        <CartesianRepresentation (x, y, z) [dimensionless]
                (1., 0., 0.)>

        >>> coord.representation_type = CartesianRepresentation
        >>> coord  # doctest: +FLOAT_CMP
        <SkyCoord (ICRS): (x, y, z) [dimensionless]
            (1., 0., 0.)>
        """
        if isinstance(s, bool):
            warnings.warn(
                "The argument position for `in_frame_units` in `represent_as` has"
                " changed. Use as a keyword argument if needed.",
                AstropyWarning,
            )
            in_frame_units = s
            s = "base"

        repr_classes = _get_repr_classes(base=base, s=s)
        representation_cls = repr_classes["base"]
        if "s" in self.data.differentials:
            if s == "base" and (
                self.data.differentials["s"].__class__
                in representation_cls._compatible_differentials
            ):
                differential_cls = self.data.differentials["s"].__class__
            else:
                differential_cls = repr_classes["s"]
        elif s is None or s == "base":
            differential_cls = None
        else:
            raise TypeError(
                "Frame data has no associated differentials (i.e. the frame has no"
                " velocity data) - represent_as() only accepts a new representation."
            )

        if differential_cls:
            cache_key = (
                representation_cls.__name__,
                differential_cls.__name__,
                in_frame_units,
            )
        else:
            cache_key = (representation_cls.__name__, in_frame_units)

        cached_repr = self.cache["representation"].get(cache_key)
        if not cached_repr:
            if differential_cls:
                if (
                    isinstance(self.data, r.UnitSphericalRepresentation)
                    and issubclass(representation_cls, r.CartesianRepresentation)
                    and not isinstance(
                        self.data.differentials["s"],
                        (
                            r.UnitSphericalDifferential,
                            r.UnitSphericalCosLatDifferential,
                            r.RadialDifferential,
                        ),
                    )
                ):
                    raise u.UnitConversionError(
                        "need a distance to retrieve a cartesian representation "
                        "when both radial velocity and proper motion are present, "
                        "since otherwise the units cannot match."
                    )

                data = self.data.represent_as(representation_cls, differential_cls)
                diff = data.differentials["s"]
            else:
                data = self.data.represent_as(representation_cls)

            new_attrs = self.representation_info.get(representation_cls)
            if new_attrs and in_frame_units:
                datakwargs = {comp: getattr(data, comp) for comp in data.components}
                for comp, new_attr_unit in zip(data.components, new_attrs["units"]):
                    if new_attr_unit:
                        datakwargs[comp] = datakwargs[comp].to(new_attr_unit)
                data = data.__class__(copy=False, **datakwargs)

            if differential_cls:
                data_diff = self.data.differentials["s"]

                new_attrs = self.representation_info.get(differential_cls)
                if new_attrs and in_frame_units:
                    diffkwargs = {comp: getattr(diff, comp) for comp in diff.components}
                    for comp, new_attr_unit in zip(diff.components, new_attrs["units"]):
                        if (
                            isinstance(
                                data_diff,
                                (
                                    r.UnitSphericalDifferential,
                                    r.UnitSphericalCosLatDifferential,
                                ),
                            )
                            and comp not in data_diff.__class__.attr_classes
                        ):
                            continue

                        elif (
                            isinstance(data_diff, r.RadialDifferential)
                            and comp not in data_diff.__class__.attr_classes
                        ):
                            continue

                        if new_attr_unit and hasattr(diff, comp):
                            try:
                                diffkwargs[comp] = diffkwargs[comp].to(new_attr_unit)
                            except Exception:
                                pass

                    diff = diff.__class__(copy=False, **diffkwargs)

                    data._differentials.update({"s": diff})

            self.cache["representation"][cache_key] = data

        return self.cache["representation"][cache_key]

    def transform_to(self, new_frame):
        from .errors import ConvertError

        if self._data is None:
            raise ValueError("Cannot transform a frame with no data")

        if (
            getattr(self.data, "differentials", None)
            and hasattr(self, "obstime")
            and hasattr(new_frame, "obstime")
            and np.any(self.obstime != new_frame.obstime)
        ):
            raise NotImplementedError(
                "You cannot transform a frame that has velocities to another frame at a"
                " different obstime. If you think this should (or should not) be"
                " possible, please comment at"
                " https://github.com/astropy/astropy/issues/6280"
            )

        if inspect.isclass(new_frame):
            warnings.warn(
                "Transforming a frame instance to a frame class (as opposed to another "
                "frame instance) will not be supported in the future.  Either "
                "explicitly instantiate the target frame, or first convert the source "
                "frame instance to a `astropy.coordinates.SkyCoord` and use its "
                "`transform_to()` method.",
                AstropyDeprecationWarning,
            )
            new_frame = new_frame()

        if hasattr(new_frame, "_sky_coord_frame"):
            new_frame = new_frame._sky_coord_frame

        trans = frame_transform_graph.get_transform(self.__class__, new_frame.__class__)
        if trans is None:
            if new_frame is self.__class__:
                return new_frame.realize_frame(self.data)
            msg = "Cannot transform from {0} to {1}"
            raise ConvertError(msg.format(self.__class__, new_frame.__class__))
        return trans(self, new_frame)

    def is_transformable_to(self, new_frame):
        new_frame_cls = new_frame if inspect.isclass(new_frame) else new_frame.__class__
        trans = frame_transform_graph.get_transform(self.__class__, new_frame_cls)

        if trans is None:
            if new_frame_cls is self.__class__:
                return "same"
            else:
                return False
        else:
            return True

    def is_frame_attr_default(self, attrnm):
        return attrnm in self._attr_names_with_defaults

    @staticmethod
    def _frameattr_equiv(left_fattr, right_fattr):
        if left_fattr is right_fattr:
            return True
        elif left_fattr is None or right_fattr is None:
            return False

        left_is_repr = isinstance(left_fattr, r.BaseRepresentationOrDifferential)
        right_is_repr = isinstance(right_fattr, r.BaseRepresentationOrDifferential)
        if left_is_repr and right_is_repr:
            if getattr(left_fattr, "differentials", False) or getattr(
                right_fattr, "differentials", False
            ):
                warnings.warn(
                    "Two representation frame attributes were checked for equivalence"
                    " when at least one of them has differentials.  This yields False"
                    " even if the underlying representations are equivalent (although"
                    " this may change in future versions of Astropy)",
                    AstropyWarning,
                )
                return False
            if isinstance(right_fattr, left_fattr.__class__):
                return np.all(
                    [
                        (getattr(left_fattr, comp) == getattr(right_fattr, comp))
                        for comp in left_fattr.components
                    ]
                )
            else:
                return np.all(
                    left_fattr.to_cartesian().xyz == right_fattr.to_cartesian().xyz
                )
        elif left_is_repr or right_is_repr:
            return False

        left_is_coord = isinstance(left_fattr, BaseCoordinateFrame)
        right_is_coord = isinstance(right_fattr, BaseCoordinateFrame)
        if left_is_coord and right_is_coord:
            if left_fattr.is_equivalent_frame(right_fattr):
                return np.all(left_fattr == right_fattr)
            else:
                return False
        elif left_is_coord or right_is_coord:
            return False

        return np.all(left_fattr == right_fattr)

    def is_equivalent_frame(self, other):
        if self.__class__ == other.__class__:
            for frame_attr_name in self.frame_attributes:
                if not self._frameattr_equiv(
                    getattr(self, frame_attr_name), getattr(other, frame_attr_name)
                ):
                    return False
            return True
        elif not isinstance(other, BaseCoordinateFrame):
            raise TypeError(
                "Tried to do is_equivalent_frame on something that isn't a frame"
            )
        else:
            return False

    def __repr__(self):
        frameattrs = self._frame_attrs_repr()
        data_repr = self._data_repr()

        if frameattrs:
            frameattrs = f" ({frameattrs})"

        if data_repr:
            return f"<{self.__class__.__name__} Coordinate{frameattrs}: {data_repr}>"
        else:
            return f"<{self.__class__.__name__} Frame{frameattrs}>"

    def _data_repr(self):
        if not self.has_data:
            return ""

        if self.representation_type:
            if hasattr(self.representation_type, "_unit_representation") and isinstance(
                self.data, self.representation_type._unit_representation
            ):
                rep_cls = self.data.__class__
            else:
                rep_cls = self.representation_type

            if "s" in self.data.differentials:
                dif_cls = self.get_representation_cls("s")
                dif_data = self.data.differentials["s"]
                if isinstance(
                    dif_data,
                    (
                        r.UnitSphericalDifferential,
                        r.UnitSphericalCosLatDifferential,
                        r.RadialDifferential,
                    ),
                ):
                    dif_cls = dif_data.__class__

            else:
                dif_cls = None

            data = self.represent_as(rep_cls, dif_cls, in_frame_units=True)

            data_repr = repr(data)
            part1, _, remainder = data_repr.partition("(")
            if remainder != "":
                comp_str, _, part2 = remainder.partition(")")
                comp_names = comp_str.split(", ")
                invnames = {
                    nmrepr: nmpref
                    for nmpref, nmrepr in self.representation_component_names.items()
                }
                for i, name in enumerate(comp_names):
                    comp_names[i] = invnames.get(name, name)
                data_repr = part1 + "(" + ", ".join(comp_names) + ")" + part2

        else:
            data = self.data
            data_repr = repr(self.data)

        if data_repr.startswith("<" + data.__class__.__name__):
            data_repr = data_repr[(len(data.__class__.__name__) + 2) : -1]
        else:
            data_repr = "Data:\n" + data_repr

        if "s" in self.data.differentials:
            data_repr_spl = data_repr.split("\n")
            if "has differentials" in data_repr_spl[-1]:
                diffrepr = repr(data.differentials["s"]).split("\n")
                if diffrepr[0].startswith("<"):
                    diffrepr[0] = " " + " ".join(diffrepr[0].split(" ")[1:])
                for frm_nm, rep_nm in self.get_representation_component_names(
                    "s"
                ).items():
                    diffrepr[0] = diffrepr[0].replace(rep_nm, frm_nm)
                if diffrepr[-1].endswith(">"):
                    diffrepr[-1] = diffrepr[-1][:-1]
                data_repr_spl[-1] = "\n".join(diffrepr)

            data_repr = "\n".join(data_repr_spl)

        return data_repr

    def _frame_attrs_repr(self):
        attr_strs = []
        for attribute_name in self.frame_attributes:
            attr = getattr(self, attribute_name)
            if hasattr(attr, "_astropy_repr_in_frame"):
                attrstr = attr._astropy_repr_in_frame()
            else:
                attrstr = str(attr)
            attr_strs.append(f"{attribute_name}={attrstr}")

        return ", ".join(attr_strs)

    def _apply(self, method, *args, **kwargs):

        def apply_method(value):
            if isinstance(value, ShapedLikeNDArray):
                return value._apply(method, *args, **kwargs)
            else:
                if callable(method):
                    return method(value, *args, **kwargs)
                else:
                    return getattr(value, method)(*args, **kwargs)

        new = super().__new__(self.__class__)
        if hasattr(self, "_representation"):
            new._representation = self._representation.copy()
        new._attr_names_with_defaults = self._attr_names_with_defaults.copy()

        for attr in self.frame_attributes:
            _attr = "_" + attr
            if attr in self._attr_names_with_defaults:
                setattr(new, _attr, getattr(self, _attr))
            else:
                value = getattr(self, _attr)
                if getattr(value, "shape", ()):
                    value = apply_method(value)
                elif method == "copy" or method == "flatten":
                    value = copy.copy(value)

                setattr(new, _attr, value)

        if self.has_data:
            new._data = apply_method(self.data)
        else:
            new._data = None
            shapes = [
                getattr(new, "_" + attr).shape
                for attr in new.frame_attributes
                if (
                    attr not in new._attr_names_with_defaults
                    and getattr(getattr(new, "_" + attr), "shape", ())
                )
            ]
            if shapes:
                new._no_data_shape = (
                    check_broadcast(*shapes) if len(shapes) > 1 else shapes[0]
                )
            else:
                new._no_data_shape = ()

        return new

    def __setitem__(self, item, value):
        if self.__class__ is not value.__class__:
            raise TypeError(
                f"can only set from object of same class: {self.__class__.__name__} vs."
                f" {value.__class__.__name__}"
            )

        if not self.is_equivalent_frame(value):
            raise ValueError("can only set frame item from an equivalent frame")

        if value._data is None:
            raise ValueError("can only set frame with value that has data")

        if self._data is None:
            raise ValueError("cannot set frame which has no data")

        if self.shape == ():
            raise TypeError(
                f"scalar '{self.__class__.__name__}' frame object "
                "does not support item assignment"
            )

        if self._data is None:
            raise ValueError("can only set frame if it has data")

        if self._data.__class__ is not value._data.__class__:
            raise TypeError(
                "can only set from object of same class: "
                f"{self._data.__class__.__name__} vs. {value._data.__class__.__name__}"
            )

        if self._data._differentials:
            if self._data._differentials.keys() != value._data._differentials.keys():
                raise ValueError("setitem value must have same differentials")

            for key, self_diff in self._data._differentials.items():
                if self_diff.__class__ is not value._data._differentials[key].__class__:
                    raise TypeError(
                        "can only set from object of same class: "
                        f"{self_diff.__class__.__name__} vs. "
                        f"{value._data._differentials[key].__class__.__name__}"
                    )

        self._data[item] = value._data


        self.cache.clear()

    def __dir__(self):
        return sorted(
            set(super().__dir__())
            | set(self.representation_component_names)
            | set(self.get_representation_component_names("s"))
        )

    def __getattr__(self, attr):
        if attr.startswith("_"):
            return self.__getattribute__(attr)

        repr_names = self.representation_component_names
        if attr in repr_names:
            if self._data is None:
                self.data

            rep = self.represent_as(self.representation_type, in_frame_units=True)
            val = getattr(rep, repr_names[attr])
            return val

        diff_names = self.get_representation_component_names("s")
        if attr in diff_names:
            if self._data is None:
                self.data
            rep = self.represent_as(
                in_frame_units=True, **self.get_representation_cls(None)
            )
            val = getattr(rep.differentials["s"], diff_names[attr])
            return val

        return self.__getattribute__(attr)

    def __setattr__(self, attr, value):
        if not attr.startswith("_"):
            if hasattr(self, "representation_info"):
                repr_attr_names = set()
                for representation_attr in self.representation_info.values():
                    repr_attr_names.update(representation_attr["names"])

                if attr in repr_attr_names:
                    raise AttributeError(f"Cannot set any frame attribute {attr}")

        super().__setattr__(attr, value)

    def __eq__(self, value):
        if not isinstance(value, BaseCoordinateFrame):
            return NotImplemented

        is_equiv = self.is_equivalent_frame(value)

        if self._data is None and value._data is None:
            return is_equiv

        if not is_equiv:
            raise TypeError(
                "cannot compare: objects must have equivalent frames: "
                f"{self.replicate_without_data()} vs. {value.replicate_without_data()}"
            )

        if (value._data is None) != (self._data is None):
            raise ValueError(
                "cannot compare: one frame has data and the other does not"
            )

        return self._data == value._data

    def __ne__(self, value):
        return np.logical_not(self == value)

    def separation(self, other):
        from .angle_utilities import angular_separation
        from .angles import Angle

        self_unit_sph = self.represent_as(r.UnitSphericalRepresentation)
        other_transformed = other.transform_to(self)
        other_unit_sph = other_transformed.represent_as(r.UnitSphericalRepresentation)

        sep = angular_separation(
            self_unit_sph.lon, self_unit_sph.lat, other_unit_sph.lon, other_unit_sph.lat
        )
        return Angle(sep, unit=u.degree)

    def separation_3d(self, other):
        from .distances import Distance

        if issubclass(self.data.__class__, r.UnitSphericalRepresentation):
            raise ValueError(
                "This object does not have a distance; cannot compute 3d separation."
            )

        other_in_self_system = other.transform_to(self)

        if issubclass(other_in_self_system.__class__, r.UnitSphericalRepresentation):
            raise ValueError(
                "The other object does not have a distance; "
                "cannot compute 3d separation."
            )

        self_car = self.data.without_differentials().represent_as(
            r.CartesianRepresentation
        )
        other_car = other_in_self_system.data.without_differentials().represent_as(
            r.CartesianRepresentation
        )
        dist = (self_car - other_car).norm()
        if dist.unit == u.one:
            return dist
        else:
            return Distance(dist)

    @property
    def cartesian(self):
        return self.represent_as("cartesian", in_frame_units=True)

    @property
    def cylindrical(self):
        return self.represent_as("cylindrical", in_frame_units=True)

    @property
    def spherical(self):
        return self.represent_as("spherical", in_frame_units=True)

    @property
    def sphericalcoslat(self):
        return self.represent_as("spherical", "sphericalcoslat", in_frame_units=True)

    @property
    def velocity(self):
        if "s" not in self.data.differentials:
            raise ValueError(
                "Frame has no associated velocity (Differential) data information."
            )

        return self.cartesian.differentials["s"]

    @property
    def proper_motion(self):
        if "s" not in self.data.differentials:
            raise ValueError(
                "Frame has no associated velocity (Differential) data information."
            )

        sph = self.represent_as("spherical", "sphericalcoslat", in_frame_units=True)
        pm_lon = sph.differentials["s"].d_lon_coslat
        pm_lat = sph.differentials["s"].d_lat
        return (
            np.stack((pm_lon.value, pm_lat.to(pm_lon.unit).value), axis=0) * pm_lon.unit
        )

    @property
    def radial_velocity(self):
        if "s" not in self.data.differentials:
            raise ValueError(
                "Frame has no associated velocity (Differential) data information."
            )

        sph = self.represent_as("spherical", in_frame_units=True)
        return sph.differentials["s"].d_distance


class GenericFrame(BaseCoordinateFrame):

    name = None

    def __init__(self, frame_attrs):
        self.frame_attributes = {}
        for name, default in frame_attrs.items():
            self.frame_attributes[name] = Attribute(default)
            setattr(self, "_" + name, default)

        super().__init__(None)

    def __getattr__(self, name):
        if "_" + name in self.__dict__:
            return getattr(self, "_" + name)
        else:
            raise AttributeError(f"no {name}")

    def __setattr__(self, name, value):
        if name in self.frame_attributes:
            raise AttributeError(f"can't set frame attribute '{name}'")
        else:
            super().__setattr__(name, value)
