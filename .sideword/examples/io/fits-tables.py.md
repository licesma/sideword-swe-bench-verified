---
style: plain
---

## <module> {doc}

=====================================================================
Accessing data stored as a table in a multi-extension FITS (MEF) file
=====================================================================

FITS files can often contain large amount of multi-dimensional data and
tables. This example opens a FITS file with information
from Chandra's HETG-S instrument.

The example uses `astropy.utils.data` to download multi-extension FITS (MEF)
file, `astropy.io.fits` to investigate the header, and
`astropy.table.Table` to explore the data.

-------------------

*By: Lia Corrales, Adrian Price-Whelan, and Kelle Cruz*

*License: BSD*

-------------------



## <module>#import:astropy.utils.data {lead}
\#############################################################################
Use `astropy.utils.data` subpackage to download the FITS file used in this
example. Also import `~astropy.table.Table` from the `astropy.table` subpackage
and `astropy.io.fits`

## event_filename {lead}
\#############################################################################
Download a FITS file

## <module>#call:fits.info {lead}
\#############################################################################
Display information about the contents of the FITS file.

## events {lead}
\#############################################################################
Extension 1, EVENTS, is a Table that contains information about each X-ray
photon that hit Chandra's HETG-S detector.

Use `~astropy.table.Table` to read the table

## <module>#call:print~1 {lead}
\#############################################################################
Print the column names of the Events Table.

## <module>#call:print~2 {lead}
\#############################################################################
If a column contains unit information, it will have an associated
`astropy.units` object.

## <module>#call:print~3 {lead}
\#############################################################################
Print the data stored in the Energy column.
