---
style: plain
---

## GeoFeedMixin {doc}

    This mixin provides the necessary routines for SyndicationFeed subclasses
    to produce simple GeoRSS or W3C Geo elements.
    

## GeoFeedMixin.georss_coords {doc}

        In GeoRSS coordinate pairs are ordered by lat/lon and separated by
        a single white space.  Given a tuple of coordinates, this will return
        a unicode GeoRSS representation.
        

## GeoFeedMixin.add_georss_point {doc}

        Adds a GeoRSS point with the given coords using the given handler.
        Handles the differences between simple GeoRSS and the more popular
        W3C Geo specification.
        

## GeoFeedMixin.add_georss_element {doc}

        This routine adds a GeoRSS XML element using the given item and handler.
        

## GeoFeedMixin.add_georss_element#assign:geom {lead}
Getting the Geometry object.

## GeoFeedMixin.add_georss_element#if:geom is not None/if:isinstance(geom, (list, tuple))/assign:box_coords {lead}
Special case if a tuple/list was passed in.  The tuple may be
a point or a box

## GeoFeedMixin.add_georss_element#if:geom is not None/if:isinstance(geom, (list, tuple))/if:isinstance(geom[0], (list, tuple))/if:len(geom) == 2 {lead}
Box: ( (X0, Y0), (X1, Y1) )

## GeoFeedMixin.add_georss_element#if:geom is not None/if:isinstance(geom, (list, tuple))/if:isinstance(geom[0], (list, tuple))/else/if:len(geom) == 2/call:self.add_georss_point {lead}
Point: (X, Y)

## GeoFeedMixin.add_georss_element#if:geom is not None/if:isinstance(geom, (list, tuple))/if:isinstance(geom[0], (list, tuple))/else/if:len(geom) == 2/elif:len(geom) == 4/assign:box_coords {lead}
Box: (X0, Y0, X1, Y1)

## GeoFeedMixin.add_georss_element#if:geom is not None/if:isinstance(geom, (list, tuple))/if:box_coords is not None {lead}
If a GeoRSS box was given via tuple.

## GeoFeedMixin.add_georss_element#if:geom is not None/if:isinstance(geom, (list, tuple))/else/assign:gtype {lead}
Getting the lower-case geometry type.

## GeoFeedMixin.add_georss_element#if:geom is not None/if:isinstance(geom, (list, tuple))/else/if:gtype == 'point'/else/if:gtype in ('linestring', 'linearring') {lead}
For formatting consistent w/the GeoRSS simple standard:
http://georss.org/1.0#simple

## GeoFeedMixin.add_georss_element#if:geom is not None/if:isinstance(geom, (list, tuple))/else/if:gtype == 'point'/else/if:gtype in ('linestring', 'linearring')/elif:gtype in ('polygon',)/call:handler.addQuickElement {lead}
Only support the exterior ring.

## GeoRSSFeed {lead}
\### SyndicationFeed subclasses ###

## Feed {lead}
\### Feed subclass ###

## Feed {doc}

    This is a subclass of the `Feed` from `django.contrib.syndication`.
    This allows users to define a `geometry(obj)` and/or `item_geometry(item)`
    methods on their own subclasses so that geo-referenced information may
    placed in the feed.
    
