---
style: numpy
---

## <module> {doc}

Special models useful for complex compound models where control is needed over
which outputs from a source model are mapped to which inputs of a target model.


## Mapping.linear {trail}
FittableModel is non-linear by default

## Mapping.inputs {doc}

        The name(s) of the input variable(s) on which a model is evaluated.
        

## Mapping.outputs {doc}
The name(s) of the output(s) of the model.

## Mapping.mapping {doc}
Integers representing indices of the inputs.

## Mapping.inverse {doc}

        A `Mapping` representing the inverse of the current mapping.

        Raises
        ------
        `NotImplementedError`
            An inverse does no exist on mappings that drop some of its inputs
            (there is then no way to reconstruct the inputs that were dropped).
        

## Identity.linear {trail}
FittableModel is non-linear by default

## Identity.inverse {doc}

        The inverse transformation.

        In this case of `Identity`, ``self.inverse is self``.
        
