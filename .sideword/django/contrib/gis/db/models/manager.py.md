---
style: plain
---

## GeoManager {doc}
Overrides Manager to return Geographic QuerySets.

## GeoManager.use_for_related_fields {lead}
This manager should be used for queries on related fields
so that geometry columns on Oracle and MySQL are selected
properly.

## GeoManager.silence_use_for_related_fields_deprecation {lead}
No need to bother users with the use_for_related_fields
deprecation for this manager which is itself deprecated.
