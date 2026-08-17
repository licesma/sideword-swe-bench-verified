---
style: plain
---

## PreparedGeometry {doc}

    A geometry that is prepared for performing certain operations.
    At the moment this includes the contains covers, and intersects
    operations.
    

## PreparedGeometry._base_geom {lead}
Keeping a reference to the original geometry object to prevent it
from being garbage collected which could then crash the prepared one
See #21662

## PreparedGeometry.__del__#try/except:(AttributeError, TypeError)/pass {trail}
Some part might already have been garbage collected
