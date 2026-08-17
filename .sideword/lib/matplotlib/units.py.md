---
style: numpy
---

## <module> {doc}

The classes here provide support for using custom classes with
Matplotlib, e.g., those that do not expose the array interface but know
how to convert themselves to arrays.  It also supports classes with
units and units conversion.  Use cases include converters for custom
objects, e.g., a list of datetime objects, as well as for objects that
are unit aware.  We don't assume any particular units implementation;
rather a units implementation must register with the Registry converter
dictionary and provide a `ConversionInterface`.  For example,
here is a complete implementation which supports plotting with native
datetime objects::

    import matplotlib.units as units
    import matplotlib.dates as dates
    import matplotlib.ticker as ticker
    import datetime

    class DateConverter(units.ConversionInterface):

        @staticmethod
        def convert(value, unit, axis):
            "Convert a datetime value to a scalar or array."
            return dates.date2num(value)

        @staticmethod
        def axisinfo(unit, axis):
            "Return major and minor tick locators and formatters."
            if unit != 'date':
                return None
            majloc = dates.AutoDateLocator()
            majfmt = dates.AutoDateFormatter(majloc)
            return units.AxisInfo(majloc=majloc, majfmt=majfmt, label='date')

        @staticmethod
        def default_units(x, axis):
            "Return the default unit for x or None."
            return 'date'

    # Finally we register our object type with the Matplotlib units registry.
    units.registry[datetime.date] = DateConverter()


## _is_natively_supported {doc}

    Return whether *x* is of a type that Matplotlib natively supports or an
    array of objects of such types.
    

## _is_natively_supported#if:np.iterable(x) {lead}
Matplotlib natively supports all number types except Decimal.

## _is_natively_supported#if:np.iterable(x)/for:thisx in x {lead}
Assume lists are homogeneous as other functions in unit system.

## AxisInfo {doc}

    Information to support default axis labeling, tick labeling, and limits.

    An instance of this class must be returned by
    `ConversionInterface.axisinfo`.
    

## AxisInfo.__init__ {doc}

        Parameters
        ----------
        majloc, minloc : Locator, optional
            Tick locators for the major and minor ticks.
        majfmt, minfmt : Formatter, optional
            Tick formatters for the major and minor ticks.
        label : str, optional
            The default axis label.
        default_limits : optional
            The default min and max limits of the axis if no data has
            been plotted.

        Notes
        -----
        If any of the above are ``None``, the axis will simply use the
        default value.
        

## ConversionInterface {doc}

    The minimal interface for a converter to take custom data types (or
    sequences) and convert them to values Matplotlib can use.
    

## ConversionInterface.axisinfo {doc}
Return an `.AxisInfo` for the axis with the specified units.

## ConversionInterface.default_units {doc}
Return the default unit for *x* or ``None`` for the given axis.

## ConversionInterface.convert {doc}

        Convert *obj* using *unit* for the specified *axis*.

        If *obj* is a sequence, return the converted sequence.  The output must
        be a sequence of scalars that can be used by the numpy array layer.
        

## ConversionInterface.is_numlike {doc}

        The Matplotlib datalim, autoscaling, locators etc work with scalars
        which are the units converted to floats given the current unit.  The
        converter may be passed these floats, or arrays of them, even when
        units are set.
        

## DecimalConverter {doc}
Converter for decimal.Decimal data to float.

## DecimalConverter.convert {doc}

        Convert Decimals to floats.

        The *unit* and *axis* arguments are not used.

        Parameters
        ----------
        value : decimal.Decimal or iterable
            Decimal or list of Decimal need to be converted
        

## DecimalConverter.convert#if:isinstance(value, Decimal)/elif:isinstance(value, ma.MaskedArray) {lead}
value is Iterable[Decimal]

## DecimalConverter.convert {post}
axisinfo and default_units can be inherited as Decimals are Numbers.

## Registry {doc}
Register types with conversion interface.

## Registry.get_converter {doc}
Get the converter interface instance for *x*, or None.

## Registry.get_converter#assign:x {lead}
Unpack in case of e.g. Pandas or xarray object

## Registry.get_converter#if:isinstance(x, np.ndarray)/assign:x {lead}
In case x in a masked array, access the underlying data (only its
type matters).  If x is a regular ndarray, getdata() just returns
the array itself.

## Registry.get_converter#if:isinstance(x, np.ndarray)/if:not x.size {lead}
If there are no elements in x, infer the units from its dtype

## Registry.get_converter#for:cls in type(x).__mro__ {trail}
Look up in the cache.

## Registry.get_converter#try {trail}
If cache lookup fails, look up based on first element...

## Registry.get_converter#try/else/if:type(first) is not type(x) {lead}
... and avoid infinite recursion for pathological iterables for
which indexing returns instances of the same iterable class.
