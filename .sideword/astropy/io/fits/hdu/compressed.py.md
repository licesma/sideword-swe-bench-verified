---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## COMPRESSION_ENABLED {lead}
This global variable is used e.g., when calling fits.open with
disable_image_compression which temporarily changes the global variable to
False. This should ideally be refactored to avoid relying on global module
variables.

## NO_DITHER {lead}
Quantization dithering method constants; these are right out of fitsio.h

## DEFAULT_COMPRESSION_TYPE {lead}
Default compression parameter values

## CompImageHeader {doc}

    Header object for compressed image HDUs designed to keep the compression
    header and the underlying image header properly synchronized.

    This essentially wraps the image header, so that all values are read from
    and written to the image header.  However, updates to the image header will
    also update the table header where appropriate.

    Note that if no image header is passed in, the code will instantiate a
    regular `~astropy.io.fits.Header`.
    

## CompImageHeader._keyword_remaps {lead}
TODO: The difficulty of implementing this screams a need to rewrite this
module

## CompImageHeader._indexed_compression_keywords#item:"ZNAXIS" {post}
TODO: Once it place it should be possible to manage some of this through
the schema system, but it's not quite ready for that yet.  Also it still
makes more sense to change CompImageHDU to subclass ImageHDU :/

## CompImageHeader.__new__#if:image_header is None {lead}
2019-09-14 (MHvK): No point wrapping anything if no image_header is
given.  This happens if __getitem__ and copy are called - our super
class will aim to initialize a new, possibly partially filled
header, but we cannot usefully deal with that.
TODO: the above suggests strongly we should *not* subclass from
Header.  See also comment above about the need for reorganization.

## CompImageHeader.__setitem__ {lead}
We need to override and Header methods that can modify the header, and
ensure that they sync with the underlying _table_header

## CompImageHeader.__setitem__#if:self._set_slice(key, value, self) {lead}
This isn't pretty, but if the `key` is either an int or a tuple we
need to figure out what keyword name that maps to before doing
anything else; these checks will be repeated later in the
super().__setitem__ call but I don't see another way around it
without some major refactoring

## CompImageHeader.__setitem__#if:isinstance(key, int)/else/assign:keyword, index {lead}
We don't want to specify and index otherwise, because that will
break the behavior for new keywords and for commentary keywords

## CompImageHeader.__setitem__#if:index is not None {post}
Else this will pass through to ._update

## CompImageHeader.__delitem__#if:isinstance(key, slice) or self._haswildcard(key)/return {lead}
If given a slice pass that on to the superclass and bail out
early; we only want to make updates to _table_header when given
a key specifying a single keyword

## CompImageHeader.append#if:isinstance(card, str) {lead}
This logic unfortunately needs to be duplicated from the base class
in order to determine the keyword

## CompImageHeader.append#if:str(card).startswith("HIERARCH ") and not remapped_keyword.startswith( "HIERARCH " ) {lead}
card.keyword strips the HIERARCH if present so this must be added
back to avoid a warning.

## CompImageHeader.append#call:self._table_header.append {lead}
Here we disable the use of blank cards, because the call above to
Header.append may have already deleted a blank card in the table
header, thanks to inheritance: Header.append calls 'del self[-1]'
to delete a blank card, which calls CompImageHeader.__deltitem__,
which deletes the blank card both in the image and the table headers!

## CompImageHeader.insert#if:isinstance(key, int)/if:after {lead}
Determine condition to pass through to append

## CompImageHeader.insert#assign:remapped_index {lead}
Now the tricky part is to determine where to insert in the table
header.  If given a numerical index we need to map that to the
corresponding index in the table header.  Although rare, there may be
cases where there is no mapping in which case we just try the same
index
NOTE: It is crucial that remapped_index in particular is figured out
before the image header is modified

## CompImageHeader.insert#call:self._table_header.insert {lead}
Here we disable the use of blank cards, because the call above to
Header.insert may have already deleted a blank card in the table
header, thanks to inheritance: Header.insert calls 'del self[-1]'
to delete a blank card, which calls CompImageHeader.__delitem__,
which deletes the blank card both in the image and the table headers!

## CompImageHeader._update#if:keyword in Card._commentary_keywords/return {lead}
Otherwise this will result in a duplicate insertion

## CompImageHeader._relativeinsert {lead}
Last piece needed (I think) for synchronizing with the real header
This one is tricky since _relativeinsert calls insert

## CompImageHeader._relativeinsert#if:before is None {lead}
Now we have to figure out how to remap 'before' and 'after'

## CompImageHeader._remap_keyword#param:cls {post}
Given a keyword that one might set on an image, remap that keyword to
the name used for it in the COMPRESSED HDU header
This is mostly just a lookup in _keyword_remaps, but needs handling
for NAXISn keywords

## CompImageHeader._remap_keyword#return {lead}
If the keyword does not need to be remapped then just return the
original keyword

## CompImageHeader._remap_index#if:not isinstance(idx, int) {lead}
Given an integer index into this header, map that to the index in the
table header for the same card.  If the card doesn't exist in the
table header (generally should *not* be the case) this will just
return the same index
This *does* also accept a keyword or (keyword, repeat) tuple and
obtains the associated numerical index with self._cardindex

## CompImageHeader.clear {doc}

        Remove all cards from the header.
        

## CompImageHDU {lead}
TODO: Fix this class so that it doesn't actually inherit from BinTableHDU,
but instead has an internal BinTableHDU reference

## CompImageHDU {doc}

    Compressed Image HDU class.
    

## CompImageHDU.__init__ {doc}

        Parameters
        ----------
        data : array, optional
            Uncompressed image data

        header : `~astropy.io.fits.Header`, optional
            Header to be associated with the image; when reading the HDU from a
            file (data=DELAYED), the header read from the file

        name : str, optional
            The ``EXTNAME`` value; if this value is `None`, then the name from
            the input image header will be used; if there is no name in the
            input image header then the default name ``COMPRESSED_IMAGE`` is
            used.

        compression_type : str, optional
            Compression algorithm: one of
            ``'RICE_1'``, ``'RICE_ONE'``, ``'PLIO_1'``, ``'GZIP_1'``,
            ``'GZIP_2'``, ``'HCOMPRESS_1'``, ``'NOCOMPRESS'``

        tile_shape : tuple, optional
            Compression tile shape, which should be specified using the default
            Numpy convention for array shapes (C order). The default is to
            treat each row of image as a tile.

        hcomp_scale : float, optional
            HCOMPRESS scale parameter

        hcomp_smooth : float, optional
            HCOMPRESS smooth parameter

        quantize_level : float, optional
            Floating point quantization level; see note below

        quantize_method : int, optional
            Floating point quantization dithering method; can be either
            ``NO_DITHER`` (-1; default), ``SUBTRACTIVE_DITHER_1`` (1), or
            ``SUBTRACTIVE_DITHER_2`` (2); see note below

        dither_seed : int, optional
            Random seed to use for dithering; can be either an integer in the
            range 1 to 1000 (inclusive), ``DITHER_SEED_CLOCK`` (0; default), or
            ``DITHER_SEED_CHECKSUM`` (-1); see note below

        Notes
        -----
        The astropy.io.fits package supports 2 methods of image compression:

            1) The entire FITS file may be externally compressed with the gzip
               or pkzip utility programs, producing a ``*.gz`` or ``*.zip``
               file, respectively.  When reading compressed files of this type,
               Astropy first uncompresses the entire file into a temporary file
               before performing the requested read operations.  The
               astropy.io.fits package does not support writing to these types
               of compressed files.  This type of compression is supported in
               the ``_File`` class, not in the `CompImageHDU` class.  The file
               compression type is recognized by the ``.gz`` or ``.zip`` file
               name extension.

            2) The `CompImageHDU` class supports the FITS tiled image
               compression convention in which the image is subdivided into a
               grid of rectangular tiles, and each tile of pixels is
               individually compressed.  The details of this FITS compression
               convention are described at the `FITS Support Office web site
               <https://fits.gsfc.nasa.gov/registry/tilecompression.html>`_.
               Basically, the compressed image tiles are stored in rows of a
               variable length array column in a FITS binary table.  The
               astropy.io.fits recognizes that this binary table extension
               contains an image and treats it as if it were an image
               extension.  Under this tile-compression format, FITS header
               keywords remain uncompressed.  At this time, Astropy does not
               support the ability to extract and uncompress sections of the
               image without having to uncompress the entire image.

        The astropy.io.fits package supports 3 general-purpose compression
        algorithms plus one other special-purpose compression technique that is
        designed for data masks with positive integer pixel values.  The 3
        general purpose algorithms are GZIP, Rice, and HCOMPRESS, and the
        special-purpose technique is the IRAF pixel list compression technique
        (PLIO).  The ``compression_type`` parameter defines the compression
        algorithm to be used.

        The FITS image can be subdivided into any desired rectangular grid of
        compression tiles.  With the GZIP, Rice, and PLIO algorithms, the
        default is to take each row of the image as a tile.  The HCOMPRESS
        algorithm is inherently 2-dimensional in nature, so the default in this
        case is to take 16 rows of the image per tile.  In most cases, it makes
        little difference what tiling pattern is used, so the default tiles are
        usually adequate.  In the case of very small images, it could be more
        efficient to compress the whole image as a single tile.  Note that the
        image dimensions are not required to be an integer multiple of the tile
        dimensions; if not, then the tiles at the edges of the image will be
        smaller than the other tiles.  The ``tile_shape`` parameter may be
        provided as a list of tile sizes, one for each dimension in the image.
        For example a ``tile_shape`` value of ``(100,100)`` would divide a 300 X
        300 image into 9 100 X 100 tiles.

        The 4 supported image compression algorithms are all 'lossless' when
        applied to integer FITS images; the pixel values are preserved exactly
        with no loss of information during the compression and uncompression
        process.  In addition, the HCOMPRESS algorithm supports a 'lossy'
        compression mode that will produce larger amount of image compression.
        This is achieved by specifying a non-zero value for the ``hcomp_scale``
        parameter.  Since the amount of compression that is achieved depends
        directly on the RMS noise in the image, it is usually more convenient
        to specify the ``hcomp_scale`` factor relative to the RMS noise.
        Setting ``hcomp_scale = 2.5`` means use a scale factor that is 2.5
        times the calculated RMS noise in the image tile.  In some cases it may
        be desirable to specify the exact scaling to be used, instead of
        specifying it relative to the calculated noise value.  This may be done
        by specifying the negative of the desired scale value (typically in the
        range -2 to -100).

        Very high compression factors (of 100 or more) can be achieved by using
        large ``hcomp_scale`` values, however, this can produce undesirable
        'blocky' artifacts in the compressed image.  A variation of the
        HCOMPRESS algorithm (called HSCOMPRESS) can be used in this case to
        apply a small amount of smoothing of the image when it is uncompressed
        to help cover up these artifacts.  This smoothing is purely cosmetic
        and does not cause any significant change to the image pixel values.
        Setting the ``hcomp_smooth`` parameter to 1 will engage the smoothing
        algorithm.

        Floating point FITS images (which have ``BITPIX`` = -32 or -64) usually
        contain too much 'noise' in the least significant bits of the mantissa
        of the pixel values to be effectively compressed with any lossless
        algorithm.  Consequently, floating point images are first quantized
        into scaled integer pixel values (and thus throwing away much of the
        noise) before being compressed with the specified algorithm (either
        GZIP, RICE, or HCOMPRESS).  This technique produces much higher
        compression factors than simply using the GZIP utility to externally
        compress the whole FITS file, but it also means that the original
        floating point value pixel values are not exactly preserved.  When done
        properly, this integer scaling technique will only discard the
        insignificant noise while still preserving all the real information in
        the image.  The amount of precision that is retained in the pixel
        values is controlled by the ``quantize_level`` parameter.  Larger
        values will result in compressed images whose pixels more closely match
        the floating point pixel values, but at the same time the amount of
        compression that is achieved will be reduced.  Users should experiment
        with different values for this parameter to determine the optimal value
        that preserves all the useful information in the image, without
        needlessly preserving all the 'noise' which will hurt the compression
        efficiency.

        The default value for the ``quantize_level`` scale factor is 16, which
        means that scaled integer pixel values will be quantized such that the
        difference between adjacent integer values will be 1/16th of the noise
        level in the image background.  An optimized algorithm is used to
        accurately estimate the noise in the image.  As an example, if the RMS
        noise in the background pixels of an image = 32.0, then the spacing
        between adjacent scaled integer pixel values will equal 2.0 by default.
        Note that the RMS noise is independently calculated for each tile of
        the image, so the resulting integer scaling factor may fluctuate
        slightly for each tile.  In some cases, it may be desirable to specify
        the exact quantization level to be used, instead of specifying it
        relative to the calculated noise value.  This may be done by specifying
        the negative of desired quantization level for the value of
        ``quantize_level``.  In the previous example, one could specify
        ``quantize_level = -2.0`` so that the quantized integer levels differ
        by 2.0.  Larger negative values for ``quantize_level`` means that the
        levels are more coarsely-spaced, and will produce higher compression
        factors.

        The quantization algorithm can also apply one of two random dithering
        methods in order to reduce bias in the measured intensity of background
        regions.  The default method, specified with the constant
        ``SUBTRACTIVE_DITHER_1`` adds dithering to the zero-point of the
        quantization array itself rather than adding noise to the actual image.
        The random noise is added on a pixel-by-pixel basis, so in order
        restore each pixel from its integer value to its floating point value
        it is necessary to replay the same sequence of random numbers for each
        pixel (see below).  The other method, ``SUBTRACTIVE_DITHER_2``, is
        exactly like the first except that before dithering any pixel with a
        floating point value of ``0.0`` is replaced with the special integer
        value ``-2147483647``.  When the image is uncompressed, pixels with
        this value are restored back to ``0.0`` exactly.  Finally, a value of
        ``NO_DITHER`` disables dithering entirely.

        As mentioned above, when using the subtractive dithering algorithm it
        is necessary to be able to generate a (pseudo-)random sequence of noise
        for each pixel, and replay that same sequence upon decompressing.  To
        facilitate this, a random seed between 1 and 10000 (inclusive) is used
        to seed a random number generator, and that seed is stored in the
        ``ZDITHER0`` keyword in the header of the compressed HDU.  In order to
        use that seed to generate the same sequence of random numbers the same
        random number generator must be used at compression and decompression
        time; for that reason the tiled image convention provides an
        implementation of a very simple pseudo-random number generator.  The
        seed itself can be provided in one of three ways, controllable by the
        ``dither_seed`` argument:  It may be specified manually, or it may be
        generated arbitrarily based on the system's clock
        (``DITHER_SEED_CLOCK``) or based on a checksum of the pixels in the
        image's first tile (``DITHER_SEED_CHECKSUM``).  The clock-based method
        is the default, and is sufficient to ensure that the value is
        reasonably "arbitrary" and that the same seed is unlikely to be
        generated sequentially.  The checksum method, on the other hand,
        ensures that the same seed is used every time for a specific image.
        This is particularly useful for software testing as it ensures that the
        same image will always use the same seed.
        

## CompImageHDU.__init__#if:data is DELAYED/call:super().__init__ {lead}
Reading the HDU from a file

## CompImageHDU.__init__#if:data is DELAYED/else/call:super().__init__ {lead}
Create at least a skeleton HDU that matches the input
header and data (if any were input)

## CompImageHDU.__init__#if:data is DELAYED/else/assign:self.data {lead}
Store the input image data

## CompImageHDU.__init__#if:data is DELAYED/else/call:self._update_header_data {lead}
Update the table header (_header) to the compressed
image format and to match the input data (if any);
Create the image header (_image_header) from the input
image header (if any) and ensure it matches the input
data; Create the initially empty table data array to
hold the compressed data.

## CompImageHDU._do_not_scale_image_data {lead}
TODO: A lot of this should be passed on to an internal image HDU o
something like that, see ticket #88

## CompImageHDU.__init__#if:do_not_scale_image_data {lead}
store any scale factors from the table header

## CompImageHDU._remove_unnecessary_default_extnames {doc}
Remove default EXTNAME values if they are unnecessary.

        Some data files (eg from CFHT) can have the default EXTNAME and
        an explicit value.  This method removes the default if a more
        specific header exists. It also removes any duplicate default
        values.
        

## CompImageHDU._remove_unnecessary_default_extnames#if:"EXTNAME" in header/assign:n_extname {lead}
Only continue if there is more than one found

## CompImageHDU._remove_unnecessary_default_extnames#if:"EXTNAME" in header/if:n_extname > 1/if:len(extnames_to_remove) == n_extname/call:extnames_to_remove.pop {lead}
Keep the first (they are all the same)

## CompImageHDU._remove_unnecessary_default_extnames#if:"EXTNAME" in header/if:n_extname > 1/for:index in reversed(sorted(extnames_to_remove)) {lead}
Remove them all in reverse order to keep the index unchanged.

## CompImageHDU.name~1#return {lead}
Convert the value to a string to be flexible in some pathological
cases (see ticket #96)
Similar to base class but uses .header rather than ._header

## CompImageHDU.name~2#if:not isinstance(value, str) {lead}
This is a copy of the base class but using .header instead
of ._header to ensure that the name stays in sync.

## CompImageHDU._update_header_data {doc}

        Update the table header (`_header`) to the compressed
        image format and to match the input data (if any).  Create
        the image header (`_image_header`) from the input image
        header (if any) and ensure it matches the input
        data. Create the initially-empty table data array to hold
        the compressed data.

        This method is mainly called internally, but a user may wish to
        call this method after assigning new data to the `CompImageHDU`
        object that is of a different type.

        Parameters
        ----------
        image_header : `~astropy.io.fits.Header`
            header to be associated with the image

        name : str, optional
            the ``EXTNAME`` value; if this value is `None`, then the name from
            the input image header will be used; if there is no name in the
            input image header then the default name 'COMPRESSED_IMAGE' is used

        compression_type : str, optional
            compression algorithm 'RICE_1', 'PLIO_1', 'GZIP_1', 'GZIP_2',
            'HCOMPRESS_1', 'NOCOMPRESS'; if this value is `None`, use value
            already in the header; if no value already in the header, use
            'RICE_1'

        tile_shape : tuple of int, optional
            compression tile shape (in C order); if this value is `None`, use
            value already in the header; if no value already in the header,
            treat each row of image as a tile

        hcomp_scale : float, optional
            HCOMPRESS scale parameter; if this value is `None`, use the value
            already in the header; if no value already in the header, use 1

        hcomp_smooth : float, optional
            HCOMPRESS smooth parameter; if this value is `None`, use the value
            already in the header; if no value already in the header, use 0

        quantize_level : float, optional
            floating point quantization level; if this value is `None`, use the
            value already in the header; if no value already in header, use 16

        quantize_method : int, optional
            floating point quantization dithering method; can be either
            NO_DITHER (-1), SUBTRACTIVE_DITHER_1 (1; default), or
            SUBTRACTIVE_DITHER_2 (2)

        dither_seed : int, optional
            random seed to use for dithering; can be either an integer in the
            range 1 to 1000 (inclusive), DITHER_SEED_CLOCK (0; default), or
            DITHER_SEED_CHECKSUM (-1)
        

## CompImageHDU._update_header_data#call:self._remove_unnecessary_default_extnames {lead}
Clean up EXTNAME duplicates

## CompImageHDU._update_header_data#if:self._has_data {lead}
Determine based on the size of the input data whether to use the Q
column format to store compressed data or the P format.
The Q format is used only if the uncompressed data is larger than
4 GB.  This is not a perfect heuristic, as one can contrive an input
array which, when compressed, the entire binary table representing
the compressed data is larger than 4GB.  That said, this is the same
heuristic used by CFITSIO, so this should give consistent results.
And the cases where this heuristic is insufficient are extreme and
almost entirely contrived corner cases, so it will do for now

## CompImageHDU._update_header_data#if:not name and "EXTNAME" not in self._header {lead}
Update the extension name in the table header

## CompImageHDU._update_header_data#if:not name and "EXTNAME" not in self._header/call:self._header.set {lead}
Do not sync this with the image header since the default
name is specific to the table header.

## CompImageHDU._update_header_data#if:not name and "EXTNAME" not in self._header/elif:name/assign:self.name {lead}
Force the name into table and image headers.

## CompImageHDU._update_header_data#if:compression_type {lead}
Set the compression type in the table header.

## CompImageHDU._update_header_data#if:image_header~1 {lead}
If the input image header had BSCALE/BZERO cards, then insert
them in the table header.

## CompImageHDU._update_header_data#call:self._header.set~1 {lead}
Set the label for the first column in the table

## CompImageHDU._update_header_data#if:compression_type == "PLIO_1" {lead}
Set the data format for the first column.  It is dependent
on the requested compression type.

## CompImageHDU._update_header_data#assign:col1 {lead}
Create the first column for the table.  This column holds the
compressed data.

## CompImageHDU._update_header_data#assign:zbitpix {lead}
Create the additional columns required for floating point
data and calculate the width of the output table.

## CompImageHDU._update_header_data#if:zbitpix < 0 and quantize_level != 0.0/assign:ncols {lead}
floating point image has 'COMPRESSED_DATA',
'UNCOMPRESSED_DATA', 'ZSCALE', and 'ZZERO' columns (unless using
lossless compression, per CFITSIO)

## CompImageHDU._update_header_data#if:zbitpix < 0 and quantize_level != 0.0/assign:ttype2 {lead}
CFITSIO 3.28 and up automatically use the GZIP_COMPRESSED_DATA
store floating point data that couldn't be quantized, instead
of the UNCOMPRESSED_DATA column.  There's no way to control
this behavior so the only way to determine which behavior will
be employed is via the CFITSIO version

## CompImageHDU._update_header_data#if:zbitpix < 0 and quantize_level != 0.0/assign:tform2 {lead}
The required format for the GZIP_COMPRESSED_DATA is actually
missing from the standard docs, but CFITSIO suggests it
should be 1PB, which is logical.

## CompImageHDU._update_header_data#if:zbitpix < 0 and quantize_level != 0.0/call:self._header.set~1 {lead}
Set up the second column for the table that will hold any
uncompressable data.

## CompImageHDU._update_header_data#if:zbitpix < 0 and quantize_level != 0.0/call:self._header.set~3 {lead}
Set up the third column for the table that will hold
the scale values for quantized data.

## CompImageHDU._update_header_data#if:zbitpix < 0 and quantize_level != 0.0/call:self._header.set~5 {lead}
Set up the fourth column for the table that will hold
the zero values for the quantized data.

## CompImageHDU._update_header_data#if:zbitpix < 0 and quantize_level != 0.0/assign:cols {lead}
Create the ColDefs object for the table

## CompImageHDU._update_header_data#if:zbitpix < 0 and quantize_level != 0.0/else/assign:ncols {lead}
default table has just one 'COMPRESSED_DATA' column

## CompImageHDU._update_header_data#if:zbitpix < 0 and quantize_level != 0.0/else/assign:to_remove {lead}
remove any header cards for the additional columns that
may be left over from the previous data

## CompImageHDU._update_header_data#if:zbitpix < 0 and quantize_level != 0.0/else/assign:cols {lead}
Create the ColDefs object for the table

## CompImageHDU._update_header_data#call:self._header.set~3 {lead}
Update the table header with the width of the table, the
number of fields in the table, the indicator for a compressed
image HDU, the data type of the image data and the number of
dimensions in the image data array.

## CompImageHDU._update_header_data#for:idx in itertools.count(1)~1 {lead}
Strip the table header of all the ZNAZISn and ZTILEn keywords
that may be left over from the previous data

## CompImageHDU._update_header_data#assign:naxis {lead}
Verify that any input tile size parameter is the appropriate
size to match the HDU's data.

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1" {lead}
Set default tile dimensions for HCOMPRESS_1

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/if:self._image_header["NAXIS1"] < 4 or self._image_header["NAXIS2"] < 4/elif:tile_shape/if:tile_shape[-1] < 4 or tile_shape[-2] < 4/raise:ValueError {lead}
user specified tile size is too small

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/if:tile_shape and (tile_shape[-1] == 0 and tile_shape[-2] == 0)/assign:tile_shape[-1] {lead}
compress the whole image as a single tile

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/if:tile_shape and (tile_shape[-1] == 0 and tile_shape[-2] == 0)/for:i in range(2, naxis)/assign:tile_shape[i] {lead}
set all higher tile dimensions = 1

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/if:tile_shape and (tile_shape[-1] == 0 and tile_shape[-2] == 0)/for:i in range(2, naxis) {post}
The Hcompress algorithm is inherently 2D in nature, so the
row by row tiling that is used for other compression
algorithms is not appropriate.  If the image has less than 30
rows, then the entire image will be compressed as a single
tile.  Otherwise the tiles will consist of 16 rows of the
image.  This keeps the tiles to a reasonable size, and it
also includes enough rows to allow good compression
efficiency.  It the last tile of the image happens to contain
less than 4 rows, then find another tile size with between 14
and 30 rows (preferably even), so that the last tile has at
least 4 rows.

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/if:tile_shape and (tile_shape[-1] == 0 and tile_shape[-2] == 0)/elif:not tile_shape/assign:tile_shape {lead}
1st tile dimension is the row length of the image

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/if:tile_shape and (tile_shape[-1] == 0 and tile_shape[-2] == 0)/elif:not tile_shape/if:self._image_header["NAXIS2"] <= 30/else/assign:naxis2 {lead}
look for another good tile dimension

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/if:tile_shape and (tile_shape[-1] == 0 and tile_shape[-2] == 0)/elif:not tile_shape/for:i in range(2, naxis)/call:tile_shape.insert {lead}
set all higher tile dimensions = 1

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/assign:remain~1 {lead}
check if requested tile size causes the last tile to have
less than 4 pixels

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/assign:remain~1 {trail}
1st dimen

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/if:remain > 0 and remain < 4~1/assign:tile_shape[-1] {trail}
try increasing tile size by 1

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/assign:remain~2 {trail}
2nd dimen

## CompImageHDU._update_header_data#if:compression_type == "HCOMPRESS_1"/if:remain > 0 and remain < 4~2/assign:tile_shape[-2] {trail}
try increasing tile size by 1

## CompImageHDU._update_header_data#assign:last_znaxis {lead}
Set up locations for writing the next cards in the header.

## CompImageHDU._update_header_data#assign:nrows {lead}
Calculate the number of rows in the output table and
write the ZNAXISn and ZTILEn cards to the table header.

## CompImageHDU._update_header_data#for:idx, axis in enumerate(self._axes)/if:tile_shape and len(tile_shape) >= idx + 1/else/if:ztile not in self._header/if:not idx {lead}
Default tile size

## CompImageHDU._update_header_data#call:self._header.set~8 {lead}
Set the NAXIS2 header card in the table hdu to the number of
rows in the table.

## CompImageHDU._update_header_data#for:idx in itertools.count(1)~2 {lead~1}
Set the compression parameters in the table header.

## CompImageHDU._update_header_data#for:idx in itertools.count(1)~2 {lead~2}
First, setup the values to be used for the compression parameters
in case none were passed in.  This will be either the value
already in the table header for that parameter or the default
value.

## CompImageHDU._update_header_data#for:idx in itertools.count(1)~3 {lead}
Next, strip the table header of all the ZNAMEn and ZVALn keywords
that may be left over from the previous data

## CompImageHDU._update_header_data#assign:after_keyword {lead}
Finally, put the appropriate keywords back based on the
compression type.

## CompImageHDU._update_header_data#if:self._image_header["BITPIX"] < 0 {trail}
floating point image

## CompImageHDU._update_header_data#if:self._image_header["BITPIX"] < 0/if:quantize_method {lead}
Add the dither method and seed

## CompImageHDU._update_header_data#if:self._image_header["BITPIX"] < 0/if:quantize_method/else/assign:quantize_method {lead}
If the ZQUANTIZ keyword is missing the default is to assume
no dithering, rather than whatever DEFAULT_QUANTIZE_METHOD
is set to

## CompImageHDU._update_header_data#if:self._image_header["BITPIX"] < 0/if:quantize_method == NO_DITHER/if:"ZDITHER0" in self._header/del:self._header["ZDITHER0"] {lead}
If dithering isn't being used then there's no reason to
keep the ZDITHER0 keyword

## CompImageHDU._update_header_data#if:image_header~2/if:"SIMPLE" in image_header {lead}
Move SIMPLE card from the image header to the
table header as ZSIMPLE card.

## CompImageHDU._update_header_data#if:image_header~2/if:"EXTEND" in image_header {lead}
Move EXTEND card from the image header to the
table header as ZEXTEND card.

## CompImageHDU._update_header_data#if:image_header~2/if:"BLOCKED" in image_header {lead}
Move BLOCKED card from the image header to the
table header as ZBLOCKED card.

## CompImageHDU._update_header_data#if:image_header~2/if:"XTENSION" in image_header {lead~1}
Move XTENSION card from the image header to the
table header as ZTENSION card.

## CompImageHDU._update_header_data#if:image_header~2/if:"XTENSION" in image_header {lead~2}
Since we only handle compressed IMAGEs, ZTENSION should
always be IMAGE, even if the caller has passed in a header
for some other type of extension.

## CompImageHDU._update_header_data#if:image_header~2/if:"PCOUNT" in image_header {lead}
Move PCOUNT and GCOUNT cards from image header to the table
header as ZPCOUNT and ZGCOUNT cards.

## CompImageHDU._update_header_data#if:image_header~2/if:"CHECKSUM" in image_header {lead}
Move CHECKSUM and DATASUM cards from the image header to the
table header as XHECKSUM and XDATASUM cards.

## CompImageHDU._update_header_data#if:image_header~2/if:"DATASUM" in image_header {post}
Move XTENSION card from the image header to the
table header as ZTENSION card.

## CompImageHDU._update_header_data#if:image_header~2/else/if:"XTENSION" in self._image_header {lead}
Since we only handle compressed IMAGEs, ZTENSION should
always be IMAGE, even if the caller has passed in a header
for some other type of extension.

## CompImageHDU._update_header_data#if:image_header~2/else/if:"PCOUNT" in self._image_header {lead}
Move PCOUNT and GCOUNT cards from image header to the table
header as ZPCOUNT and ZGCOUNT cards.

## CompImageHDU._update_header_data#if:"ZHECKSUM" in self._header {lead}
When we have an image checksum we need to ensure that the same
number of blank cards exist in the table header as there were in
the image header.  This allows those blank cards to be carried
over to the image header when the hdu is uncompressed.

## CompImageHDU._scale_data#if:self._orig_bzero != 0 or self._orig_bscale != 1/if:self._orig_bzero != 0/call:np.add {lead}
We have to explicitly cast self._bzero to prevent numpy from
raising an error when doing self.data += self._bzero, and we
do this instead of self.data = self.data + self._bzero to
avoid doubling memory usage.

## CompImageHDU.data~1 {doc}

        The decompressed data array.

        Note that accessing this will cause all the tiles to be loaded,
        decompressed, and combined into a single data array. If you do
        not need to access the whole array, consider instead using the
        :attr:`~astropy.io.fits.CompImageHDU.section` property.
        

## CompImageHDU.data~1#assign:data {lead}
Since .section has general code to load any arbitrary part of the
data, we can just use this - and the @lazyproperty on the current
property will ensure that we do this only once.

## CompImageHDU.data~1#call:self._update_header_scale_info {lead}
Right out of _ImageBaseHDU.data

## CompImageHDU.compressed_data~1#assign:compressed_data {lead}
First we will get the table data (the compressed
data) from the file, if there is any.

## CompImageHDU.compressed_data~1#if:isinstance(compressed_data, np.rec.recarray)/del:self.__dict__["data"] {lead}
Make sure not to use 'del self.data' so we don't accidentally
go through the self.data.fdel and close the mmap underlying
the compressed_data array

## CompImageHDU.compressed_data~1#if:isinstance(compressed_data, np.rec.recarray)/else/call:self._update_compressed_data {lead}
This will actually set self.compressed_data with the
pre-allocated space for the compression data; this is something I
might do away with in the future

## CompImageHDU.compressed_data~2#if:"compressed_data" in self.__dict__ {lead}
Deleting the compressed_data attribute has to be handled
with a little care to prevent a reference leak
First delete the ._coldefs attributes under it to break a possible
reference cycle

## CompImageHDU.compressed_data~2#if:"compressed_data" in self.__dict__/del:self.__dict__["compressed_data"] {lead}
Now go ahead and delete from self.__dict__; normally
lazyproperty.__delete__ does this for us, but we can prempt it to
do some additional cleanup

## CompImageHDU.compressed_data~2#if:"compressed_data" in self.__dict__/call:gc.collect {lead}
If this file was mmap'd, numpy.memmap will hold open a file
handle until the underlying mmap object is garbage-collected;
since this reference leak can sometimes hang around longer than
welcome go ahead and force a garbage collection

## CompImageHDU.shape {doc}

        Shape of the image array--should be equivalent to ``self.data.shape``.
        

## CompImageHDU.shape#return {lead}
Determine from the values read from the header

## CompImageHDU.header#if:hasattr(self, "_image_header") {lead}
The header attribute is the header for the image data.  It
is not actually stored in the object dictionary.  Instead,
the _image_header is stored.  If the _image_header attribute
has already been defined we just return it.  If not, we must
create it from the table header (the _header attribute).

## CompImageHDU.header#call:self._remove_unnecessary_default_extnames {lead}
Clean up any possible doubled EXTNAME keywords that use
the default. Do this on the original header to ensure
duplicates are removed cleanly.

## CompImageHDU.header#assign:image_header {lead}
Start with a copy of the table header.

## CompImageHDU.header#for:keyword in set(image_header) {lead}
Delete cards that are related to the table.  And move
the values of those cards that relate to the image from
their corresponding table cards.  These include
ZBITPIX -> BITPIX, ZNAXIS -> NAXIS, and ZNAXISn -> NAXISn.
(Note: Used set here instead of list in case there are any duplicate
keywords, which there may be in some pathological cases:
https://github.com/astropy/astropy/issues/2750

## CompImageHDU.header#assign:naxis {lead}
Delete any other spurious NAXISn keywords:

## CompImageHDU.header#if:"ZPCOUNT" in self._header {lead}
Although PCOUNT and GCOUNT are considered mandatory for IMAGE HDUs,
ZPCOUNT and ZGCOUNT are optional, probably because for IMAGE HDUs
their values are always 0 and 1 respectively

## CompImageHDU.header#if:"ZHECKSUM" in self._header {lead}
Move the ZHECKSUM and ZDATASUM cards to the image header
as CHECKSUM and DATASUM

## CompImageHDU.header#if:"EXTNAME" in image_header and image_header["EXTNAME"] == self._default_name {lead}
Remove the EXTNAME card if the value in the table header
is the default value of COMPRESSED_IMAGE.

## CompImageHDU.header#if:"SIMPLE" in image_header {lead}
Remove the PCOUNT GCOUNT cards if the uncompressed header is
from a primary HDU

## CompImageHDU.header#assign:table_blanks {lead}
Look to see if there are any blank cards in the table
header.  If there are, there should be the same number
of blank cards in the image header.  Add blank cards to
the image header to make it so.

## CompImageHDU.header#assign:self._image_header {lead}
Create the CompImageHeader that syncs with the table header, and save
it off to self._image_header so it can be referenced later
unambiguously

## CompImageHDU._summary {doc}

        Summarize the HDU: name, dimensions, and formats.
        

## CompImageHDU._summary#if:self._data_loaded {lead}
if data is touched, use data info.

## CompImageHDU._summary#if:self._data_loaded/if:self.data is None/else/assign:_shape~1 {lead}
the shape will be in the order of NAXIS's which is the
reverse of the numarray shape

## CompImageHDU._summary#if:self._data_loaded/else {lead}
if data is not touched yet, use header info.

## CompImageHDU._update_compressed_data {doc}

        Compress the image data so that it may be written to a file.
        

## CompImageHDU._update_compressed_data#assign:image_bitpix {lead}
Check to see that the image_header matches the image data

## CompImageHDU._update_compressed_data#assign:old_data {lead}
TODO: This is copied right out of _ImageBaseHDU._writedata_internal;
it would be cool if we could use an internal ImageHDU and use that to
write to a buffer for compression or something. See ticket #88
deal with unsigned integer 16, 32 and 64 data

## CompImageHDU._update_compressed_data#if:_is_pseudo_integer(self.data.dtype)/assign:self.data {lead}
Convert the unsigned array to signed

## CompImageHDU._update_compressed_data#try/del:self.compressed_data {lead}
First delete the original compressed data, if it exists

## CompImageHDU._update_compressed_data#try/assign:heapsize, self.compressed_data {lead}
Compress the data.
compress_hdu returns the size of the heap for the written
compressed image table

## CompImageHDU._update_compressed_data#assign:dtype {lead}
CFITSIO will write the compressed data in big-endian order

## CompImageHDU.scale {doc}

        Scale image data by using ``BSCALE`` and ``BZERO``.

        Calling this method will scale ``self.data`` and update the keywords of
        ``BSCALE`` and ``BZERO`` in ``self._header`` and ``self._image_header``.
        This method should only be used right before writing to the output
        file, as the data will be scaled and is therefore not very usable after
        the call.

        Parameters
        ----------
        type : str, optional
            destination data type, use a string representing a numpy dtype
            name, (e.g. ``'uint8'``, ``'int16'``, ``'float32'`` etc.).  If is
            `None`, use the current data type.

        option : str, optional
            how to scale the data: if ``"old"``, use the original ``BSCALE``
            and ``BZERO`` values when the data was read/created. If
            ``"minmax"``, use the minimum and maximum of the data to scale.
            The option will be overwritten by any user-specified bscale/bzero
            values.

        bscale, bzero : int, optional
            user specified ``BSCALE`` and ``BZERO`` values.
        

## CompImageHDU.scale#if:type is None {lead}
Determine the destination (numpy) data type

## CompImageHDU.scale#if:bscale != 1 or bzero != 0 {lead}
Determine how to scale the data
bscale and bzero takes priority

## CompImageHDU.scale#if:bscale != 1 or bzero != 0/else/if:option == "old"/elif:option == "minmax"/if:isinstance(_type, np.floating)/else/if:_type == np.uint8 {trail}
uint8 case

## CompImageHDU.scale#if:bscale != 1 or bzero != 0/else/if:option == "old"/elif:option == "minmax"/if:isinstance(_type, np.floating)/else/if:_type == np.uint8/else/assign:_scale {lead}
throw away -2^N

## CompImageHDU.scale#if:_zero != 0 {lead}
Do the scaling

## CompImageHDU.scale#if:_zero != 0/call:np.subtract {lead}
We have to explicitly cast self._bzero to prevent numpy from
raising an error when doing self.data -= _zero, and we
do this instead of self.data = self.data - _zero to
avoid doubling memory usage.

## CompImageHDU.scale#if:_zero != 0/else/for:header in (self.header, self._header) {lead}
Delete from both headers

## CompImageHDU.scale#if:self.data.dtype.type != _type/assign:self.data/arg:np.around(self.data)/arg:self.data {trail}
0.7.7.1

## CompImageHDU.scale#assign:self._bitpix {lead}
Update the BITPIX Card to match the data

## CompImageHDU.scale#assign:self.header["BITPIX"] {lead}
Update BITPIX for the image header specifically
TODO: Make this more clear by using self._image_header, but only once
this has been fixed so that the _image_header attribute is guaranteed
to be valid

## CompImageHDU.scale#call:self._update_header_data {lead}
Update the table header to match the scaled data

## CompImageHDU.scale#assign:self._orig_bitpix {lead}
Since the image has been manually scaled, the current
bitpix/bzero/bscale now serve as the 'original' scaling of the image,
as though the original image has been completely replaced

## CompImageHDU._prewriteto#if:self._has_data/call:self._update_pseudo_int_scale_keywords {lead}
Use methods in the superclass to update the header with
scale/checksum keywords based on the data type of the image data

## CompImageHDU._prewriteto#if:self._has_data/assign:image_hdu {lead}
Shove the image header and data into a new ImageHDU and use that
to compute the image checksum

## CompImageHDU._prewriteto#if:self._has_data/if:"CHECKSUM" in image_hdu.header/call:self._image_header.set {lead}
This will also pass through to the ZHECKSUM keyword and
ZDATASUM keyword

## CompImageHDU._imagedata {lead}
Store a temporary backup of self.data in a different attribute;
see below

## CompImageHDU._prewriteto#if:self._has_data/assign:self.__dict__["data"] {lead}
Now we need to perform an ugly hack to set the compressed data as
the .data attribute on the HDU so that the call to _writedata
handles it properly

## CompImageHDU._writeheader {doc}

        Bypasses `BinTableHDU._writeheader()` which updates the header with
        metadata about the data that is meaningless here; another reason
        why this class maybe shouldn't inherit directly from BinTableHDU...
        

## CompImageHDU._writedata {doc}

        Wrap the basic ``_writedata`` method to restore the ``.data``
        attribute to the uncompressed image data in the case of an exception.
        

## CompImageHDU._writedata#try/finally/if:hasattr(self, "_imagedata") {lead}
Restore the .data attribute to its rightful value (if any)

## CompImageHDU._close#if:closed and self._data_loaded and _get_array_mmap(self.compressed_data) is not None {lead}
Also make sure to close access to the compressed data mmaps

## CompImageHDU._dtype_for_bitpix {lead}
TODO: This was copied right out of _ImageBaseHDU; get rid of it once we
find a way to rewrite this class as either a subclass or wrapper for an
ImageHDU

## CompImageHDU._dtype_for_bitpix {doc}

        Determine the dtype that the data should be converted to depending on
        the BITPIX value in the header, and possibly on the BSCALE value as
        well.  Returns None if there should not be any change.
        

## CompImageHDU._dtype_for_bitpix#if:self._uint and self._orig_bscale == 1 {lead}
Handle possible conversion to uints if enabled

## CompImageHDU._dtype_for_bitpix#if:bitpix > 16 {trail}
scale integers to Float64

## CompImageHDU._dtype_for_bitpix#if:bitpix > 16/elif:bitpix > 0 {trail}
scale integers to Float32

## CompImageHDU._update_header_scale_info#if:not self._do_not_scale_image_data and not ( self._orig_bzero == 0 and self._orig_bscale == 1 )/for:keyword in ["BSCALE", "BZERO"]/for:header in (self.header, self._header) {lead}
Make sure to delete from both the image header and the table
header; later this will be streamlined

## CompImageHDU._update_header_scale_info#if:not self._do_not_scale_image_data and not ( self._orig_bzero == 0 and self._orig_bscale == 1 )/for:keyword in ["BSCALE", "BZERO"]/for:header in (self.header, self._header)/with:suppress(KeyError)/call:header.append {lead}
Since _update_header_scale_info can, currently, be
called *after* _prewriteto(), replace these with
blank cards so the header size doesn't change

## CompImageHDU._generate_dither_seed#if:seed == DITHER_SEED_CHECKSUM/assign:tile_dims {lead}
Determine the tile dimensions from the ZTILEn keywords

## CompImageHDU._generate_dither_seed#if:seed == DITHER_SEED_CHECKSUM/assign:first_tile {lead}
Get the first tile by using the tile dimensions as the end
indices of slices (starting from 0)

## CompImageHDU._generate_dither_seed#if:seed == DITHER_SEED_CHECKSUM/assign:csum {lead}
The checksum algorithm used is literally just the sum of the bytes
of the tile data (not its actual floating point values).  Integer
overflow is irrelevant.

## CompImageHDU._generate_dither_seed#if:seed == DITHER_SEED_CHECKSUM/return {lead}
Since CFITSIO uses an unsigned long (which may be different on
different platforms) go ahead and truncate the sum to its
unsigned long value and take the result modulo 10000

## CompImageHDU._generate_dither_seed#if:seed == DITHER_SEED_CHECKSUM/elif:seed == DITHER_SEED_CLOCK/return {lead}
This isn't exactly the same algorithm as CFITSIO, but that's okay
since the result is meant to be arbitrary. The primary difference
is that CFITSIO incorporates the HDU number into the result in
the hopes of heading off the possibility of the same seed being
generated for two HDUs at the same time.  Here instead we just
add in the HDU object's id

## CompImageHDU.section {doc}

        Efficiently access a section of the image array

        This property can be used to access a section of the data without
        loading and decompressing the entire array into memory.

        The :class:`~astropy.io.fits.CompImageSection` object returned by this
        attribute is not meant to be used directly by itself. Rather, slices of
        the section return the appropriate slice of the data, and loads *only*
        that section into memory. Any valid basic Numpy index can be used to
        slice :class:`~astropy.io.fits.CompImageSection`.

        Note that accessing data using :attr:`CompImageHDU.section` will always
        load tiles one at a time from disk, and therefore when accessing a large
        fraction of the data (or slicing it in a way that would cause most tiles
        to be loaded) you may obtain better performance by using
        :attr:`CompImageHDU.data`.
        

## CompImageHDU.tile_shape {doc}

        The tile shape used for the tiled compression.

        This shape is given in Numpy/C order
        

## CompImageHDU.compression_type {doc}

        The name of the compression algorithm.
        

## CompImageSection {doc}

    Class enabling subsets of CompImageHDU data to be loaded lazily via slicing.

    Slices of this object load the corresponding section of an image array from
    the underlying FITS file, and applies any BSCALE/BZERO factors.

    Section slices cannot be assigned to, and modifications to a section are
    not saved back to the underlying file.

    See the :ref:`astropy:data-sections` section of the Astropy documentation
    for more details.
    

## CompImageSection.__getitem__#if:index is Ellipsis {lead}
Shortcut if the whole data is requested (this is used by the
data property, so we optimize it as it is frequently used)

## CompImageSection.__getitem__#assign:first_tile_index {lead}
Determine for each dimension the first and last tile to extract

## CompImageSection.__getitem__#for:dim, idx in enumerate(index)/if:isinstance(idx, slice)/assign:last_tile_index {lead}
Because slices such as slice(5, 0, 1) can exist (which
would be empty) we need to make sure last_tile_index is
always larger than first_tile_index
