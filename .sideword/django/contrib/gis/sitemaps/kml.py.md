---
style: plain
---

## KMLSitemap {doc}

    A minimal hook to produce KML sitemaps.
    

## KMLSitemap.locations {lead}
If no locations specified, then we try to build for
every model in installed applications.

## KMLSitemap._build_kml_sources {doc}

        Goes through the given sources and returns a 3-tuple of
        the application label, module name, and field name of every
        GeometryField encountered in the sources.

        If no sources are provided, then all models.
        

## KMLSitemap.get_urls {doc}

        This method is overridden so the appropriate `geo_format` attribute
        is placed on each URL element.
        
