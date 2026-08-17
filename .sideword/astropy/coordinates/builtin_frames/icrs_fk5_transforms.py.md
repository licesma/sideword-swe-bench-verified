---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _icrs_to_fk5_matrix {doc}

    B-matrix from USNO circular 179.  Used by the ICRS->FK5 transformation
    functions.
    

## _ICRS_TO_FK5_J2000_MAT {lead}
define this here because it only needs to be computed once

## icrs_to_fk5#assign:pmat {lead}
ICRS is by design very close to J2000 equinox

## fk5_to_icrs#decorator:frame_transform_graph.transform {lead}
can't be static because the equinox is needed

## fk5_to_icrs#assign:pmat {lead}
ICRS is by design very close to J2000 equinox
