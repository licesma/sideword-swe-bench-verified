
import argparse
import astropy.io.fits as fits
from astropy import log


def fitsinfo(filename):

    try:
        fits.info(filename)
    except OSError as e:
        log.error(str(e))
    return


def main(args=None):
    parser = argparse.ArgumentParser(
        description=('Print a summary of the HDUs in a FITS file(s).'))
    parser.add_argument('filename', nargs='+',
                        help='Path to one or more FITS files. '
                             'Wildcards are supported.')
    args = parser.parse_args(args)

    for idx, filename in enumerate(args.filename):
        if idx > 0:
            print()
        fitsinfo(filename)
