
import re
from collections.abc import Sequence
import inspect

import numpy as np

from astropy.units import Unit, IrreducibleUnit
from astropy import units as u

from .baseframe import (BaseCoordinateFrame, frame_transform_graph,
                        _get_repr_cls, _get_diff_cls)
from .builtin_frames import ICRS
from .representation import (BaseRepresentation, SphericalRepresentation,
                             UnitSphericalRepresentation)

"""
This module contains utility functions to make the SkyCoord initializer more modular
and maintainable. No functionality here should be in the public API, but rather used as
part of creating SkyCoord objects.
"""

PLUS_MINUS_RE = re.compile(r'(\+|\-)')
J_PREFIXED_RA_DEC_RE = re.compile(
    r"""J                              # J prefix
    ([0-9]{6,7}\.?[0-9]{0,2})          # RA as HHMMSS.ss or DDDMMSS.ss, optional decimal digits
    ([\+\-][0-9]{6}\.?[0-9]{0,2})\s*$  # Dec as DDMMSS.ss, optional decimal digits
    """, re.VERBOSE)


def _get_frame_class(frame):

    if isinstance(frame, str):
        frame_names = frame_transform_graph.get_names()
        if frame not in frame_names:
            raise ValueError('Coordinate frame name "{}" is not a known '
                             'coordinate frame ({})'
                             .format(frame, sorted(frame_names)))
        frame_cls = frame_transform_graph.lookup_name(frame)

    elif inspect.isclass(frame) and issubclass(frame, BaseCoordinateFrame):
        frame_cls = frame

    else:
        raise ValueError("Coordinate frame must be a frame name or frame "
                         "class, not a '{}'".format(frame.__class__.__name__))

    return frame_cls


_conflict_err_msg = ("Coordinate attribute '{0}'={1!r} conflicts with keyword "
                     "argument '{0}'={2!r}. This usually means an attribute "
                     "was set on one of the input objects and also in the "
                     "keyword arguments to {3}")


def _get_frame_without_data(args, kwargs):
    from .sky_coordinate import SkyCoord

    frame_cls = None
    frame_cls_kwargs = {}

    frame = kwargs.pop('frame', None)

    if frame is not None:


        if isinstance(frame, SkyCoord):
            for attr in frame._extra_frameattr_names:
                if (attr in kwargs and
                        np.any(getattr(frame, attr) != kwargs[attr])):
                    raise ValueError(_conflict_err_msg
                                     .format(attr, getattr(frame, attr),
                                             kwargs[attr], 'SkyCoord'))
                else:
                    kwargs[attr] = getattr(frame, attr)
            frame = frame.frame

        if isinstance(frame, BaseCoordinateFrame):
            for attr in frame.get_frame_attr_names():
                if attr in kwargs:
                    raise ValueError("Cannot specify frame attribute '{}' "
                                     "directly as an argument to SkyCoord "
                                     "because a frame instance was passed in. "
                                     "Either pass a frame class, or modify the "
                                     "frame attributes of the input frame "
                                     "instance.".format(attr))
                elif not frame.is_frame_attr_default(attr):
                    kwargs[attr] = getattr(frame, attr)

            frame_cls = frame.__class__

            kwargs.setdefault('representation_type', frame.representation_type)
            kwargs.setdefault('differential_type', frame.differential_type)

        if frame_cls is None:
            frame_cls = _get_frame_class(frame)

    for arg in args:
        if (isinstance(arg, (Sequence, np.ndarray)) and
                len(args) == 1 and len(arg) > 0):
            arg = arg[0]

        coord_frame_obj = coord_frame_cls = None
        if isinstance(arg, BaseCoordinateFrame):
            coord_frame_obj = arg
        elif isinstance(arg, SkyCoord):
            coord_frame_obj = arg.frame
        if coord_frame_obj is not None:
            coord_frame_cls = coord_frame_obj.__class__
            frame_diff = coord_frame_obj.get_representation_cls('s')
            if frame_diff is not None:
                kwargs.setdefault('differential_type', frame_diff)

            for attr in coord_frame_obj.get_frame_attr_names():
                if (attr in kwargs and
                        not coord_frame_obj.is_frame_attr_default(attr) and
                        np.any(kwargs[attr] != getattr(coord_frame_obj, attr))):
                    raise ValueError("Frame attribute '{}' has conflicting "
                                     "values between the input coordinate data "
                                     "and either keyword arguments or the "
                                     "frame specification (frame=...): "
                                     "{} =/= {}"
                                     .format(attr,
                                             getattr(coord_frame_obj, attr),
                                             kwargs[attr]))

                elif (attr not in kwargs and
                        not coord_frame_obj.is_frame_attr_default(attr)):
                    kwargs[attr] = getattr(coord_frame_obj, attr)

        if coord_frame_cls is not None:
            if frame_cls is None:
                frame_cls = coord_frame_cls
            elif frame_cls is not coord_frame_cls:
                raise ValueError("Cannot override frame='{}' of input "
                                 "coordinate with new frame='{}'. Instead, "
                                 "transform the coordinate."
                                 .format(coord_frame_cls.__name__,
                                         frame_cls.__name__))

    if frame_cls is None:
        frame_cls = ICRS

    if not issubclass(frame_cls, BaseCoordinateFrame):
        raise ValueError(f'Frame class has unexpected type: {frame_cls.__name__}')

    for attr in frame_cls.frame_attributes:
        if attr in kwargs:
            frame_cls_kwargs[attr] = kwargs.pop(attr)

    if 'representation_type' in kwargs:
        frame_cls_kwargs['representation_type'] = _get_repr_cls(
            kwargs.pop('representation_type'))

    differential_type = kwargs.pop('differential_type', None)
    if differential_type is not None:
        frame_cls_kwargs['differential_type'] = _get_diff_cls(
            differential_type)

    return frame_cls, frame_cls_kwargs


def _parse_coordinate_data(frame, args, kwargs):
    valid_skycoord_kwargs = {}
    valid_components = {}
    info = None

    attr_names = list(kwargs.keys())
    for attr in attr_names:
        if attr in frame_transform_graph.frame_attributes:
            valid_skycoord_kwargs[attr] = kwargs.pop(attr)


    units = _get_representation_component_units(args, kwargs)

    valid_components.update(_get_representation_attrs(frame, units, kwargs))

    if kwargs:
        pm_message = ''
        if frame.representation_type == SphericalRepresentation:
            frame_names = list(frame.get_representation_component_names().keys())
            lon_name = frame_names[0]
            lat_name = frame_names[1]

            if f'pm_{lon_name}' in list(kwargs.keys()):
                pm_message = ('\n\n By default, most frame classes expect '
                              'the longitudinal proper motion to include '
                              'the cos(latitude) term, named '
                              '`pm_{}_cos{}`. Did you mean to pass in '
                              'this component?'
                              .format(lon_name, lat_name))

        raise ValueError('Unrecognized keyword argument(s) {}{}'
                         .format(', '.join(f"'{key}'"
                                           for key in kwargs),
                                 pm_message))

    if args:
        if len(args) == 1:
            _skycoord_kwargs, _components = _parse_coordinate_arg(
                args[0], frame, units, kwargs)

            if 'info' in getattr(args[0], '__dict__', ()):
                info = args[0].info

        elif len(args) <= 3:
            _skycoord_kwargs = {}
            _components = {}

            frame_attr_names = frame.representation_component_names.keys()
            repr_attr_names = frame.representation_component_names.values()

            for arg, frame_attr_name, repr_attr_name, unit in zip(args, frame_attr_names,
                                                                  repr_attr_names, units):
                attr_class = frame.representation_type.attr_classes[repr_attr_name]
                _components[frame_attr_name] = attr_class(arg, unit=unit)

        else:
            raise ValueError('Must supply no more than three positional arguments, got {}'
                             .format(len(args)))


        for attr, coord_value in _components.items():
            if attr in valid_components:
                raise ValueError(_conflict_err_msg
                                 .format(attr, coord_value,
                                         valid_components[attr], 'SkyCoord'))
            valid_components[attr] = coord_value

        for attr, value in _skycoord_kwargs.items():
            if (attr in valid_skycoord_kwargs and
                    np.any(valid_skycoord_kwargs[attr] != value)):
                raise ValueError(_conflict_err_msg
                                 .format(attr, value,
                                         valid_skycoord_kwargs[attr],
                                         'SkyCoord'))
            valid_skycoord_kwargs[attr] = value

    return valid_skycoord_kwargs, valid_components, info


def _get_representation_component_units(args, kwargs):
    if 'unit' not in kwargs:
        units = [None, None, None]

    else:
        units = kwargs.pop('unit')

        if isinstance(units, str):
            units = [x.strip() for x in units.split(',')]
            if len(units) == 1:
                units = [units[0], units[0], units[0]]
        elif isinstance(units, (Unit, IrreducibleUnit)):
            units = [units, units, units]

        try:
            units = [(Unit(x) if x else None) for x in units]
            units.extend(None for x in range(3 - len(units)))
            if len(units) > 3:
                raise ValueError()
        except Exception as err:
            raise ValueError('Unit keyword must have one to three unit values as '
                             'tuple or comma-separated string.') from err

    return units


def _parse_coordinate_arg(coords, frame, units, init_kwargs):
    from .sky_coordinate import SkyCoord

    is_scalar = False
    components = {}
    skycoord_kwargs = {}

    frame_attr_names = list(frame.representation_component_names.keys())
    repr_attr_names = list(frame.representation_component_names.values())
    repr_attr_classes = list(frame.representation_type.attr_classes.values())
    n_attr_names = len(repr_attr_names)

    if isinstance(coords, str):
        is_scalar = True
        coords = [coords]

    if isinstance(coords, (SkyCoord, BaseCoordinateFrame)):

        if not coords.has_data:
            raise ValueError('Cannot initialize from a frame without coordinate data')

        data = coords.data.represent_as(frame.representation_type)

        values = []
        repr_attr_name_to_drop = []
        for repr_attr_name in repr_attr_names:
            if (isinstance(coords.data, UnitSphericalRepresentation) and
                    repr_attr_name == 'distance'):
                repr_attr_name_to_drop.append(repr_attr_name)
                continue

            values.append(getattr(data, repr_attr_name))

        for nametodrop in repr_attr_name_to_drop:
            nameidx = repr_attr_names.index(nametodrop)
            del repr_attr_names[nameidx]
            del units[nameidx]
            del frame_attr_names[nameidx]
            del repr_attr_classes[nameidx]

        if coords.data.differentials and 's' in coords.data.differentials:
            orig_vel = coords.data.differentials['s']
            vel = coords.data.represent_as(frame.representation_type, frame.get_representation_cls('s')).differentials['s']
            for frname, reprname in frame.get_representation_component_names('s').items():
                if (reprname == 'd_distance' and
                        not hasattr(orig_vel, reprname) and
                        'unit' in orig_vel.get_name()):
                    continue
                values.append(getattr(vel, reprname))
                units.append(None)
                frame_attr_names.append(frname)
                repr_attr_names.append(reprname)
                repr_attr_classes.append(vel.attr_classes[reprname])

        for attr in frame_transform_graph.frame_attributes:
            value = getattr(coords, attr, None)
            use_value = (isinstance(coords, SkyCoord) or
                         attr not in coords.get_frame_attr_names())
            if use_value and value is not None:
                skycoord_kwargs[attr] = value

    elif isinstance(coords, BaseRepresentation):
        if coords.differentials and 's' in coords.differentials:
            diffs = frame.get_representation_cls('s')
            data = coords.represent_as(frame.representation_type, diffs)
            values = [getattr(data, repr_attr_name) for repr_attr_name in repr_attr_names]
            for frname, reprname in frame.get_representation_component_names('s').items():
                values.append(getattr(data.differentials['s'], reprname))
                units.append(None)
                frame_attr_names.append(frname)
                repr_attr_names.append(reprname)
                repr_attr_classes.append(data.differentials['s'].attr_classes[reprname])

        else:
            data = coords.represent_as(frame.representation_type)
            values = [getattr(data, repr_attr_name) for repr_attr_name in repr_attr_names]

    elif (isinstance(coords, np.ndarray) and coords.dtype.kind in 'if' and
          coords.ndim == 2 and coords.shape[1] <= 3):
        values = coords.transpose()

    elif isinstance(coords, (Sequence, np.ndarray)):

        vals = []
        is_ra_dec_representation = ('ra' in frame.representation_component_names and
                                    'dec' in frame.representation_component_names)
        coord_types = (SkyCoord, BaseCoordinateFrame, BaseRepresentation)
        if any(isinstance(coord, coord_types) for coord in coords):
            scs = [SkyCoord(coord, **init_kwargs) for coord in coords]

            for sc in scs[1:]:
                if not sc.is_equivalent_frame(scs[0]):
                    raise ValueError("List of inputs don't have equivalent "
                                     "frames: {} != {}".format(sc, scs[0]))

            allunitsphrepr = isinstance(scs[0].data, UnitSphericalRepresentation)

            for fattrnm in scs[0].frame.frame_attributes:
                skycoord_kwargs[fattrnm] = getattr(scs[0].frame, fattrnm)
            for fattrnm in scs[0]._extra_frameattr_names:
                skycoord_kwargs[fattrnm] = getattr(scs[0], fattrnm)

            values = []
            for data_attr_name, repr_attr_name in zip(frame_attr_names, repr_attr_names):
                if allunitsphrepr and repr_attr_name == 'distance':
                    continue
                data_vals = []
                for sc in scs:
                    data_val = getattr(sc, data_attr_name)
                    data_vals.append(data_val.reshape(1,) if sc.isscalar else data_val)
                concat_vals = np.concatenate(data_vals)
                if isinstance(concat_vals, u.Quantity):
                    concat_vals._unit = data_val.unit
                values.append(concat_vals)
        else:
            for coord in coords:
                if isinstance(coord, str):
                    coord1 = coord.split()
                    if len(coord1) == 6:
                        coord = (' '.join(coord1[:3]), ' '.join(coord1[3:]))
                    elif is_ra_dec_representation:
                        coord = _parse_ra_dec(coord)
                    else:
                        coord = coord1
                vals.append(coord)

            try:
                n_coords = sorted({len(x) for x in vals})
            except Exception as err:
                raise ValueError('One or more elements of input sequence '
                                 'does not have a length.') from err

            if len(n_coords) > 1:
                raise ValueError('Input coordinate values must have '
                                 'same number of elements, found {}'.format(n_coords))
            n_coords = n_coords[0]

            if n_coords > n_attr_names:
                raise ValueError('Input coordinates have {} values but '
                                 'representation {} only accepts {}'
                                 .format(n_coords,
                                         frame.representation_type.get_name(),
                                         n_attr_names))

            values = [list(x) for x in zip(*vals)]

            if is_scalar:
                values = [x[0] for x in values]
    else:
        raise ValueError('Cannot parse coordinates from first argument')

    try:
        for frame_attr_name, repr_attr_class, value, unit in zip(
                frame_attr_names, repr_attr_classes, values, units):
            components[frame_attr_name] = repr_attr_class(value, unit=unit,
                                                          copy=False)
    except Exception as err:
        raise ValueError('Cannot parse first argument data "{}" for attribute '
                         '{}'.format(value, frame_attr_name)) from err
    return skycoord_kwargs, components


def _get_representation_attrs(frame, units, kwargs):
    frame_attr_names = frame.representation_component_names.keys()
    repr_attr_classes = frame.representation_type.attr_classes.values()

    valid_kwargs = {}
    for frame_attr_name, repr_attr_class, unit in zip(frame_attr_names, repr_attr_classes, units):
        value = kwargs.pop(frame_attr_name, None)
        if value is not None:
            try:
                valid_kwargs[frame_attr_name] = repr_attr_class(value, unit=unit)
            except u.UnitConversionError as err:
                error_message = (
                    f"Unit '{unit}' ({unit.physical_type}) could not be applied to '{frame_attr_name}'. "
                    "This can occur when passing units for some coordinate components "
                    "when other components are specified as Quantity objects. "
                    "Either pass a list of units for all components (and unit-less coordinate data), "
                    "or pass Quantities for all components."
                )
                raise u.UnitConversionError(error_message) from err


    differential_type = frame.differential_type
    if differential_type is not None:
        for frame_name, repr_name in frame.get_representation_component_names('s').items():
            diff_attr_class = differential_type.attr_classes[repr_name]
            value = kwargs.pop(frame_name, None)
            if value is not None:
                valid_kwargs[frame_name] = diff_attr_class(value)

    return valid_kwargs


def _parse_ra_dec(coord_str):

    if isinstance(coord_str, str):
        coord1 = coord_str.split()
    else:
        raise TypeError('coord_str must be a single str')

    if len(coord1) == 6:
        coord = (' '.join(coord1[:3]), ' '.join(coord1[3:]))
    elif len(coord1) > 2:
        coord = PLUS_MINUS_RE.split(coord_str)
        coord = (coord[0], ' '.join(coord[1:]))
    elif len(coord1) == 1:
        match_j = J_PREFIXED_RA_DEC_RE.match(coord_str)
        if match_j:
            coord = match_j.groups()
            if len(coord[0].split('.')[0]) == 7:
                coord = (f'{coord[0][0:3]} {coord[0][3:5]} {coord[0][5:]}',
                         f'{coord[1][0:3]} {coord[1][3:5]} {coord[1][5:]}')
            else:
                coord = (f'{coord[0][0:2]} {coord[0][2:4]} {coord[0][4:]}',
                         f'{coord[1][0:3]} {coord[1][3:5]} {coord[1][5:]}')
        else:
            coord = PLUS_MINUS_RE.split(coord_str)
            coord = (coord[0], ' '.join(coord[1:]))
    else:
        coord = coord1

    return coord
