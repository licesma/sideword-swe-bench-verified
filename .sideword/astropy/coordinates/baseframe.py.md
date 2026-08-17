---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Framework and base classes for coordinate frames/"low-level" coordinate
classes.


## <module>#import:copy {lead}
Standard library

## <module>#import:numpy {lead}
Dependencies

## <module>#import:astropy.utils.decorators {lead}
Project

## frame_transform_graph {lead}
the graph used for all transformations between frames

## _get_repr_cls {doc}

    Return a valid representation class from ``value`` or raise exception.
    

## _get_diff_cls {doc}

    Return a valid differential class from ``value`` or raise exception.

    As originally created, this is only used in the SkyCoord initializer, so if
    that is refactored, this function my no longer be necessary.
    

## _get_repr_classes {doc}
Get valid representation and differential classes.

    Parameters
    ----------
    base : str or `~astropy.coordinates.BaseRepresentation` subclass
        class for the representation of the base coordinates.  If a string,
        it is looked up among the known representation classes.
    **differentials : dict of str or `~astropy.coordinates.BaseDifferentials`
        Keys are like for normal differentials, i.e., 's' for a first
        derivative in time, etc.  If an item is set to `None`, it will be
        guessed from the base class.

    Returns
    -------
    repr_classes : dict of subclasses
        The base class is keyed by 'base'; the others by the keys of
        ``diffferentials``.
    

## _get_repr_classes#for:name, differential_type in differentials.items()/if:differential_type == "base"/assign:differential_type {lead}
We don't want to fail for this case.

## RepresentationMapping {doc}

    This `~collections.namedtuple` is used with the
    ``frame_specific_representation_info`` attribute to tell frames what
    attribute names (and default units) to use for a particular representation.
    ``reprname`` and ``framename`` should be strings, while ``defaultunit`` can
    be either an astropy unit, the string ``'recommended'`` (which is degrees
    for Angles, nothing otherwise), or None (to indicate that no unit mapping
    should be done).
    

## RepresentationMapping.__new__#return {lead}
this trick just provides some defaults

## BaseCoordinateFrame {doc}

    The base class for coordinate frames.

    This class is intended to be subclassed to create instances of specific
    systems.  Subclasses can implement the following attributes:

    * `default_representation`
        A subclass of `~astropy.coordinates.BaseRepresentation` that will be
        treated as the default representation of this frame.  This is the
        representation assumed by default when the frame is created.

    * `default_differential`
        A subclass of `~astropy.coordinates.BaseDifferential` that will be
        treated as the default differential class of this frame.  This is the
        differential class assumed by default when the frame is created.

    * `~astropy.coordinates.Attribute` class attributes
       Frame attributes such as ``FK4.equinox`` or ``FK4.obstime`` are defined
       using a descriptor class.  See the narrative documentation or
       built-in classes code for details.

    * `frame_specific_representation_info`
        A dictionary mapping the name or class of a representation to a list of
        `~astropy.coordinates.RepresentationMapping` objects that tell what
        names and default units should be used on this frame for the components
        of that representation.

    Unless overridden via `frame_specific_representation_info`, velocity name
    defaults are:

      * ``pm_{lon}_cos{lat}``, ``pm_{lat}`` for `~astropy.coordinates.SphericalCosLatDifferential` velocity components
      * ``pm_{lon}``, ``pm_{lat}`` for `~astropy.coordinates.SphericalDifferential` velocity components
      * ``radial_velocity`` for any ``d_distance`` component
      * ``v_{x,y,z}`` for `~astropy.coordinates.CartesianDifferential` velocity components

    where ``{lon}`` and ``{lat}`` are the frame names of the angular components.
    

## BaseCoordinateFrame.frame_specific_representation_info {lead}
Specifies special names and units for representation and differential
attributes.

## BaseCoordinateFrame.frame_attributes {post}
Default empty frame_attributes dict

## BaseCoordinateFrame.__init_subclass__#assign:default_repr {lead}
We first check for explicitly set values for these:

## BaseCoordinateFrame.__init_subclass__#if:default_repr is None or isinstance(default_repr, property) {lead}
Then, to make sure this works for subclasses-of-subclasses, we also
have to check for cases where the attribute names have already been
replaced by underscore-prefaced equivalents by the logic below:

## BaseCoordinateFrame.__init_subclass__#call:cls._create_readonly_property~1 {lead}
Make read-only properties for the frame class attributes that should
be read-only to make them immutable after creation.
We copy attributes instead of linking to make sure there's no
accidental cross-talk between classes

## BaseCoordinateFrame.__init_subclass__#assign:frame_attrs {lead}
Set the frame attributes. We first construct the attributes from
superclasses, going in reverse order to keep insertion order,
and then add any attributes from the frame now being defined
(if any old definitions are overridden, this keeps the order).
Note that we cannot simply start with the inherited frame_attributes
since we could be a mixin between multiple coordinate frames.
TODO: Should this be made to use readonly_prop_factory as well or
would it be inconvenient for getting the frame_attributes from
classes?

## BaseCoordinateFrame.__init_subclass__#if:not hasattr(cls, "name") {lead}
Deal with setting the name of the frame:

## BaseCoordinateFrame.__init_subclass__#if:not hasattr(cls, "name")/elif:BaseCoordinateFrame not in cls.__bases__ and cls.name in [ getattr(base, "name", None) for base in cls.__bases__ ]/assign:cls.name {lead}
This may be a subclass of a subclass of BaseCoordinateFrame,
like ICRS(BaseRADecFrame). In this case, cls.name will have been
set by init_subclass

## BaseCoordinateFrame.__init_subclass__#assign:cls._frame_class_cache {lead}
A cache that *must be unique to each frame class* - it is
insufficient to share them with superclasses, hence the need to put
them in the meta

## BaseCoordinateFrame.__init_subclass__#call:cls.get_frame_attr_defaults {lead}
call this once here to initialize defaults
(via FrameAttribute.__get__/convert_input)

## BaseCoordinateFrame._data#arg:args {trail}
possibly None.

## BaseCoordinateFrame.__init__#assign:values {lead}
Set frame attributes, if any

## BaseCoordinateFrame.__init__#assign:values {post}
Read-only frame attributes are defined as FrameAttribute
descriptors which are not settable, so set 'real' attributes as
the name prefaced with an underscore.

## BaseCoordinateFrame.__init__#for:fnm, fdefault in self.get_frame_attr_defaults().items()/if:fnm in kwargs/assign:values[fnm] {lead}
Validate attribute by getting it. If the instance has data,
this also checks its shape is OK. If not, we do it below.

## BaseCoordinateFrame.__init__#if:self._data is None {lead}
We do ``is None`` because self._data might evaluate to false for
empty arrays or data == 0

## BaseCoordinateFrame.__init__#if:self._data is None/assign:shapes {lead}
No data: we still need to check that any non-scalar attributes
have consistent shapes. Collect them for all attributes with
size > 1 (which should be array-like and thus have a shape).

## BaseCoordinateFrame.__init__#if:self._data is None/if:shapes/if:len(shapes) > 1/for:fnm in shapes {lead}
Above, we checked that it is possible to broadcast all
shapes.  By getting and thus validating the attributes,
we verify that the attributes can in fact be broadcast.

## BaseCoordinateFrame.__init__#if:self._data is not None {lead}
The logic of this block is not related to the previous one

## BaseCoordinateFrame.__init__#if:self._data is not None/if:"s" in self._data.differentials {lead}
This makes the cache keys backwards-compatible, but also adds
support for having differentials attached to the frame data
representation object.

## BaseCoordinateFrame.__init__#if:self._data is not None/if:"s" in self._data.differentials/assign:key {lead}
TODO: assumes a velocity unit differential

## BaseCoordinateFrame.__init__#if:self._data is not None/assign:self.cache["representation"][key] {lead}
Set up representation cache.

## BaseCoordinateFrame._infer_representation#if:inspect.isclass(differential_type) and issubclass( differential_type, r.BaseDifferential )/assign:differential_type {lead}
TODO: assumes the differential class is for the velocity
differential

## BaseCoordinateFrame._infer_representation#if:inspect.isclass(differential_type) and issubclass( differential_type, r.BaseDifferential )/elif:isinstance(differential_type, str)/assign:diff_cls {lead}
TODO: assumes the differential class is for the velocity
differential

## BaseCoordinateFrame._infer_representation#if:inspect.isclass(differential_type) and issubclass( differential_type, r.BaseDifferential )/elif:differential_type is None/if:representation_type == self.default_representation/else/assign:differential_type/key:s {trail}
see set_representation_cls()

## BaseCoordinateFrame._infer_data#assign:representation_data {lead}
if not set below, this is a frame with no data

## BaseCoordinateFrame._infer_data#assign:args/arg:args {trail}
need to be able to pop them

## BaseCoordinateFrame._infer_data#if:args and (isinstance(args[0], r.BaseRepresentation) or args[0] is None)/assign:representation_data/arg:0 {trail}
This can still be None

## BaseCoordinateFrame._infer_data#if:args and (isinstance(args[0], r.BaseRepresentation) or args[0] is None)/else/assign:repr_kwargs {lead}
Get any representation data passed in to the frame initializer
using keyword or positional arguments for the component names

## BaseCoordinateFrame._infer_data#if:args and (isinstance(args[0], r.BaseRepresentation) or args[0] is None)/else/for:nmkw, nmrep in self.representation_component_names.items()/if:len(args) > 0/assign:repr_kwargs[nmrep] {lead}
first gather up positional args

## BaseCoordinateFrame._infer_data#if:args and (isinstance(args[0], r.BaseRepresentation) or args[0] is None)/else/if:repr_kwargs {lead}
special-case the Spherical->UnitSpherical if no `distance`

## BaseCoordinateFrame._infer_data#if:args and (isinstance(args[0], r.BaseRepresentation) or args[0] is None)/else/if:repr_kwargs/if:repr_kwargs.get("distance", True) is None {lead}
TODO: determine how to get rid of the part before the "try" -
currently removing it has a performance regression for
unitspherical because of the try-related overhead.
Also frames have no way to indicate what the "distance" is

## BaseCoordinateFrame._infer_data#if:args and (isinstance(args[0], r.BaseRepresentation) or args[0] is None)/else/if:repr_kwargs/try/except:TypeError/try {lead}
this except clause is here to make the names of the
attributes more human-readable.  Without this the names
come from the representation instead of the frame's
attribute names.

## BaseCoordinateFrame._infer_data#if:args and (isinstance(args[0], r.BaseRepresentation) or args[0] is None)/else/assign:differential_cls {lead}
Now we handle the Differential data:
Get any differential data passed in to the frame initializer
using keyword or positional arguments for the component names

## BaseCoordinateFrame._infer_data#if:args and (isinstance(args[0], r.BaseRepresentation) or args[0] is None)/else/for:nmkw, nmrep in diff_component_names.items()/if:len(args) > 0/assign:diff_kwargs[nmrep] {lead}
first gather up positional args

## BaseCoordinateFrame._infer_data#if:args and (isinstance(args[0], r.BaseRepresentation) or args[0] is None)/else/if:diff_kwargs/try/except:TypeError/assign:msg~1 {lead}
this except clause is here to make the names of the
attributes more human-readable.  Without this the names
come from the representation instead of the frame's
attribute names.

## BaseCoordinateFrame._infer_data#if:differential_data/for:comp in representation_data.components {lead}
Check that differential data provided has units compatible
with time-derivative of representation data.
NOTE: there is no dimensionless time while lengths can be
dimensionless (u.dimensionless_unscaled).

## BaseCoordinateFrame._infer_repr_info#if:repr_info is None {lead}
Unless overridden via `frame_specific_representation_info`, velocity
name defaults are (see also docstring for BaseCoordinateFrame):
  * ``pm_{lon}_cos{lat}``, ``pm_{lat}`` for
    `SphericalCosLatDifferential` proper motion components
  * ``pm_{lon}``, ``pm_{lat}`` for `SphericalDifferential` proper
    motion components
  * ``radial_velocity`` for any `d_distance` component
  * ``v_{x,y,z}`` for `CartesianDifferential` velocity components
where `{lon}` and `{lat}` are the frame names of the angular
components.

## BaseCoordinateFrame._infer_repr_info#for:cls_or_name in tuple(repr_info.keys()) {lead}
the tuple() call below is necessary because if it is not there,
the iteration proceeds in a difficult-to-predict manner in the
case that one of the class objects hash is such that it gets
revisited by the iteration.  The tuple() call prevents this by
making the items iterated over fixed regardless of how the dict
changes

## BaseCoordinateFrame._infer_repr_info#for:cls_or_name in tuple(repr_info.keys())/if:isinstance(cls_or_name, str)/assign:_cls {lead}
TODO: this provides a layer of backwards compatibility in
case the key is a string, but now we want explicit classes.

## BaseCoordinateFrame._infer_repr_info#call:repr_info.setdefault~1 {lead}
The default spherical names are 'lon' and 'lat'

## BaseCoordinateFrame._infer_repr_info#call:repr_info.setdefault~5 {lead}
Unit* classes should follow the same naming conventions
TODO: this adds some unnecessary mappings for the Unit classes, so
this could be cleaned up, but in practice doesn't seem to have any
negative side effects

## BaseCoordinateFrame.cache {doc}
Cache for this frame, a dict.

        It stores anything that should be computed from the coordinate data (*not* from
        the frame attributes). This can be used in functions to store anything that
        might be expensive to compute but might be re-used by some other function.
        E.g.::

            if 'user_data' in myframe.cache:
                data = myframe.cache['user_data']
            else:
                myframe.cache['user_data'] = data = expensive_func(myframe.lat)

        If in-place modifications are made to the frame data, the cache should
        be cleared::

            myframe.cache.clear()

        

## BaseCoordinateFrame.data {doc}

        The coordinate data for this object.  If this frame has no data, an
        `ValueError` will be raised.  Use `has_data` to
        check if data is present on this frame object.
        

## BaseCoordinateFrame.has_data {doc}

        True if this frame has `data`, False otherwise.
        

## BaseCoordinateFrame.__len__ {lead}
We have to override the ShapedLikeNDArray definitions, since our shape
does not have to be that of the data.

## BaseCoordinateFrame.get_frame_attr_defaults {doc}
Return a dict with the defaults for each frame attribute.

## BaseCoordinateFrame.get_frame_attr_names {doc}
Return a dict with the defaults for each frame attribute.

## BaseCoordinateFrame.get_representation_cls {doc}
The class used for part of this frame's data.

        Parameters
        ----------
        which : ('base', 's', `None`)
            The class of which part to return.  'base' means the class used to
            represent the coordinates; 's' the first derivative to time, i.e.,
            the class representing the proper motion and/or radial velocity.
            If `None`, return a dict with both.

        Returns
        -------
        representation : `~astropy.coordinates.BaseRepresentation` or `~astropy.coordinates.BaseDifferential`.
        

## BaseCoordinateFrame.set_representation_cls {doc}
Set representation and/or differential class for this frame's data.

        Parameters
        ----------
        base : str, `~astropy.coordinates.BaseRepresentation` subclass, optional
            The name or subclass to use to represent the coordinate data.
        s : `~astropy.coordinates.BaseDifferential` subclass, optional
            The differential subclass to use to represent any velocities,
            such as proper motion and radial velocity.  If equal to 'base',
            which is the default, it will be inferred from the representation.
            If `None`, the representation will drop any differentials.
        

## BaseCoordinateFrame.differential_type~1 {doc}

        The differential used for this frame's data.

        This will be a subclass from `~astropy.coordinates.BaseDifferential`.
        For simultaneous setting of representation and differentials, see the
        ``set_representation_cls`` method.
        

## BaseCoordinateFrame._get_representation_info#param:cls {post}
This exists as a class method only to support handling frame inputs
without units, which are deprecated and will be removed.  This can be
moved into the representation_info property at that time.
note that if so moved, the cache should be acceessed as
self.__class__._frame_class_cache

## BaseCoordinateFrame._get_representation_info#if:cls._frame_class_cache.get("last_reprdiff_hash", None) != r.get_reprdiff_cls_hash()/for:( repr_diff_cls, mappings, ) in cls._frame_specific_representation_info.items()/assign:nms {lead}
take the 'names' and 'units' tuples from repr_attrs,
and then use the RepresentationMapping objects
to update as needed for this frame.

## BaseCoordinateFrame._get_representation_info#if:cls._frame_class_cache.get("last_reprdiff_hash", None) != r.get_reprdiff_cls_hash()/for:( repr_diff_cls, mappings, ) in cls._frame_specific_representation_info.items()/for:i, c in enumerate(repr_diff_cls.attr_classes.keys())/if:c in comptomap/if:not ( isinstance(mapp.defaultunit, str) and mapp.defaultunit == "recommended" ) {lead}
need the isinstance because otherwise if it's a unit it
will try to compare to the unit string representation

## BaseCoordinateFrame._get_representation_info#if:cls._frame_class_cache.get("last_reprdiff_hash", None) != r.get_reprdiff_cls_hash()/for:( repr_diff_cls, mappings, ) in cls._frame_specific_representation_info.items()/for:i, c in enumerate(repr_diff_cls.attr_classes.keys())/if:c in comptomap/if:not ( isinstance(mapp.defaultunit, str) and mapp.defaultunit == "recommended" )/assign:uns[i] {post}
else we just leave it as recommended_units says above

## BaseCoordinateFrame._get_representation_info#if:cls._frame_class_cache.get("last_reprdiff_hash", None) != r.get_reprdiff_cls_hash()/for:( repr_diff_cls, mappings, ) in cls._frame_specific_representation_info.items()/assign:repr_attrs[repr_diff_cls]["names"] {lead}
Convert to tuples so that this can't mess with frame internals

## BaseCoordinateFrame.representation_info {doc}

        A dictionary with the information of what attribute names for this frame
        apply to particular representations.
        

## BaseCoordinateFrame._replicate {doc}
Base for replicating a frame, with possibly different attributes.

        Produces a new instance of the frame using the attributes of the old
        frame (unless overridden) and with the data given.

        Parameters
        ----------
        data : `~astropy.coordinates.BaseRepresentation` or None
            Data to use in the new frame instance.  If `None`, it will be
            a data-less frame.
        copy : bool, optional
            Whether data and the attributes on the old frame should be copied
            (default), or passed on by reference.
        **kwargs
            Any attributes that should be overridden.
        

## BaseCoordinateFrame._replicate#if:inspect.isclass(data) {lead}
This is to provide a slightly nicer error message if the user tries
to use frame_obj.representation instead of frame_obj.data to get the
underlying representation object [e.g., #2890]

## BaseCoordinateFrame.replicate {doc}

        Return a replica of the frame, optionally with new frame attributes.

        The replica is a new frame object that has the same data as this frame
        object and with frame attributes overridden if they are provided as extra
        keyword arguments to this method. If ``copy`` is set to `True` then a
        copy of the internal arrays will be made.  Otherwise the replica will
        use a reference to the original arrays when possible to save memory. The
        internal arrays are normally not changeable by the user so in most cases
        it should not be necessary to set ``copy`` to `True`.

        Parameters
        ----------
        copy : bool, optional
            If True, the resulting object is a copy of the data.  When False,
            references are used where  possible. This rule also applies to the
            frame attributes.
        **kwargs
            Any additional keywords are treated as frame attributes to be set on the
            new frame object.

        Returns
        -------
        frameobj : `~astropy.coordinates.BaseCoordinateFrame` subclass instance
            Replica of this object, but possibly with new frame attributes.
        

## BaseCoordinateFrame.replicate_without_data {doc}

        Return a replica without data, optionally with new frame attributes.

        The replica is a new frame object without data but with the same frame
        attributes as this object, except where overridden by extra keyword
        arguments to this method.  The ``copy`` keyword determines if the frame
        attributes are truly copied vs being references (which saves memory for
        cases where frame attributes are large).

        This method is essentially the converse of `realize_frame`.

        Parameters
        ----------
        copy : bool, optional
            If True, the resulting object has copies of the frame attributes.
            When False, references are used where  possible.
        **kwargs
            Any additional keywords are treated as frame attributes to be set on the
            new frame object.

        Returns
        -------
        frameobj : `~astropy.coordinates.BaseCoordinateFrame` subclass instance
            Replica of this object, but without data and possibly with new frame
            attributes.
        

## BaseCoordinateFrame.realize_frame {doc}

        Generates a new frame with new data from another frame (which may or
        may not have data). Roughly speaking, the converse of
        `replicate_without_data`.

        Parameters
        ----------
        data : `~astropy.coordinates.BaseRepresentation`
            The representation to use as the data for the new frame.
        **kwargs
            Any additional keywords are treated as frame attributes to be set on the
            new frame object. In particular, `representation_type` can be specified.

        Returns
        -------
        frameobj : `~astropy.coordinates.BaseCoordinateFrame` subclass instance
            A new object in *this* frame, with the same frame attributes as
            this one, but with the ``data`` as the coordinate data.

        

## BaseCoordinateFrame.represent_as#if:isinstance(s, bool) {lead}
For backwards compatibility (because in_frame_units used to be the
2nd argument), we check to see if `new_differential` is a boolean. If
it is, we ignore the value of `new_differential` and warn about the
position change

## BaseCoordinateFrame.represent_as#assign:repr_classes {lead}
In the future, we may want to support more differentials, in which
case one probably needs to define **kwargs above and use it here.
But for now, we only care about the velocity.

## BaseCoordinateFrame.represent_as#if:"s" in self.data.differentials {lead}
We only keep velocity information

## BaseCoordinateFrame.represent_as#if:"s" in self.data.differentials/if:s == "base" and ( self.data.differentials["s"].__class__ in representation_cls._compatible_differentials ) {lead}
For the default 'base' option in which _get_repr_classes has
given us a best guess based on the representation class, we only
use it if the class we had already is incompatible.

## BaseCoordinateFrame.represent_as#if:not cached_repr/if:differential_cls~1/if:isinstance(self.data, r.UnitSphericalRepresentation) and issubclass(representation_cls, r.CartesianRepresentation) and not isinstance( self.data.differentials["s"], ( r.UnitSphericalDifferential, r.UnitSphericalCosLatDifferential, r.RadialDifferential, ), ) {lead}
Sanity check to ensure we do not just drop radial
velocity.  TODO: should Representation.represent_as
allow this transformation in the first place?

## BaseCoordinateFrame.represent_as#if:not cached_repr/if:differential_cls~1/assign:data {lead}
TODO NOTE: only supports a single differential

## BaseCoordinateFrame.represent_as#if:not cached_repr/if:differential_cls~1/assign:diff {trail}
TODO: assumes velocity

## BaseCoordinateFrame.represent_as#if:not cached_repr/assign:new_attrs {lead}
If the new representation is known to this frame and has a defined
set of names and units, then use that.

## BaseCoordinateFrame.represent_as#if:not cached_repr/if:differential_cls~2/assign:data_diff {lead}
the original differential

## BaseCoordinateFrame.represent_as#if:not cached_repr/if:differential_cls~2/assign:new_attrs {lead}
If the new differential is known to this frame and has a
defined set of names and units, then use that.

## BaseCoordinateFrame.represent_as#if:not cached_repr/if:differential_cls~2/if:new_attrs and in_frame_units/for:comp, new_attr_unit in zip(diff.components, new_attrs["units"])/if:isinstance( data_diff, ( r.UnitSphericalDifferential, r.UnitSphericalCosLatDifferential, ), ) and comp not in data_diff.__class__.attr_classes {lead}
Some special-casing to treat a situation where the
input data has a UnitSphericalDifferential or a
RadialDifferential. It is re-represented to the
frame's differential class (which might be, e.g., a
dimensional Differential), so we don't want to try to
convert the empty component units

## BaseCoordinateFrame.represent_as#if:not cached_repr/if:differential_cls~2/if:new_attrs and in_frame_units/for:comp, new_attr_unit in zip(diff.components, new_attrs["units"])/if:new_attr_unit and hasattr(diff, comp) {lead}
Try to convert to requested units. Since that might
not be possible (e.g., for a coordinate with proper
motion but without distance, one cannot convert to a
cartesian differential in km/s), we allow the unit
conversion to fail.  See gh-7028 for discussion.

## BaseCoordinateFrame.represent_as#if:not cached_repr/if:differential_cls~2/if:new_attrs and in_frame_units/call:data._differentials.update {lead}
Here we have to bypass using with_differentials() because
it has a validation check. But because
.representation_type and .differential_type don't point to
the original classes, if the input differential is a
RadialDifferential, it usually gets turned into a
SphericalCosLatDifferential (or whatever the default is)
with strange units for the d_lon and d_lat attributes.
This then causes the dictionary key check to fail (i.e.
comparison against `diff._get_deriv_key()`)

## BaseCoordinateFrame.transform_to {doc}

        Transform this object's coordinate data to a new frame.

        Parameters
        ----------
        new_frame : coordinate-like or `~astropy.coordinates.BaseCoordinateFrame` subclass instance
            The frame to transform this coordinate frame into.
            The frame class option is deprecated.

        Returns
        -------
        transframe : coordinate-like
            A new object with the coordinate data represented in the
            ``newframe`` system.

        Raises
        ------
        ValueError
            If there is no possible transformation route.
        

## BaseCoordinateFrame.transform_to#if:inspect.isclass(new_frame)/assign:new_frame {lead}
Use the default frame attributes for this class

## BaseCoordinateFrame.transform_to#if:hasattr(new_frame, "_sky_coord_frame")/assign:new_frame {lead}
Input new_frame is not a frame instance or class and is most
likely a SkyCoord object.

## BaseCoordinateFrame.transform_to#if:trans is None/if:new_frame is self.__class__/return {lead}
no special transform needed, but should update frame info

## BaseCoordinateFrame.is_transformable_to {doc}

        Determines if this coordinate frame can be transformed to another
        given frame.

        Parameters
        ----------
        new_frame : `~astropy.coordinates.BaseCoordinateFrame` subclass or instance
            The proposed frame to transform into.

        Returns
        -------
        transformable : bool or str
            `True` if this can be transformed to ``new_frame``, `False` if
            not, or the string 'same' if ``new_frame`` is the same system as
            this object but no transformation is defined.

        Notes
        -----
        A return value of 'same' means the transformation will work, but it will
        just give back a copy of this object.  The intended usage is::

            if coord.is_transformable_to(some_unknown_frame):
                coord2 = coord.transform_to(some_unknown_frame)

        This will work even if ``some_unknown_frame``  turns out to be the same
        frame class as ``coord``.  This is intended for cases where the frame
        is the same regardless of the frame attributes (e.g. ICRS), but be
        aware that it *might* also indicate that someone forgot to define the
        transformation between two objects of the same frame class but with
        different attributes.
        

## BaseCoordinateFrame.is_frame_attr_default {doc}

        Determine whether or not a frame attribute has its value because it's
        the default value, or because this frame was created with that value
        explicitly requested.

        Parameters
        ----------
        attrnm : str
            The name of the attribute to check.

        Returns
        -------
        isdefault : bool
            True if the attribute ``attrnm`` has its value by default, False if
            it was specified at creation of this frame.
        

## BaseCoordinateFrame._frameattr_equiv {doc}

        Determine if two frame attributes are equivalent.  Implemented as a
        staticmethod mainly as a convenient location, although conceivable it
        might be desirable for subclasses to override this behavior.

        Primary purpose is to check for equality of representations.  This
        aspect can actually be simplified/removed now that representations have
        equality defined.

        Secondary purpose is to check for equality of coordinate attributes,
        which first checks whether they themselves are in equivalent frames
        before checking for equality in the normal fashion.  This is because
        checking for equality with non-equivalent frames raises an error.
        

## BaseCoordinateFrame._frameattr_equiv#if:left_fattr is right_fattr/return {lead}
shortcut if it's exactly the same object

## BaseCoordinateFrame._frameattr_equiv#if:left_fattr is right_fattr/elif:left_fattr is None or right_fattr is None/return {lead}
shortcut if one attribute is unspecified and the other isn't

## BaseCoordinateFrame._frameattr_equiv#if:left_is_repr and right_is_repr/if:getattr(left_fattr, "differentials", False) or getattr( right_fattr, "differentials", False ) {lead}
both are representations.

## BaseCoordinateFrame._frameattr_equiv#if:left_is_repr and right_is_repr/if:isinstance(right_fattr, left_fattr.__class__)/return {lead}
if same representation type, compare components.

## BaseCoordinateFrame._frameattr_equiv#if:left_is_repr and right_is_repr/if:isinstance(right_fattr, left_fattr.__class__)/else/return {lead}
convert to cartesian and see if they match

## BaseCoordinateFrame._frameattr_equiv#if:left_is_coord and right_is_coord/if:left_fattr.is_equivalent_frame(right_fattr) {lead}
both are coordinates

## BaseCoordinateFrame.is_equivalent_frame {doc}

        Checks if this object is the same frame as the ``other`` object.

        To be the same frame, two objects must be the same frame class and have
        the same frame attributes.  Note that it does *not* matter what, if any,
        data either object has.

        Parameters
        ----------
        other : :class:`~astropy.coordinates.BaseCoordinateFrame`
            the other frame to check

        Returns
        -------
        isequiv : bool
            True if the frames are the same, False if not.

        Raises
        ------
        TypeError
            If ``other`` isn't a `~astropy.coordinates.BaseCoordinateFrame` or subclass.
        

## BaseCoordinateFrame._data_repr {doc}
Returns a string representation of the coordinate data.

## BaseCoordinateFrame._data_repr#if:self.representation_type/assign:part1, _, remainder {lead}
Generate the list of component names out of the repr string

## BaseCoordinateFrame._data_repr#if:self.representation_type/if:remainder != ""/assign:invnames {lead}
Swap in frame-specific component names

## BaseCoordinateFrame._data_repr#if:self.representation_type/if:remainder != ""/assign:data_repr {lead}
Reassemble the repr string

## BaseCoordinateFrame._data_repr#if:data_repr.startswith("<" + data.__class__.__name__)/assign:data_repr {lead}
remove both the leading "<" and the space after the name, as well
as the trailing ">"

## BaseCoordinateFrame._frame_attrs_repr {doc}

        Returns a string representation of the frame's attributes, if any.
        

## BaseCoordinateFrame._frame_attrs_repr#for:attribute_name in self.frame_attributes/if:hasattr(attr, "_astropy_repr_in_frame") {lead}
Check to see if this object has a way of representing itself
specific to being an attribute of a frame. (Note, this is not the
Attribute class, it's the actual object).

## BaseCoordinateFrame._apply {doc}
Create a new instance, applying a method to the underlying data.

        In typical usage, the method is any of the shape-changing methods for
        `~numpy.ndarray` (``reshape``, ``swapaxes``, etc.), as well as those
        picking particular elements (``__getitem__``, ``take``, etc.), which
        are all defined in `~astropy.utils.shapes.ShapedLikeNDArray`. It will be
        applied to the underlying arrays in the representation (e.g., ``x``,
        ``y``, and ``z`` for `~astropy.coordinates.CartesianRepresentation`),
        as well as to any frame attributes that have a shape, with the results
        used to create a new instance.

        Internally, it is also used to apply functions to the above parts
        (in particular, `~numpy.broadcast_to`).

        Parameters
        ----------
        method : str or callable
            If str, it is the name of a method that is applied to the internal
            ``components``. If callable, the function is applied.
        *args : tuple
            Any positional arguments for ``method``.
        **kwargs : dict
            Any keyword arguments for ``method``.
        

## BaseCoordinateFrame._apply#for:attr in self.frame_attributes/if:attr in self._attr_names_with_defaults/else/if:getattr(value, "shape", ())/elif:method == "copy" or method == "flatten"/assign:value {lead}
flatten should copy also for a single element array, but
we cannot use it directly for array scalars, since it
always returns a one-dimensional array. So, just copy.

## BaseCoordinateFrame.__setitem__#if:self._data._differentials/if:self._data._differentials.keys() != value._data._differentials.keys() {lead}
Can this ever occur? (Same class but different differential keys).
This exception is not tested since it is not clear how to generate it.

## BaseCoordinateFrame.__setitem__#assign:self._data[item] {lead}
Set representation data

## BaseCoordinateFrame.__setitem__#call:self.cache.clear {lead}
Frame attributes required to be identical by is_equivalent_frame,
no need to set them here.

## BaseCoordinateFrame.__dir__ {doc}

        Override the builtin `dir` behavior to include representation
        names.

        TODO: dynamic representation transforms (i.e. include cylindrical et al.).
        

## BaseCoordinateFrame.__getattr__ {doc}

        Allow access to attributes on the representation and differential as
        found via ``self.get_representation_component_names``.

        TODO: We should handle dynamic representation transforms here (e.g.,
        `.cylindrical`) instead of defining properties as below.
        

## BaseCoordinateFrame.__getattr__#if:attr.startswith("_") {lead}
attr == '_representation' is likely from the hasattr() test in the
representation property which is used for
self.representation_component_names.

Prevent infinite recursion here.

## BaseCoordinateFrame.__getattr__#if:attr.startswith("_")/return/arg:attr {trail}
Raise AttributeError.

## BaseCoordinateFrame.__getattr__#if:attr in repr_names/if:self._data is None/expr:self.data {trail}
this raises the "no data" error by design - doing it

## BaseCoordinateFrame.__getattr__#if:attr in repr_names/if:self._data is None/expr:self.data {post}
this way means we don't have to replicate the error message here

## BaseCoordinateFrame.__getattr__#if:attr in diff_names/if:self._data is None/expr:self.data {trail}
see above.

## BaseCoordinateFrame.__getattr__#if:attr in diff_names/assign:rep {lead}
TODO: this doesn't work for the case when there is only
unitspherical information. The differential_type gets set to the
default_differential, which expects full information, so the
units don't work out

## BaseCoordinateFrame.__getattr__#return/arg:attr {trail}
Raise AttributeError.

## BaseCoordinateFrame.__setattr__#if:not attr.startswith("_") {lead}
Don't slow down access of private attributes!

## BaseCoordinateFrame.__eq__ {doc}
Equality operator for frame.

        This implements strict equality and requires that the frames are
        equivalent and that the representation data are exactly equal.
        

## BaseCoordinateFrame.__eq__#if:self._data is None and value._data is None/return {lead}
For Frame with no data, == compare is same as is_equivalent_frame()

## BaseCoordinateFrame.separation {doc}

        Computes on-sky separation between this coordinate and another.

        .. note::

            If the ``other`` coordinate object is in a different frame, it is
            first transformed to the frame of this object. This can lead to
            unintuitive behavior if not accounted for. Particularly of note is
            that ``self.separation(other)`` and ``other.separation(self)`` may
            not give the same answer in this case.

        Parameters
        ----------
        other : `~astropy.coordinates.BaseCoordinateFrame`
            The coordinate to get the separation to.

        Returns
        -------
        sep : `~astropy.coordinates.Angle`
            The on-sky separation between this and the ``other`` coordinate.

        Notes
        -----
        The separation is calculated using the Vincenty formula, which
        is stable at all locations, including poles and antipodes [1]_.

        .. [1] https://en.wikipedia.org/wiki/Great-circle_distance

        

## BaseCoordinateFrame.separation#assign:sep {lead}
Get the separation as a Quantity, convert to Angle in degrees

## BaseCoordinateFrame.separation_3d {doc}

        Computes three dimensional separation between this coordinate
        and another.

        Parameters
        ----------
        other : `~astropy.coordinates.BaseCoordinateFrame`
            The coordinate system to get the distance to.

        Returns
        -------
        sep : `~astropy.coordinates.Distance`
            The real-space distance between these two coordinates.

        Raises
        ------
        ValueError
            If this or the other coordinate do not have distances.
        

## BaseCoordinateFrame.separation_3d#assign:other_in_self_system {lead}
do this first just in case the conversion somehow creates a distance

## BaseCoordinateFrame.separation_3d#assign:self_car {lead}
drop the differentials to ensure they don't do anything odd in the
subtraction

## BaseCoordinateFrame.cartesian {doc}

        Shorthand for a cartesian representation of the coordinates in this
        object.
        

## BaseCoordinateFrame.cartesian#return {lead}
TODO: if representations are updated to use a full transform graph,
      the representation aliases should not be hard-coded like this

## BaseCoordinateFrame.cylindrical {doc}

        Shorthand for a cylindrical representation of the coordinates in this
        object.
        

## BaseCoordinateFrame.cylindrical#return {lead}
TODO: if representations are updated to use a full transform graph,
      the representation aliases should not be hard-coded like this

## BaseCoordinateFrame.spherical {doc}

        Shorthand for a spherical representation of the coordinates in this
        object.
        

## BaseCoordinateFrame.spherical#return {lead}
TODO: if representations are updated to use a full transform graph,
      the representation aliases should not be hard-coded like this

## BaseCoordinateFrame.sphericalcoslat {doc}

        Shorthand for a spherical representation of the positional data and a
        `~astropy.coordinates.SphericalCosLatDifferential` for the velocity
        data in this object.
        

## BaseCoordinateFrame.sphericalcoslat#return {lead}
TODO: if representations are updated to use a full transform graph,
      the representation aliases should not be hard-coded like this

## BaseCoordinateFrame.velocity {doc}

        Shorthand for retrieving the Cartesian space-motion as a
        `~astropy.coordinates.CartesianDifferential` object.

        This is equivalent to calling ``self.cartesian.differentials['s']``.
        

## BaseCoordinateFrame.proper_motion {doc}

        Shorthand for the two-dimensional proper motion as a
        `~astropy.units.Quantity` object with angular velocity units. In the
        returned `~astropy.units.Quantity`, ``axis=0`` is the longitude/latitude
        dimension so that ``.proper_motion[0]`` is the longitudinal proper
        motion and ``.proper_motion[1]`` is latitudinal. The longitudinal proper
        motion already includes the cos(latitude) term.
        

## BaseCoordinateFrame.radial_velocity {doc}

        Shorthand for the radial or line-of-sight velocity as a
        `~astropy.units.Quantity` object.
        

## GenericFrame {doc}

    A frame object that can't store data but can hold any arbitrary frame
    attributes. Mostly useful as a utility for the high-level class to store
    intermediate frame attributes.

    Parameters
    ----------
    frame_attrs : dict
        A dictionary of attributes to be used as the frame attributes for this
        frame.
    

## GenericFrame.name {trail}
it's not a "real" frame so it doesn't have a name
