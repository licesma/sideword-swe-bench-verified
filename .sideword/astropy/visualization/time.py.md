---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## time_support.AstropyTimeLocator.__init__ {lead}
Note: we default to AutoLocator since many time formats
can just use this.

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS {lead}
Where we put the ticks depends on the format we are using

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/assign:vrange {lead}
If we are here, we need to check what the range of values
is and decide how to find tick locations accordingly

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366 {trail}
greater than a month

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/assign:tmin {lead~1}
We need to be careful here since not all years and months have
the same length

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/assign:tmin {lead~2}
Start off by converting the values from the range to
datetime objects, so that we can easily extract the year and
month.

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/assign:ymin {lead}
Find the range of years

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/if:ymax > ymin + 1 {trail}
greater than a year

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/if:ymax > ymin + 1/assign:ystep {lead}
Find the step we want to use

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/if:ymax > ymin + 1/assign:times {lead}
Generate the years for these steps

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/if:ymax > ymin + 1/else {trail}
greater than a month but less than a year

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/if:ymax > ymin + 1/else/assign:times {lead}
Generate the months for these steps

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/assign:values {lead}
Convert back to MJD

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/elif:vrange > 1 {trail}
greater than a day

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/else/assign:dv~1 {lead}
Determine ideal step

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/else/assign:dv~2 {lead}
And round to nearest sensible value

## time_support.AstropyTimeLocator.tick_values#if:self._converter.format in YMDHMS_FORMATS/if:(self._converter.format != 'yday' and vrange > 31) or vrange > 366/else/assign:imin {lead}
Determine tick locations

## time_support.AstropyTimeLocator.tick_values#assign:values {lead}
Get rid of values outside of the input interval

## time_support.AstropyTimeFormatter.__call__#if:self._converter.format in STR_FORMATS {lead}
Needed for Matplotlib <3.1

## time_support.MplTimeConverter._original_converter {lead}
Keep track of original converter in case the context manager is
used in a nested way.

## time_support.MplTimeConverter.convert {doc}

            Convert a Time value to a scalar or array.
            

## time_support.MplTimeConverter.axisinfo {doc}

            Return major and minor tick locators and formatters.
            
