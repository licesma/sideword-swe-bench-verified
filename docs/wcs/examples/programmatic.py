
import numpy as np
from astropy import wcs
from astropy.io import fits

w = wcs.WCS(naxis=2)

w.wcs.crpix = [-234.75, 8.3393]
w.wcs.cdelt = np.array([-0.066667, 0.066667])
w.wcs.crval = [0, -90]
w.wcs.ctype = ["RA---AIR", "DEC--AIR"]
w.wcs.set_pv([(2, 1, 45.0)])

pixcrd = np.array([[0, 0], [24, 38], [45, 98]], np.float_)

world = w.wcs_pix2world(pixcrd, 1)
print(world)

pixcrd2 = w.wcs_world2pix(world, 1)
print(pixcrd2)

assert np.max(np.abs(pixcrd - pixcrd2)) < 1e-6

header = w.to_header()

hdu = fits.PrimaryHDU(header=header)
