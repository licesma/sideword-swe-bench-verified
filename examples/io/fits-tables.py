

from astropy.io import fits
from astropy.table import Table
from astropy.utils.data import get_pkg_data_filename


event_filename = get_pkg_data_filename('tutorials/FITS-tables/chandra_events.fits')


fits.info(event_filename)


events = Table.read(event_filename, hdu=1)


print(events.columns)


print(events['energy'].unit)


print(events['energy'])
