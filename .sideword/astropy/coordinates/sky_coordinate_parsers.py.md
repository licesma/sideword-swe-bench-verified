---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _get_frame_class {doc}

    Get a frame class from the input `frame`, which could be a frame name
    string, or frame class.
    

## _get_frame_without_data {doc}

    Determines the coordinate frame from input SkyCoord args and kwargs.

    This function extracts (removes) all frame attributes from the kwargs and
    determines the frame class either using the kwargs, or using the first
    element in the args (if a single frame object is passed in, for example).
    This function allows a frame to be specified as a string like 'icrs' or a
    frame class like ICRS, or an instance ICRS(), as long as the instance frame
    attributes don't conflict with kwargs passed in (which could require a
    three-way merge with the coordinate data possibly specified via the args).
    

## _get_frame_without_data#assign:frame_cls {lead}
We eventually (hopefully) fill and return these by extracting the frame
and frame attributes from the input:

## _get_frame_without_data#assign:frame {lead}
The first place to check: the frame could be specified explicitly

## _get_frame_without_data#if:frame is not None/if:isinstance(frame, SkyCoord) {lead~1}
Here the frame was explicitly passed in as a keyword argument.

## _get_frame_without_data#if:frame is not None/if:isinstance(frame, SkyCoord) {lead~2}
If the frame is an instance or SkyCoord, we extract the attributes
and split the instance into the frame class and an attributes dict

## _get_frame_without_data#if:frame is not None/if:isinstance(frame, SkyCoord)/for:attr in frame._extra_frameattr_names {lead}
If the frame was passed as a SkyCoord, we also want to preserve
any extra attributes (e.g., obstime) if they are not already
specified in the kwargs. We preserve these extra attributes by
adding them to the kwargs dict:

## _get_frame_without_data#if:frame is not None/if:isinstance(frame, SkyCoord)/for:attr in frame._extra_frameattr_names/if:attr in kwargs and np.any(getattr(frame, attr) != kwargs[attr])/raise:ValueError {lead}
This SkyCoord attribute passed in with the frame= object
conflicts with an attribute passed in directly to the
SkyCoord initializer as a kwarg:

## _get_frame_without_data#if:frame is not None/if:isinstance(frame, BaseCoordinateFrame)/for:attr in frame.get_frame_attr_names() {lead}
Extract any frame attributes

## _get_frame_without_data#if:frame is not None/if:isinstance(frame, BaseCoordinateFrame)/for:attr in frame.get_frame_attr_names()/if:attr in kwargs {lead}
If the frame was specified as an instance, we have to make
sure that no frame attributes were specified as kwargs - this
would require a potential three-way merge:

## _get_frame_without_data#if:frame is not None/if:isinstance(frame, BaseCoordinateFrame)/call:kwargs.setdefault~1 {lead}
Make sure we propagate representation/differential _type choices,
unless these are specified directly in the kwargs:

## _get_frame_without_data#if:frame is not None/if:frame_cls is None {trail}
frame probably a string

## _get_frame_without_data#for:arg in args {lead}
Check that the new frame doesn't conflict with existing coordinate frame
if a coordinate is supplied in the args list.  If the frame still had not
been set by this point and a coordinate was supplied, then use that frame.

## _get_frame_without_data#for:arg in args/if:isinstance(arg, (Sequence, np.ndarray)) and len(args) == 1 and len(arg) > 0 {lead}
this catches the "single list passed in" case.  For that case we want
to allow the first argument to set the class.  That's OK because
_parse_coordinate_arg goes and checks that the frames match between
the first and all the others

## _get_frame_without_data#for:arg in args/if:coord_frame_obj is not None/if:frame_diff is not None/call:kwargs.setdefault {lead}
we do this check because otherwise if there's no default
differential (i.e. it is None), the code below chokes. but
None still gets through if the user *requests* it

## _get_frame_without_data#if:not issubclass(frame_cls, BaseCoordinateFrame) {lead}
By now, frame_cls should be set - if it's not, something went wrong

## _get_frame_without_data#if:not issubclass(frame_cls, BaseCoordinateFrame)/raise:ValueError {lead}
We should hopefully never get here...

## _parse_coordinate_data {doc}

    Extract coordinate data from the args and kwargs passed to SkyCoord.

    By this point, we assume that all of the frame attributes have been
    extracted from kwargs (see _get_frame_without_data()), so all that are left
    are (1) extra SkyCoord attributes, and (2) the coordinate data, specified in
    any of the valid ways.
    

## _parse_coordinate_data#assign:attr_names {lead}
Look through the remaining kwargs to see if any are valid attribute names
by asking the frame transform graph:

## _parse_coordinate_data#assign:units {lead~1}
By this point in parsing the arguments, anything left in the args and
kwargs should be data. Either as individual components, or a list of
objects, or a representation, etc.

## _parse_coordinate_data#assign:units {lead~2}
Get units of components

## _parse_coordinate_data#call:valid_components.update {lead}
Grab any frame-specific attr names like `ra` or `l` or `distance` from
kwargs and move them to valid_components.

## _parse_coordinate_data#if:kwargs {lead}
Error if anything is still left in kwargs

## _parse_coordinate_data#if:kwargs/assign:pm_message {lead}
The next few lines add a more user-friendly error message to a
common and confusing situation when the user specifies, e.g.,
`pm_ra` when they really should be passing `pm_ra_cosdec`. The
extra error should only turn on when the positional representation
is spherical, and when the component 'pm_<lon>' is passed.

## _parse_coordinate_data#if:args {lead}
Finally deal with the unnamed args.  This figures out what the arg[0]
is and returns a dict with appropriate key/values for initializing
frame class. Note that differentials are *never* valid args, only
kwargs.  So they are not accounted for here (unless they're in a frame
or SkyCoord object)

## _parse_coordinate_data#if:args/if:len(args) == 1/assign:_skycoord_kwargs, _components {lead}
One arg which must be a coordinate.  In this case coord_kwargs
will contain keys like 'ra', 'dec', 'distance' along with any
frame attributes like equinox or obstime which were explicitly
specified in the coordinate object (i.e. non-default).

## _parse_coordinate_data#if:args/if:len(args) == 1/if:'info' in getattr(args[0], '__dict__', ()) {lead}
Copy other 'info' attr only if it has actually been defined.

## _parse_coordinate_data#if:args/for:attr, coord_value in _components.items() {lead~1}
The next two loops copy the component and skycoord attribute data into
their final, respective "valid_" dictionaries. For each, we check that
there are no relevant conflicts with values specified by the user
through other means:

## _parse_coordinate_data#if:args/for:attr, coord_value in _components.items() {lead~2}
First validate the component data

## _parse_coordinate_data#if:args/for:attr, value in _skycoord_kwargs.items() {lead}
Now validate the custom SkyCoord attributes

## _get_representation_component_units {doc}

    Get the unit from kwargs for the *representation* components (not the
    differentials).
    

## _get_representation_component_units#if:'unit' not in kwargs/else/if:isinstance(units, str)/if:len(units) == 1 {lead}
Allow for input like unit='deg' or unit='m'

## _parse_coordinate_arg {doc}

    Single unnamed arg supplied.  This must be:
    - Coordinate frame with data
    - Representation
    - SkyCoord
    - List or tuple of:
      - String which splits into two values
      - Iterable with two values
      - SkyCoord, frame, or representation objects.

    Returns a dict mapping coordinate attribute names to values (or lists of
    values)
    

## _parse_coordinate_arg#assign:is_scalar {trail}
Differentiate between scalar and list input

## _parse_coordinate_arg#assign:components {lead}
valid_kwargs = {}  # Returned dict of lon, lat, and distance (optional)

## _parse_coordinate_arg#if:isinstance(coords, str) {lead}
Turn a single string into a list of strings for convenience

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/if:not coords.has_data {lead}
Note that during parsing of `frame` it is checked that any coordinate
args have the same frame as explicitly supplied, so don't worry here.

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/assign:values {trail}
List of values corresponding to representation attrs

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/for:repr_attr_name in repr_attr_names/if:isinstance(coords.data, UnitSphericalRepresentation) and repr_attr_name == 'distance' {lead}
If coords did not have an explicit distance then don't include in initializers.

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/for:repr_attr_name in repr_attr_names/call:values.append {lead}
Get the value from `data` in the eventual representation

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/for:nametodrop in repr_attr_name_to_drop {lead}
drop the ones that were skipped because they were distances

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, np.ndarray) and coords.dtype.kind in 'if' and coords.ndim == 2 and coords.shape[1] <= 3/assign:values {lead}
2-d array of coordinate values.  Handle specially for efficiency.

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, np.ndarray) and coords.dtype.kind in 'if' and coords.ndim == 2 and coords.shape[1] <= 3/assign:values {trail}
Iterates over repr attrs

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/assign:vals {lead}
Handles list-like input.

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/assign:scs {lead}
this parsing path is used when there are coordinate-like objects
in the list - instead of creating lists of values, we create
SkyCoords from the list elements and then combine them.

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/for:sc in scs[1:] {lead}
Check that all frames are equivalent

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/assign:allunitsphrepr {lead}
Now use the first to determine if they are all UnitSpherical

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/for:fattrnm in scs[0].frame.frame_attributes {lead}
get the frame attributes from the first coord in the list, because
from the above we know it matches all the others.  First copy over
the attributes that are in the frame itself, then copy over any
extras in the SkyCoord

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/assign:values {lead}
Now combine the values, to be used below

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/for:data_attr_name, repr_attr_name in zip(frame_attr_names, repr_attr_names)/if:allunitsphrepr and repr_attr_name == 'distance'/continue {lead}
if they are *all* UnitSpherical, don't give a distance

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/for:data_attr_name, repr_attr_name in zip(frame_attr_names, repr_attr_names)/if:isinstance(concat_vals, u.Quantity) {lead}
Hack because np.concatenate doesn't fully work with Quantity

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/else/for:coord in coords {lead}
none of the elements are "frame-like"
turn into a list of lists like [[v1_0, v2_0, v3_0], ... [v1_N, v2_N, v3_N]]

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/else/for:coord in coords/call:vals.append/arg:coord {trail}
Assumes coord is a sequence at this point

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/else/try {lead}
Do some basic validation of the list elements: all have a length and all
lengths the same

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/else/if:n_coords > n_attr_names {lead}
Must have no more coord inputs than representation attributes

## _parse_coordinate_arg#if:isinstance(coords, (SkyCoord, BaseCoordinateFrame))/elif:isinstance(coords, (Sequence, np.ndarray))/if:any(isinstance(coord, coord_types) for coord in coords)/else/assign:values {lead}
Now transpose vals to get [(v1_0 .. v1_N), (v2_0 .. v2_N), (v3_0 .. v3_N)]
(ok since we know it is exactly rectangular).  (Note: can't just use zip(*values)
because Longitude et al distinguishes list from tuple so [a1, a2, ..] is needed
while (a1, a2, ..) doesn't work.

## _parse_coordinate_arg#try {lead}
Finally we have a list of values from which to create the keyword args
for the frame initialization.  Validate by running through the appropriate
class initializer and supply units (which might be None).

## _get_representation_attrs {doc}

    Find instances of the "representation attributes" for specifying data
    for this frame.  Pop them off of kwargs, run through the appropriate class
    constructor (to validate and apply unit), and put into the output
    valid_kwargs.  "Representation attributes" are the frame-specific aliases
    for the underlying data values in the representation, e.g. "ra" for "lon"
    for many equatorial spherical representations, or "w" for "x" in the
    cartesian representation of Galactic.

    This also gets any *differential* kwargs, because they go into the same
    frame initializer later on.
    

## _get_representation_attrs#assign:differential_type {lead}
also check the differentials.  They aren't included in the units keyword,
so we only look for the names.

## _parse_ra_dec {doc}

    Parse RA and Dec values from a coordinate string. Currently the
    following formats are supported:

     * space separated 6-value format
     * space separated <6-value format, this requires a plus or minus sign
       separation between RA and Dec
     * sign separated format
     * JHHMMSS.ss+DDMMSS.ss format, with up to two optional decimal digits
     * JDDDMMSS.ss+DDMMSS.ss format, with up to two optional decimal digits

    Parameters
    ----------
    coord_str : str
        Coordinate string to parse.

    Returns
    -------
    coord : str or list of str
        Parsed coordinate values.
    

## _parse_ra_dec#if:isinstance(coord_str, str)/else/raise:TypeError {lead}
This exception should never be raised from SkyCoord
