---
style: plain
---

## HStoreField {doc}

    A field for HStore data which accepts dictionary JSON input.
    

## HStoreField.to_python#for:key, val in value.items() {lead}
Cast everything to strings for ease.

## HStoreField.has_changed {doc}

        Return True if data differs from initial.
        

## HStoreField.has_changed#assign:initial_value {lead}
For purposes of seeing whether something has changed, None is
the same as an empty dict, if the data or initial value we get
is None, replace it w/ {}.
