---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _ROLL0 {lead}
Measured by minimizing the difference between a plane of coordinates along
  l=0, b=[-90,90] and the Galactocentric x-z plane
This is not used directly, but accessed via `get_roll0`.  We define it here to
prevent having to create new Angle objects every time `get_roll0` is called.

## _StateProxy {doc}

    `~collections.abc.MappingView` with a read-only ``getitem`` through
    `~types.MappingProxyType`.

    

## _StateProxy._mappingproxy#arg:self._mapping {trail}
read-only

## _StateProxy.__getitem__ {doc}
Read-only ``getitem``.

## galactocentric_frame_defaults._state {trail}
all other data

## galactocentric_frame_defaults._registry {lead}
Note: _StateProxy() produces read-only view of enclosed mapping.

## galactocentric_frame_defaults.parameters#decorator:classproperty {trail}
read-only

## galactocentric_frame_defaults.references#decorator:classproperty {trail}
read-only

## galactocentric_frame_defaults.get_from_registry {doc}

        Return Galactocentric solar parameters and metadata given string names
        for the parameter sets. This method ensures the returned state is a
        mutable copy, so any changes made do not affect the registry state.

        Returns
        -------
        state : dict
            Copy of the registry for the string name.
            Should contain, at minimum:

            - "parameters": dict
                Galactocentric solar parameters
            - "references" : Dict[str, Union[str, Sequence[str]]]
                References for "parameters".
                Fields are str or sequence of str.

        Raises
        ------
        KeyError
            If invalid string input to registry
            to retrieve solar parameters for Galactocentric frame.

        

## galactocentric_frame_defaults.get_from_registry#if:name == "latest" {lead}
Resolve the meaning of 'latest': latest parameter set is from v4.0
- update this as newer parameter choices are added

## galactocentric_frame_defaults.get_from_registry#assign:state {lead}
Get the state from the registry.
Copy to ensure registry is immutable to modifications of "_value".
Raises KeyError if `name` is invalid string input to registry
to retrieve solar parameters for Galactocentric frame.

## galactocentric_frame_defaults.get_from_registry#assign:state/arg:cls._registry[name] {trail}
ensure mutable

## galactocentric_frame_defaults.get_solar_params_from_string {doc}

        Return Galactocentric solar parameters given string names
        for the parameter sets.

        Returns
        -------
        parameters : dict
            Copy of Galactocentric solar parameters from registry

        Raises
        ------
        KeyError
            If invalid string input to registry
            to retrieve solar parameters for Galactocentric frame.

        

## galactocentric_frame_defaults.validate#if:isinstance(value, str)/elif:isinstance(value, Galactocentric)/assign:parameters {lead}
turn the frame instance into a dict of frame attributes

## galactocentric_frame_defaults.register {doc}
Register a set of parameters.

        Parameters
        ----------
        name : str
            The registration name for the parameter and metadata set.
        parameters : dict
            The solar parameters for Galactocentric frame.
        references : dict or None, optional
            References for contents of `parameters`.
            None becomes empty dict.
        **meta : dict, optional
            Any other properties to register.

        

## galactocentric_frame_defaults.register#assign:must_have {lead}
check on contents of `parameters`

## galactocentric_frame_defaults.register#assign:references {trail}
None -> {}

## galactocentric_frame_defaults.register#call:state.update/arg:meta {trail}
meta never has keys "parameters" or "references"

## Galactocentric {doc}

    A coordinate or frame in the Galactocentric system.

    This frame allows specifying the Sun-Galactic center distance, the height of
    the Sun above the Galactic midplane, and the solar motion relative to the
    Galactic center. However, as there is no modern standard definition of a
    Galactocentric reference frame, it is important to pay attention to the
    default values used in this class if precision is important in your code.
    The default values of the parameters of this frame are taken from the
    original definition of the frame in 2014. As such, the defaults are somewhat
    out of date relative to recent measurements made possible by, e.g., Gaia.
    The defaults can, however, be changed at runtime by setting the parameter
    set name in `~astropy.coordinates.galactocentric_frame_defaults`.

    The current default parameter set is ``"pre-v4.0"``, indicating that the
    parameters were adopted before ``astropy`` version 4.0. A regularly-updated
    parameter set can instead be used by setting
    ``galactocentric_frame_defaults.set ('latest')``, and other parameter set
    names may be added in future versions. To find out the scientific papers
    that the current default parameters are derived from, use
    ``galcen.frame_attribute_references`` (where ``galcen`` is an instance of
    this frame), which will update even if the default parameter set is changed.

    The position of the Sun is assumed to be on the x axis of the final,
    right-handed system. That is, the x axis points from the position of
    the Sun projected to the Galactic midplane to the Galactic center --
    roughly towards :math:`(l,b) = (0^\circ,0^\circ)`. For the default
    transformation (:math:`{\rm roll}=0^\circ`), the y axis points roughly
    towards Galactic longitude :math:`l=90^\circ`, and the z axis points
    roughly towards the North Galactic Pole (:math:`b=90^\circ`).

    For a more detailed look at the math behind this transformation, see
    the document :ref:`astropy:coordinates-galactocentric`.

    The frame attributes are listed under **Other Parameters**.
    

## Galactocentric.galcen_coord {lead}
frame attributes

## Galactocentric.__init__#assign:default_params {lead}
Set default frame attribute values based on the ScienceState instance
for the solar parameters defined above

## Galactocentric.__init__#for:k in default_params/if:k in kwargs/call:self.frame_attribute_references.pop {lead}
If a frame attribute is set by the user, remove its reference

## Galactocentric.__init__#for:k in default_params/assign:kwargs[k] {lead}
Keep the frame attribute if it is set by the user, otherwise use
the default value

## Galactocentric.get_roll0 {doc}
The additional roll angle (about the final x axis) necessary to align the
        final z axis to match the Galactic yz-plane.  Setting the ``roll``
        frame attribute to -this method's return value removes this rotation,
        allowing the use of the `~astropy.coordinates.Galactocentric` frame
        in more general contexts.

        

## Galactocentric.get_roll0#return {lead}
note that the actual value is defined at the module level.  We make at
a property here because this module isn't actually part of the public
API, so it's better for it to be accessible from Galactocentric

## get_matrix_vectors {lead}
ICRS to/from Galactocentric ----------------------->

## get_matrix_vectors {doc}

    Use the ``inverse`` argument to get the inverse transformation, matrix and
    offsets to go from Galactocentric to ICRS.
    

## get_matrix_vectors#assign:gcf {lead}
shorthand

## get_matrix_vectors#assign:mat1 {lead}
rotation matrix to align x(ICRS) with the vector to the Galactic center

## get_matrix_vectors#assign:mat0 {lead}
extra roll away from the Galactic x-z plane

## get_matrix_vectors#assign:R {lead}
construct transformation matrix and use it

## get_matrix_vectors#assign:translation {lead}
Now need to translate by Sun-Galactic center distance around x' and
rotate about y' to account for tilt due to Sun's height above the plane

## get_matrix_vectors#assign:A {lead}
compute total matrices

## get_matrix_vectors#assign:offset {lead}
Now we re-align the translation vector to account for the Sun's height
above the midplane

## get_matrix_vectors#if:inverse/assign:A {lead}
the inverse of a rotation matrix is a transpose, which is much faster
  and more stable to compute

## <module>#call:frame_transform_graph._add_merged_transform {lead}
Create loopback transformation
