---
style: plain
---

## <module>#import:glob {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _get_frames {doc}

    By reading the schema files, get the list of all the frames we can
    save/load.
    

## _get_frames#for:fpath in files/if:frame not in ["baseframe", "icrs"] {lead}
Skip baseframe because we cannot directly save / load it.
Skip icrs because we have an explicit tag for it because there are
two versions.

## BaseCoordType {doc}

    This defines the base methods for coordinates, without defining anything
    related to asdf types. This allows subclasses with different types and
    schemas to use this without confusing the metaclass machinery.
    

## BaseCoordType._tag_to_frame {doc}

        Extract the frame name from the tag.
        

## ICRSType {doc}

    Define a special tag for ICRS so we can make it version 1.1.0.
    
