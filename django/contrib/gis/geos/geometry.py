from __future__ import unicode_literals

import json
import warnings
from ctypes import addressof, byref, c_double

from django.contrib.gis import gdal
from django.contrib.gis.geometry.regex import hex_regex, json_regex, wkt_regex
from django.contrib.gis.geos import prototypes as capi
from django.contrib.gis.geos.base import GEOSBase
from django.contrib.gis.geos.coordseq import GEOSCoordSeq
from django.contrib.gis.geos.error import GEOSException
from django.contrib.gis.geos.libgeos import GEOM_PTR
from django.contrib.gis.geos.mutable_list import ListMixin
from django.contrib.gis.geos.prepared import PreparedGeometry
from django.contrib.gis.geos.prototypes.io import (
    ewkb_w, wkb_r, wkb_w, wkt_r, wkt_w,
)
from django.utils import six
from django.utils.deconstruct import deconstructible
from django.utils.deprecation import RemovedInDjango20Warning
from django.utils.encoding import force_bytes, force_text


@deconstructible
class GEOSGeometry(GEOSBase, ListMixin):

    _GEOS_CLASSES = None

    ptr_type = GEOM_PTR
    has_cs = False

    def __init__(self, geo_input, srid=None):
        if isinstance(geo_input, bytes):
            geo_input = force_text(geo_input)
        if isinstance(geo_input, six.string_types):
            wkt_m = wkt_regex.match(geo_input)
            if wkt_m:
                if wkt_m.group('srid'):
                    srid = int(wkt_m.group('srid'))
                g = wkt_r().read(force_bytes(wkt_m.group('wkt')))
            elif hex_regex.match(geo_input):
                g = wkb_r().read(force_bytes(geo_input))
            elif json_regex.match(geo_input):
                g = wkb_r().read(gdal.OGRGeometry(geo_input).wkb)
            else:
                raise ValueError('String or unicode input unrecognized as WKT EWKT, and HEXEWKB.')
        elif isinstance(geo_input, GEOM_PTR):
            g = geo_input
        elif isinstance(geo_input, six.memoryview):
            g = wkb_r().read(geo_input)
        elif isinstance(geo_input, GEOSGeometry):
            g = capi.geom_clone(geo_input.ptr)
        else:
            raise TypeError('Improper geometry input type: %s' % str(type(geo_input)))

        if g:
            self.ptr = g
        else:
            raise GEOSException('Could not initialize GEOS Geometry with given input.')

        self._post_init(srid)

    def _post_init(self, srid):
        if srid and isinstance(srid, int):
            self.srid = srid

        if GEOSGeometry._GEOS_CLASSES is None:
            from .linestring import LineString, LinearRing
            from .point import Point
            from .polygon import Polygon
            from .collections import (
                GeometryCollection, MultiPoint, MultiLineString, MultiPolygon)
            GEOSGeometry._GEOS_CLASSES = {
                0: Point,
                1: LineString,
                2: LinearRing,
                3: Polygon,
                4: MultiPoint,
                5: MultiLineString,
                6: MultiPolygon,
                7: GeometryCollection,
            }
        self.__class__ = GEOSGeometry._GEOS_CLASSES[self.geom_typeid]

        self._set_cs()

    def __del__(self):
        try:
            capi.destroy_geom(self._ptr)
        except (AttributeError, TypeError):
            pass

    def __copy__(self):
        return self.clone()

    def __deepcopy__(self, memodict):
        return self.clone()

    def __str__(self):
        return self.ewkt

    def __repr__(self):
        return '<%s object at %s>' % (self.geom_type, hex(addressof(self.ptr)))

    def __getstate__(self):
        return bytes(self.wkb), self.srid

    def __setstate__(self, state):
        wkb, srid = state
        ptr = wkb_r().read(six.memoryview(wkb))
        if not ptr:
            raise GEOSException('Invalid Geometry loaded from pickled state.')
        self.ptr = ptr
        self._post_init(srid)

    @classmethod
    def from_gml(cls, gml_string):
        return gdal.OGRGeometry.from_gml(gml_string).geos

    def __eq__(self, other):
        if isinstance(other, six.string_types):
            return self.wkt == other
        elif isinstance(other, GEOSGeometry):
            return self.equals_exact(other)
        else:
            return False

    def __ne__(self, other):
        return not (self == other)

    def __or__(self, other):
        return self.union(other)

    def __and__(self, other):
        return self.intersection(other)

    def __sub__(self, other):
        return self.difference(other)

    def __xor__(self, other):
        return self.sym_difference(other)

    def _set_cs(self):
        if self.has_cs:
            self._cs = GEOSCoordSeq(capi.get_cs(self.ptr), self.hasz)
        else:
            self._cs = None

    @property
    def coord_seq(self):
        if self.has_cs:
            return self._cs.clone()

    @property
    def geom_type(self):
        return capi.geos_type(self.ptr).decode()

    @property
    def geom_typeid(self):
        return capi.geos_typeid(self.ptr)

    @property
    def num_geom(self):
        return capi.get_num_geoms(self.ptr)

    @property
    def num_coords(self):
        return capi.get_num_coords(self.ptr)

    @property
    def num_points(self):
        return self.num_coords

    @property
    def dims(self):
        return capi.get_dims(self.ptr)

    def normalize(self):
        return capi.geos_normalize(self.ptr)

    @property
    def empty(self):
        return capi.geos_isempty(self.ptr)

    @property
    def hasz(self):
        return capi.geos_hasz(self.ptr)

    @property
    def ring(self):
        return capi.geos_isring(self.ptr)

    @property
    def simple(self):
        return capi.geos_issimple(self.ptr)

    @property
    def valid(self):
        return capi.geos_isvalid(self.ptr)

    @property
    def valid_reason(self):
        return capi.geos_isvalidreason(self.ptr).decode()

    def contains(self, other):
        return capi.geos_contains(self.ptr, other.ptr)

    def covers(self, other):
        return capi.geos_covers(self.ptr, other.ptr)

    def crosses(self, other):
        return capi.geos_crosses(self.ptr, other.ptr)

    def disjoint(self, other):
        return capi.geos_disjoint(self.ptr, other.ptr)

    def equals(self, other):
        return capi.geos_equals(self.ptr, other.ptr)

    def equals_exact(self, other, tolerance=0):
        return capi.geos_equalsexact(self.ptr, other.ptr, float(tolerance))

    def intersects(self, other):
        return capi.geos_intersects(self.ptr, other.ptr)

    def overlaps(self, other):
        return capi.geos_overlaps(self.ptr, other.ptr)

    def relate_pattern(self, other, pattern):
        if not isinstance(pattern, six.string_types) or len(pattern) > 9:
            raise GEOSException('invalid intersection matrix pattern')
        return capi.geos_relatepattern(self.ptr, other.ptr, force_bytes(pattern))

    def touches(self, other):
        return capi.geos_touches(self.ptr, other.ptr)

    def within(self, other):
        return capi.geos_within(self.ptr, other.ptr)

    @property
    def srid(self):
        s = capi.geos_get_srid(self.ptr)
        if s == 0:
            return None
        else:
            return s

    @srid.setter
    def srid(self, srid):
        capi.geos_set_srid(self.ptr, 0 if srid is None else srid)

    def get_srid(self):
        warnings.warn(
            "`get_srid()` is deprecated, use the `srid` property instead.",
            RemovedInDjango20Warning, 2
        )
        return self.srid

    def set_srid(self, srid):
        warnings.warn(
            "`set_srid()` is deprecated, use the `srid` property instead.",
            RemovedInDjango20Warning, 2
        )
        self.srid = srid

    @property
    def ewkt(self):
        srid = self.srid
        return 'SRID=%s;%s' % (srid, self.wkt) if srid else self.wkt

    @property
    def wkt(self):
        return wkt_w(dim=3 if self.hasz else 2, trim=True).write(self).decode()

    @property
    def hex(self):
        return wkb_w(dim=3 if self.hasz else 2).write_hex(self)

    @property
    def hexewkb(self):
        return ewkb_w(dim=3 if self.hasz else 2).write_hex(self)

    @property
    def json(self):
        return json.dumps({'type': self.__class__.__name__, 'coordinates': self.coords})
    geojson = json

    @property
    def wkb(self):
        return wkb_w(3 if self.hasz else 2).write(self)

    @property
    def ewkb(self):
        return ewkb_w(3 if self.hasz else 2).write(self)

    @property
    def kml(self):
        gtype = self.geom_type
        return '<%s>%s</%s>' % (gtype, self.coord_seq.kml, gtype)

    @property
    def prepared(self):
        return PreparedGeometry(self)

    @property
    def ogr(self):
        if self.srid:
            try:
                return gdal.OGRGeometry(self.wkb, self.srid)
            except gdal.SRSException:
                pass
        return gdal.OGRGeometry(self.wkb)

    @property
    def srs(self):
        if self.srid:
            try:
                return gdal.SpatialReference(self.srid)
            except gdal.SRSException:
                pass
        return None

    @property
    def crs(self):
        return self.srs

    def transform(self, ct, clone=False):
        srid = self.srid

        if ct == srid:
            if clone:
                return self.clone()
            else:
                return

        if isinstance(ct, gdal.CoordTransform):
            srid = None
        elif srid is None or srid < 0:
            raise GEOSException("Calling transform() with no SRID set is not supported")

        g = gdal.OGRGeometry(self.wkb, srid)
        g.transform(ct)
        ptr = wkb_r().read(g.wkb)
        if clone:
            return GEOSGeometry(ptr, srid=g.srid)
        if ptr:
            capi.destroy_geom(self.ptr)
            self.ptr = ptr
            self._post_init(g.srid)
        else:
            raise GEOSException('Transformed WKB was invalid.')

    def _topology(self, gptr):
        return GEOSGeometry(gptr, srid=self.srid)

    @property
    def boundary(self):
        return self._topology(capi.geos_boundary(self.ptr))

    def buffer(self, width, quadsegs=8):
        return self._topology(capi.geos_buffer(self.ptr, width, quadsegs))

    @property
    def centroid(self):
        return self._topology(capi.geos_centroid(self.ptr))

    @property
    def convex_hull(self):
        return self._topology(capi.geos_convexhull(self.ptr))

    def difference(self, other):
        return self._topology(capi.geos_difference(self.ptr, other.ptr))

    @property
    def envelope(self):
        return self._topology(capi.geos_envelope(self.ptr))

    def intersection(self, other):
        return self._topology(capi.geos_intersection(self.ptr, other.ptr))

    @property
    def point_on_surface(self):
        return self._topology(capi.geos_pointonsurface(self.ptr))

    def relate(self, other):
        return capi.geos_relate(self.ptr, other.ptr).decode()

    def simplify(self, tolerance=0.0, preserve_topology=False):
        if preserve_topology:
            return self._topology(capi.geos_preservesimplify(self.ptr, tolerance))
        else:
            return self._topology(capi.geos_simplify(self.ptr, tolerance))

    def sym_difference(self, other):
        return self._topology(capi.geos_symdifference(self.ptr, other.ptr))

    @property
    def unary_union(self):
        return self._topology(capi.geos_unary_union(self.ptr))

    def union(self, other):
        return self._topology(capi.geos_union(self.ptr, other.ptr))

    @property
    def area(self):
        return capi.geos_area(self.ptr, byref(c_double()))

    def distance(self, other):
        if not isinstance(other, GEOSGeometry):
            raise TypeError('distance() works only on other GEOS Geometries.')
        return capi.geos_distance(self.ptr, other.ptr, byref(c_double()))

    @property
    def extent(self):
        from .point import Point
        env = self.envelope
        if isinstance(env, Point):
            xmin, ymin = env.tuple
            xmax, ymax = xmin, ymin
        else:
            xmin, ymin = env[0][0]
            xmax, ymax = env[0][2]
        return (xmin, ymin, xmax, ymax)

    @property
    def length(self):
        return capi.geos_length(self.ptr, byref(c_double()))

    def clone(self):
        return GEOSGeometry(capi.geom_clone(self.ptr), srid=self.srid)


class LinearGeometryMixin(object):
    def interpolate(self, distance):
        return self._topology(capi.geos_interpolate(self.ptr, distance))

    def interpolate_normalized(self, distance):
        return self._topology(capi.geos_interpolate_normalized(self.ptr, distance))

    def project(self, point):
        from .point import Point
        if not isinstance(point, Point):
            raise TypeError('locate_point argument must be a Point')
        return capi.geos_project(self.ptr, point.ptr)

    def project_normalized(self, point):
        from .point import Point
        if not isinstance(point, Point):
            raise TypeError('locate_point argument must be a Point')
        return capi.geos_project_normalized(self.ptr, point.ptr)

    @property
    def merged(self):
        return self._topology(capi.geos_linemerge(self.ptr))

    @property
    def closed(self):
        return capi.geos_isclosed(self.ptr)
