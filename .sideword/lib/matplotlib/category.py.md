---
style: numpy
---

## <module> {doc}

Module that allows plotting of string "category" data.  i.e.
``plot(['d', 'f', 'a'],[1, 2, 3])`` will plot three points with x-axis
values of 'd', 'f', 'a'.

See :doc:`/gallery/lines_bars_and_markers/categorical_variables` for an
example.

The module uses Matplotlib's `matplotlib.units` mechanism to convert from
strings to integers, provides a tick locator and formatter, and the
class:`.UnitData` that creates and stores the string-to-integer mapping.


## StrCategoryConverter.convert {doc}
Convert strings in value to floats using
        mapping information store in the unit object.

        Parameters
        ----------
        value : string or iterable
            Value or list of values to be converted.
        unit : `.UnitData`
            An object mapping strings to integers.
        axis : `~matplotlib.axis.Axis`
            axis on which the converted value is plotted.

            .. note:: *axis* is unused.

        Returns
        -------
        mapped_value : float or ndarray[float]
        

## StrCategoryConverter.convert#assign:values {lead}
dtype = object preserves numerical pass throughs

## StrCategoryConverter.convert#if:all((units.ConversionInterface.is_numlike(v) and not isinstance(v, (str, bytes))) for v in values) {lead}
pass through sequence of non binary numbers

## StrCategoryConverter.convert#call:unit.update {lead}
force an update so it also does type checking

## StrCategoryConverter.axisinfo {doc}
Sets the default axis ticks and labels

        Parameters
        ----------
        unit : `.UnitData`
            object string unit information for value
        axis : `~matplotlib.Axis.axis`
            axis for which information is being set

        Returns
        -------
        axisinfo : `~matplotlib.units.AxisInfo`
            Information to support default tick labeling

        .. note: axis is not used
        

## StrCategoryConverter.axisinfo#assign:majloc {lead}
locator and formatter take mapping dict because
args need to be pass by reference for updates

## StrCategoryConverter.default_units {doc}
Sets and updates the :class:`~matplotlib.Axis.axis` units.

        Parameters
        ----------
        data : string or iterable of strings
        axis : `~matplotlib.Axis.axis`
            axis on which the data is plotted

        Returns
        -------
        class : `.UnitData`
            object storing string to integer mapping
        

## StrCategoryConverter.default_units#if:axis.units is None {lead}
the conversion call stack is supposed to be
default_units->axis_info->convert

## StrCategoryLocator {doc}
tick at every integer mapping of the string data

## StrCategoryLocator.__init__ {doc}

        Parameters
        -----------
        units_mapping : Dict[str, int]
             string:integer mapping
        

## StrCategoryFormatter {doc}
String representation of the data at every tick

## StrCategoryFormatter.__init__ {doc}

        Parameters
        ----------
        units_mapping : Dict[Str, int]
            string:integer mapping
        

## StrCategoryFormatter._text {doc}
Converts text values into utf-8 or ascii strings.
        

## UnitData.__init__ {doc}

        Create mapping between unique categorical values and integer ids.

        Parameters
        ----------
        data : iterable
            sequence of string values
        

## UnitData._str_is_convertible {doc}

        Helper method to see if a string can be cast to float or
        parsed as date.
        

## UnitData.update {doc}
Maps new values to integer identifiers.

        Parameters
        ----------
        data : iterable
            sequence of string values

        Raises
        ------
        TypeError
              If the value in data is not a string, unicode, bytes type
        

## UnitData.update#assign:convertible {lead}
check if convertible to number:

## UnitData.update#for:val in OrderedDict.fromkeys(data)/if:not isinstance(val, (str, bytes)) {lead}
OrderedDict just iterates over unique values in data.

## UnitData.update#for:val in OrderedDict.fromkeys(data)/if:convertible/assign:convertible {lead}
this will only be called so long as convertible is True.

## <module>#assign:units.registry[str] {lead}
Register the converter with Matplotlib's unit framework
