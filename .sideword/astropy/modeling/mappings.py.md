---
style: numpy
---

## <module> {doc}

Special models useful for complex compound models where control is needed over
which outputs from a source model are mapped to which inputs of a target model.


## Mapping.linear {trail}
FittableModel is non-linear by default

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
        

## UnitsMapping._input_units_strict {lead}
These attributes are read and handled by Model

## UnitsMapping.__init__#call:self._rebuild_units {lead}
Can't invoke this until after super().__init__, since
we need self.inputs and self.outputs to be populated.
