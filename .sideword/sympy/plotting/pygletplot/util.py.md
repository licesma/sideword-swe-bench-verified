---
style: plain
---

## get_model_matrix {doc}

    Returns the current modelview matrix.
    

## get_projection_matrix {doc}

    Returns the current modelview matrix.
    

## get_viewport {doc}

    Returns the current viewport.
    

## billboard_matrix {doc}

    Removes rotational components of
    current matrix so that primitives
    are always drawn facing the viewer.

    |1|0|0|x|
    |0|1|0|x|
    |0|0|1|x| (x means left unchanged)
    |x|x|x|x|
    

## billboard_matrix#assign:m[0] {lead}
XXX: for i in range(11): m[i] = i ?
