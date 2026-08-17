---
style: plain
---

## <module>#import:warnings {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## kepler_fits_reader#assign:telescope {lead}
Get the lightcurve HDU

## kepler_fits_reader#if:hdu.header['TIMESYS'] != 'TDB' {lead}
Check time scale

## kepler_fits_reader#if:"T" in tab.colnames {lead}
Some KEPLER files have a T column instead of TIME.

## kepler_fits_reader#for:colname in tab.colnames/if:unit and isinstance(tab[colname], MaskedColumn) {lead}
Make masks nan for any column which will turn into a Quantity
later. TODO: remove once we support Masked Quantities properly?

## kepler_fits_reader#for:colname in tab.colnames/if:unit == 'e-/s' {lead}
Fix units

## kepler_fits_reader#for:colname in tab.colnames/call:tab.rename_column {lead}
Rename columns to lowercase

## kepler_fits_reader#assign:nans {lead}
Filter out NaN rows

## kepler_fits_reader#assign:reference_date {lead}
Time column is dependent on source and we correct it here

## kepler_fits_reader#call:tab.remove_column {lead}
Remove original time column
