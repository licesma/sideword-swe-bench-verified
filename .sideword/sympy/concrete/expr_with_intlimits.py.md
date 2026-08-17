---
style: plain
---

## ReorderError {doc}

    Exception raised when trying to reorder dependent limits.
    

## ExprWithIntLimits.change_index#for:limit in self.limits/if:limit[0] == var/if:alpha.is_number/else/call:limits.append {lead}
Note that the case of alpha being symbolic can give issues if alpha < 0.
