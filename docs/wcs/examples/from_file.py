
import numpy as np
from astropy import wcs
from astropy.io import fits
import sys

def load_wcs_from_file(filename):
    hdulist = fits.open(filename)

    w = wcs.WCS(hdulist[0].header)

    print(w.wcs.name)

    w.wcs.print_contents()

    pixcrd = np.array([[0, 0], [24, 38], [45, 98]], np.float_)

    world = w.wcs_pix2world(pixcrd, 1)
    print(world)

    pixcrd2 = w.wcs_world2pix(world, 1)
    print(pixcrd2)

    assert np.max(np.abs(pixcrd - pixcrd2)) < 1e-6


if __name__ == '__main__':
    load_wcs_from_file(sys.argv[-1])
