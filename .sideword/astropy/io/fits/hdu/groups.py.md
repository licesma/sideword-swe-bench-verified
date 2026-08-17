---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## Group {doc}

    One group of the random group data.
    

## Group.data#return {lead}
The last column in the coldefs is the data portion of the group

## Group.par {doc}

        Get the group parameter value.
        

## Group.par#if:_is_int(parname)/else/if:len(indx) == 1/else {lead}
if more than one group parameter have the same name

## Group.setpar {doc}

        Set the group parameter value.
        

## Group.setpar#if:_is_int(parname) {lead}
TODO: It would be nice if, instead of requiring a multi-part value to
be an array, there were an *option* to automatically split the value
into multiple columns if it doesn't already fit in the array data
type.

## Group.setpar#if:_is_int(parname)/else/if:len(indx) == 1/else {lead}
if more than one group parameter have the same name, the
value must be a list (or tuple) containing arrays

## GroupData {doc}

    Random groups data object.

    Allows structured access to FITS Group data in a manner analogous
    to tables.
    

## GroupData.__new__ {doc}

        Parameters
        ----------
        input : array or FITS_rec instance
            input data, either the group data itself (a
            `numpy.ndarray`) or a record array (`FITS_rec`) which will
            contain both group parameter info and the data.  The rest
            of the arguments are used only for the first case.

        bitpix : int
            data type as expressed in FITS ``BITPIX`` value (8, 16, 32,
            64, -32, or -64)

        pardata : sequence of arrays
            parameter data, as a list of (numeric) arrays.

        parnames : sequence of str
            list of parameter names.

        bscale : int
            ``BSCALE`` of the data

        bzero : int
            ``BZERO`` of the data

        parbscales : sequence of int
            list of bscales for the parameters

        parbzeros : sequence of int
            list of bzeros for the parameters
        

## GroupData.__new__#if:not isinstance(input, FITS_rec)/assign:fits_fmt {trail}
-32 -> 'E'

## GroupData.__new__#if:not isinstance(input, FITS_rec)/assign:format {trail}
'E' -> 'f4'

## GroupData._data_field {lead}
By default the data field will just be 'DATA', but it may be
uniquified if 'DATA' is already used by one of the group names

## GroupData.__new__#if:not isinstance(input, FITS_rec)/for:idx, name in enumerate(unique_parnames[:-1])/assign:scale, zero {lead}
Note: _get_scale_factors is used here and in other cases
below to determine whether the column has non-default
scale/zero factors.
TODO: Find a better way to do this than using this interface

## GroupData.data {doc}

        The raw group data represented as a multi-dimensional `numpy.ndarray`
        array.
        

## GroupData.data#return {lead}
The last column in the coldefs is the data portion of the group

## GroupData.par {doc}

        Get the group parameter values.
        

## GroupData.par#if:_is_int(parname)/else/if:len(indx) == 1/else {lead}
if more than one group parameter have the same name

## GroupsHDU {doc}

    FITS Random Groups HDU class.

    See the :ref:`random-groups` section in the Astropy documentation for more
    details on working with this type of HDU.
    

## GroupsHDU.__init__#if:len(self._axes) <= 0 {lead}
Update the axes; GROUPS HDUs should always have at least one axis

## GroupsHDU.data {doc}

        The data of a random group FITS file will be like a binary table's
        data.
        

## GroupsHDU.parnames {doc}
The names of the group parameters as described by the header.

## GroupsHDU.parnames#return {lead}
The FITS standard doesn't really say what to do if a parname is
missing, so for now just assume that won't happen

## GroupsHDU.columns#call:parnames.append {lead}
Now create columns from collected parameters, but first add the DATA
column too, to contain the group data.

## GroupsHDU._nrows#if:not self._data_loaded/return {lead}
The number of 'groups' equates to the number of rows in the table
representation of the data

## GroupsHDU._theap#return {lead}
Only really a lazyproperty for symmetry with _TableBaseHDU

## GroupsHDU.size {doc}

        Returns the size (in bytes) of the HDU's data part.
        

## GroupsHDU.size#if:naxis > 1 {lead}
for random group image, NAXIS1 should be 0, so we skip NAXIS1.

## GroupsHDU.update_header#if:self._data_loaded/if:isinstance(self.data, GroupData)/elif:self.data is None/assign:field0_code {trail}
For lack of a better default

## GroupsHDU.update_header#for:idx, axis in enumerate(self._axes) {lead}
add NAXISi if it does not exist

## GroupsHDU.update_header#for:idx in range(len(self._axes) + 1, old_naxis + 1) {lead}
delete extra NAXISi's

## GroupsHDU.update_header#if:'EXTEND' in self._header {lead}
Update the position of the EXTEND keyword if it already exists

## GroupsHDU._writedata_internal {doc}

        Basically copy/pasted from `_ImageBaseHDU._writedata_internal()`, but
        we have to get the data's byte order a different way...

        TODO: Might be nice to store some indication of the data's byte order
        as an attribute or function so that we don't have to do this.
        

## GroupsHDU._writedata_internal#if:self.data is not None/if:sys.byteorder == 'little' {lead}
Based on the system type, determine the byteorders that
would need to be swapped to get to big-endian output

## GroupsHDU._writedata_internal#if:self.data is not None/if:_is_pseudo_unsigned(self.data.dtype) {lead}
deal with unsigned integer 16, 32 and 64 data

## GroupsHDU._writedata_internal#if:self.data is not None/if:_is_pseudo_unsigned(self.data.dtype)/assign:output {lead}
Convert the unsigned array to signed

## GroupsHDU._writedata_internal#if:self.data is not None/if:not fileobj.simulateonly/if:should_swap/if:output.flags.writeable/else/call:fileobj.writearray {lead}
For read-only arrays, there is no way around making
a byteswapped copy of the data.

## GroupsHDU._verify#call:self.req_cards~1 {lead}
Verify locations and values of mandatory keywords.

## GroupsHDU._calculate_datasum {doc}

        Calculate the value for the ``DATASUM`` card in the HDU.
        

## GroupsHDU._calculate_datasum#if:self._has_data/assign:byteorder {lead~1}
We have the data to be used.

## GroupsHDU._calculate_datasum#if:self._has_data/assign:byteorder {lead~2}
Check the byte order of the data.  If it is little endian we
must swap it before calculating the datasum.
TODO: Maybe check this on a per-field basis instead of assuming
that all fields have the same byte order?

## GroupsHDU._calculate_datasum#if:self._has_data/if:byteorder != '>'/if:self.data.flags.writeable/else/assign:d {lead}
If the data is not writeable, we just make a byteswapped
copy and don't bother changing it back after

## GroupsHDU._calculate_datasum#if:self._has_data/if:byteswapped {lead}
If the data was byteswapped in this method then return it to
its original little-endian order.

## GroupsHDU._calculate_datasum#if:self._has_data/else/return {lead}
This is the case where the data has not been read from the file
yet.  We can handle that in a generic manner so we do it in the
base class.  The other possibility is that there is no data at
all.  This can also be handled in a generic manner.

## GroupsHDU._summary#if:shape {lead}
Drop the first axis from the shape

## GroupsHDU._summary#if:shape/if:shape and all(shape)/assign:format {lead}
Update the format

## GroupsHDU._summary#assign:gcount {lead}
Update the GCOUNT report

## _par_indices {doc}

    Given a list of objects, returns a mapping of objects in that list to the
    index or indices at which that object was found in the list.
    

## _par_indices#for:idx, name in enumerate(names)/assign:name {lead}
Case insensitive

## _unique_parnames {doc}

    Given a list of parnames, including possible duplicates, returns a new list
    of parnames with duplicates prepended by one or more underscores to make
    them unique.  This is also case insensitive.
    
