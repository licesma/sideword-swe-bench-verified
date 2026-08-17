---
style: plain
---

## Driver {doc}

    Wraps a GDAL/OGR Data Source Driver.
    For more information, see the C API source code:
    http://www.gdal.org/gdal_8h.html - http://www.gdal.org/ogr__api_8h.html
    

## Driver._alias {lead}
Case-insensitive aliases for some GDAL/OGR Drivers.
For a complete list of original driver names see
http://www.gdal.org/ogr_formats.html (vector)
http://www.gdal.org/formats_list.html (raster)

## Driver._alias#key:esri {lead}
vector

## Driver._alias#key:tiff {lead}
raster

## Driver.__init__ {doc}

        Initializes an GDAL/OGR driver on either a string or integer input.
        

## Driver.__init__#if:isinstance(dr_input, six.string_types)/call:self.ensure_registered {lead}
If a string name of the driver was passed in

## Driver.__init__#if:isinstance(dr_input, six.string_types)/if:dr_input.lower() in self._alias {lead}
Checking the alias dictionary (case-insensitive) to see if an
alias exists for the given driver.

## Driver.__init__#if:isinstance(dr_input, six.string_types)/for:iface in (vcapi, rcapi) {lead}
Attempting to get the GDAL/OGR driver by the string name.

## Driver.__init__#if:not driver {lead}
Making sure we get a valid pointer to the OGR Driver

## Driver.ensure_registered {doc}

        Attempts to register all the data source drivers.
        

## Driver.ensure_registered#if:not vcapi.get_driver_count() {lead}
Only register all if the driver counts are 0 (or else all drivers
will be registered over and over again)

## Driver.driver_count {doc}

        Returns the number of GDAL/OGR data source drivers registered.
        

## Driver.name {doc}

        Returns description/name string for this driver.
        
