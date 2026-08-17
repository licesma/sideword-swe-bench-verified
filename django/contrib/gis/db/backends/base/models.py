from django.contrib.gis import gdal
from django.utils import six
from django.utils.encoding import python_2_unicode_compatible


@python_2_unicode_compatible
class SpatialRefSysMixin(object):
    @property
    def srs(self):
        if hasattr(self, '_srs'):
            return self._srs.clone()
        else:

            try:
                self._srs = gdal.SpatialReference(self.wkt)
                return self.srs
            except Exception as e:
                msg = e

            try:
                self._srs = gdal.SpatialReference(self.proj4text)
                return self.srs
            except Exception as e:
                msg = e

            raise Exception('Could not get OSR SpatialReference from WKT: %s\nError:\n%s' % (self.wkt, msg))

    @property
    def ellipsoid(self):
        return self.srs.ellipsoid

    @property
    def name(self):
        return self.srs.name

    @property
    def spheroid(self):
        return self.srs['spheroid']

    @property
    def datum(self):
        return self.srs['datum']

    @property
    def projected(self):
        return self.srs.projected

    @property
    def local(self):
        return self.srs.local

    @property
    def geographic(self):
        return self.srs.geographic

    @property
    def linear_name(self):
        return self.srs.linear_name

    @property
    def linear_units(self):
        return self.srs.linear_units

    @property
    def angular_name(self):
        return self.srs.angular_name

    @property
    def angular_units(self):
        return self.srs.angular_units

    @property
    def units(self):
        if self.projected or self.local:
            return (self.linear_units, self.linear_name)
        elif self.geographic:
            return (self.angular_units, self.angular_name)
        else:
            return (None, None)

    @classmethod
    def get_units(cls, wkt):
        return gdal.SpatialReference(wkt).units

    @classmethod
    def get_spheroid(cls, wkt, string=True):
        srs = gdal.SpatialReference(wkt)
        sphere_params = srs.ellipsoid
        sphere_name = srs['spheroid']

        if not string:
            return sphere_name, sphere_params
        else:
            if len(sphere_params) == 3:
                radius, flattening = sphere_params[0], sphere_params[2]
            else:
                radius, flattening = sphere_params
            return 'SPHEROID["%s",%s,%s]' % (sphere_name, radius, flattening)

    def __str__(self):
        return six.text_type(self.srs)
