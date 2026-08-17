---
style: numpy
---

## <module> {doc}

Plotting of string "category" data: ``plot(['d', 'f', 'a'], [1, 2, 3])`` will
plot three points with x-axis values of 'd', 'f', 'a'.

See :doc:`/gallery/lines_bars_and_markers/categorical_variables` for an
example.

The module uses Matplotlib's `matplotlib.units` mechanism to convert from
strings to integers and provides a tick locator, a tick formatter, and the
`.UnitData` class that creates and stores the string-to-integer mapping.


## StrCategoryConverter.convert {doc}

        Convert strings in *value* to floats using mapping information stored
        in the *unit* object.

        Parameters
        ----------
        value : str or iterable
            Value or list of values to be converted.
        unit : `.UnitData`
            An object mapping strings to integers.
        axis : `~matplotlib.axis.Axis`
            The axis on which the converted value is plotted.

            .. note:: *axis* is unused.

        Returns
        -------
        float or ndarray[float]
        

## StrCategoryConverter.convert#assign:values {lead}
dtype = object preserves numerical pass throughs

## StrCategoryConverter.convert#with:_api.suppress_matplotlib_deprecation_warning() {lead}
pass through sequence of non binary numbers

## StrCategoryConverter.convert#call:unit.update {lead}
force an update so it also does type checking

## StrCategoryConverter.axisinfo {doc}

        Set the default axis ticks and labels.

        Parameters
        ----------
        unit : `.UnitData`
            object string unit information for value
        axis : `~matplotlib.axis.Axis`
            axis for which information is being set

            .. note:: *axis* is not used

        Returns
        -------
        `~matplotlib.units.AxisInfo`
            Information to support default tick labeling

        

## StrCategoryConverter.axisinfo#assign:majloc {lead}
locator and formatter take mapping dict because
args need to be pass by reference for updates

## StrCategoryConverter.default_units {doc}

        Set and update the `~matplotlib.axis.Axis` units.

        Parameters
        ----------
        data : str or iterable of str
        axis : `~matplotlib.axis.Axis`
            axis on which the data is plotted

        Returns
        -------
        `.UnitData`
            object storing string to integer mapping
        

## StrCategoryConverter.default_units#if:axis.units is None {lead}
the conversion call stack is default_units -> axis_info -> convert

## StrCategoryLocator {doc}
Tick at every integer mapping of the string data.

## StrCategoryLocator.__init__ {doc}

        Parameters
        ----------
        units_mapping : dict
            Mapping of category names (str) to indices (int).
        

## StrCategoryLocator.__call__#return {lead}
docstring inherited

## StrCategoryLocator.tick_values#return {lead}
docstring inherited

## StrCategoryFormatter {doc}
String representation of the data at every tick.

## StrCategoryFormatter.__init__ {doc}

        Parameters
        ----------
        units_mapping : dict
            Mapping of category names (str) to indices (int).
        

## StrCategoryFormatter.__call__#return {lead}
docstring inherited

## StrCategoryFormatter.format_ticks#assign:r_mapping {lead}
docstring inherited

## StrCategoryFormatter._text {doc}
Convert text values into utf-8 or ascii strings.

## UnitData.__init__ {doc}

        Create mapping between unique categorical values and integer ids.

        Parameters
        ----------
        data : iterable
            sequence of string values
        

## UnitData._str_is_convertible {doc}

        Helper method to check whether a string can be parsed as float or date.
        

## UnitData._str_is_convertible#try/except:ValueError/try/except:(ValueError, TypeError)/return {lead}
TypeError if dateutil >= 2.8.1 else ValueError

## UnitData.update {doc}

        Map new values to integer identifiers.

        Parameters
        ----------
        data : iterable of str or bytes

        Raises
        ------
        TypeError
            If elements in *data* are neither str nor bytes.
        

## UnitData.update#assign:convertible {lead}
check if convertible to number:

## UnitData.update#for:val in OrderedDict.fromkeys(data)/call:_api.check_isinstance {lead}
OrderedDict just iterates over unique values in data.

## UnitData.update#for:val in OrderedDict.fromkeys(data)/if:convertible/assign:convertible {lead}
this will only be called so long as convertible is True.

## <module>#assign:units.registry[str] {lead}
Register the converter with Matplotlib's unit framework
