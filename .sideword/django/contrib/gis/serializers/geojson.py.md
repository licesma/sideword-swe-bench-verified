---
style: plain
---

## Serializer {doc}

    Convert a queryset to GeoJSON, http://geojson.org/
    

## Serializer._cts {trail}
cache of CoordTransform's

## Serializer.start_object#if:self.geometry_field is None/for:field in obj._meta.fields {lead}
Find the first declared geometry field

## Serializer.get_dump_object#if:self._geometry/if:self._geometry.srid != self.srid/if:self._geometry.srid not in self._cts {lead}
If needed, transform the geometry in the srid of the global geojson srid
