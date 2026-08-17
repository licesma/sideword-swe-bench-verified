---
style: plain
---

## Driver {doc}

    Wrap a GDAL/OGR Data Source Driver.
    For more information, see the C API source code:
    https://www.gdal.org/gdal_8h.html - https://www.gdal.org/ogr__api_8h.html
    

## Driver._alias {lead}
Case-insensitive aliases for some GDAL/OGR Drivers.
For a complete list of original driver names see
https://www.gdal.org/ogr_formats.html (vector)
https://www.gdal.org/formats_list.html (raster)

## Driver._alias#key:esri {lead}
vector

## Driver._alias#key:tiff {lead}
raster

## Driver.__init__ {doc}

        Initialize an GDAL/OGR driver on either a string or integer input.
        

## Driver.__init__#if:isinstance(dr_input, str)/call:self.ensure_registered {lead}
If a string name of the driver was passed in

## Driver.__init__#if:isinstance(dr_input, str)/if:dr_input.lower() in self._alias {lead}
Checking the alias dictionary (case-insensitive) to see if an
alias exists for the given driver.

## Driver.__init__#if:isinstance(dr_input, str)/for:iface in (vcapi, rcapi) {lead}
Attempting to get the GDAL/OGR driver by the string name.

## Driver.__init__#if:not driver {lead}
Making sure we get a valid pointer to the OGR Driver

## Driver.ensure_registered {doc}

        Attempt to register all the data source drivers.
        

## Driver.ensure_registered#if:not vcapi.get_driver_count() {lead}
Only register all if the driver counts are 0 (or else all drivers
will be registered over and over again)

## Driver.driver_count {doc}

        Return the number of GDAL/OGR data source drivers registered.
        

## Driver.name {doc}

        Return description/name string for this driver.
        
