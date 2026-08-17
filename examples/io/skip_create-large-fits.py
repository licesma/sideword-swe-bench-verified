# -*- coding: utf-8 -*-


import os
import numpy
from astropy.io import fits
data = numpy.zeros((40000, 40000), dtype=numpy.float64)
hdu = fits.PrimaryHDU(data=data)


hdu.writeto('large.fits')


data = numpy.zeros((100, 100), dtype=numpy.float64)
hdu = fits.PrimaryHDU(data=data)
header = hdu.header
while len(header) < (36 * 4 - 1):
    header.append()


header['NAXIS1'] = 40000
header['NAXIS2'] = 40000
header.tofile('large.fits')


with open('large.fits', 'rb+') as fobj:
    fobj.seek(len(header.tostring()) + (40000 * 40000 * 8) - 1)
    fobj.write(b'\0')


shape = tuple(header['NAXIS{0}'.format(ii)] for ii in range(1, header['NAXIS']+1))
with open('large.fits', 'rb+') as fobj:
    fobj.seek(len(header.tostring()) + (np.product(shape) * np.abs(header['BITPIX']//8)) - 1)
    fobj.write(b'\0')



os.remove('large.fits')
