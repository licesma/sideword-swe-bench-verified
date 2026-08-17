# -*- coding: utf-8 -*-


from astropy.utils.data import get_pkg_data_filename
from astropy.table import Table
from astropy.io import fits


event_filename = get_pkg_data_filename('tutorials/FITS-tables/chandra_events.fits')


fits.info(event_filename)


events = Table.read(event_filename, hdu=1)


print(events.columns)


print(events['energy'].unit)


print(events['energy'])
