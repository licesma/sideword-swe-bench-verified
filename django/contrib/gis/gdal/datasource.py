from ctypes import byref

from django.contrib.gis.gdal.base import GDALBase
from django.contrib.gis.gdal.driver import Driver
from django.contrib.gis.gdal.error import GDALException, OGRIndexError
from django.contrib.gis.gdal.layer import Layer
from django.contrib.gis.gdal.prototypes import ds as capi
from django.utils import six
from django.utils.encoding import force_bytes, force_text
from django.utils.six.moves import range


class DataSource(GDALBase):

    def __init__(self, ds_input, ds_driver=False, write=False, encoding='utf-8'):
        if write:
            self._write = 1
        else:
            self._write = 0
        self.encoding = encoding

        Driver.ensure_registered()

        if isinstance(ds_input, six.string_types):
            ds_driver = Driver.ptr_type()
            try:
                ds = capi.open_ds(force_bytes(ds_input), self._write, byref(ds_driver))
            except GDALException:
                raise GDALException('Could not open the datasource at "%s"' % ds_input)
        elif isinstance(ds_input, self.ptr_type) and isinstance(ds_driver, Driver.ptr_type):
            ds = ds_input
        else:
            raise GDALException('Invalid data source input type: %s' % type(ds_input))

        if ds:
            self.ptr = ds
            self.driver = Driver(ds_driver)
        else:
            raise GDALException('Invalid data source file "%s"' % ds_input)

    def __del__(self):
        try:
            capi.destroy_ds(self._ptr)
        except (AttributeError, TypeError):
            pass

    def __iter__(self):
        for i in range(self.layer_count):
            yield self[i]

    def __getitem__(self, index):
        if isinstance(index, six.string_types):
            l = capi.get_layer_by_name(self.ptr, force_bytes(index))
            if not l:
                raise OGRIndexError('invalid OGR Layer name given: "%s"' % index)
        elif isinstance(index, int):
            if index < 0 or index >= self.layer_count:
                raise OGRIndexError('index out of range')
            l = capi.get_layer(self._ptr, index)
        else:
            raise TypeError('Invalid index type: %s' % type(index))
        return Layer(l, self)

    def __len__(self):
        return self.layer_count

    def __str__(self):
        return '%s (%s)' % (self.name, str(self.driver))

    @property
    def layer_count(self):
        return capi.get_layer_count(self._ptr)

    @property
    def name(self):
        name = capi.get_ds_name(self._ptr)
        return force_text(name, self.encoding, strings_only=True)
