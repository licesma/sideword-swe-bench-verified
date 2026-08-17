# -*- coding: utf-8 -*-

from astropy.io import fits


from astropy.utils.data import get_pkg_data_filename

fits_file = get_pkg_data_filename('tutorials/FITS-Header/input_file.fits')


fits.info(fits_file)


print("Before modifications:")
print()
print("Extension 0:")
print(repr(fits.getheader(fits_file, 0)))
print()
print("Extension 1:")
print(repr(fits.getheader(fits_file, 1)))


fits.setval(fits_file, 'OBJECT', value='M31')


fits.setval(fits_file, 'OBJECT', value='M31', ext=1)


fits.setval(fits_file, 'ANEWKEY', value='some value')


with fits.open(fits_file, 'update') as f:
    for hdu in f:
        hdu.header['OBJECT'] = 'CAT'

print("After modifications:")
print()
print("Extension 0:")
print(repr(fits.getheader(fits_file, 0)))
print()
print("Extension 1:")
print(repr(fits.getheader(fits_file, 1)))
