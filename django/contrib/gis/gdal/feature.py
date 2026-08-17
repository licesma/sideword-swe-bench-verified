from django.contrib.gis.gdal.base import GDALBase
from django.contrib.gis.gdal.error import GDALException, OGRIndexError
from django.contrib.gis.gdal.field import Field
from django.contrib.gis.gdal.geometries import OGRGeometry, OGRGeomType
from django.contrib.gis.gdal.prototypes import ds as capi, geom as geom_api
from django.utils import six
from django.utils.encoding import force_bytes, force_text
from django.utils.six.moves import range


class Feature(GDALBase):

    def __init__(self, feat, layer):
        if not feat:
            raise GDALException('Cannot create OGR Feature, invalid pointer given.')
        self.ptr = feat
        self._layer = layer

    def __del__(self):
        try:
            capi.destroy_feature(self._ptr)
        except (AttributeError, TypeError):
            pass

    def __getitem__(self, index):
        if isinstance(index, six.string_types):
            i = self.index(index)
        else:
            if index < 0 or index > self.num_fields:
                raise OGRIndexError('index out of range')
            i = index
        return Field(self, i)

    def __iter__(self):
        for i in range(self.num_fields):
            yield self[i]

    def __len__(self):
        return self.num_fields

    def __str__(self):
        return 'Feature FID %d in Layer<%s>' % (self.fid, self.layer_name)

    def __eq__(self, other):
        return bool(capi.feature_equal(self.ptr, other._ptr))

    @property
    def encoding(self):
        return self._layer._ds.encoding

    @property
    def fid(self):
        return capi.get_fid(self.ptr)

    @property
    def layer_name(self):
        name = capi.get_feat_name(self._layer._ldefn)
        return force_text(name, self.encoding, strings_only=True)

    @property
    def num_fields(self):
        return capi.get_feat_field_count(self.ptr)

    @property
    def fields(self):
        return [capi.get_field_name(capi.get_field_defn(self._layer._ldefn, i))
                for i in range(self.num_fields)]

    @property
    def geom(self):
        geom_ptr = capi.get_feat_geom_ref(self.ptr)
        return OGRGeometry(geom_api.clone_geom(geom_ptr))

    @property
    def geom_type(self):
        return OGRGeomType(capi.get_fd_geom_type(self._layer._ldefn))

    def get(self, field):
        field_name = getattr(field, 'name', field)
        return self[field_name].value

    def index(self, field_name):
        i = capi.get_field_index(self.ptr, force_bytes(field_name))
        if i < 0:
            raise OGRIndexError('invalid OFT field name given: "%s"' % field_name)
        return i
