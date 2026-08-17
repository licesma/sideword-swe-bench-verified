---
style: plain
---

## OracleSpatialAdapter.__init__ {doc}

        Oracle requires that polygon rings are in proper orientation. This
        affects spatial operations and an invalid orientation may cause
        failures. Correct orientations are:
         * Outer ring - counter clockwise
         * Inner ring(s) - clockwise
        

## OracleSpatialAdapter._fix_polygon {doc}
Fix single polygon orientation as described in __init__().

## OracleSpatialAdapter._fix_geometry_collection {doc}

        Fix polygon orientations in geometry collections as described in
        __init__().
        
