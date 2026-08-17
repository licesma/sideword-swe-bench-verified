---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Helper functions for table development, mostly creating useful
tables for testing.


## TimingTables {doc}

    Object which contains two tables and various other attributes that
    are useful for timing and other API tests.
    

## TimingTables.table {lead}
Initialize table

## TimingTables.__init__#call:np.random.seed {lead}
Create column with mixed types

## TimingTables.__init__#assign:self.table["a"]/arg:size {trail}
float

## TimingTables.__init__#assign:self.table["b"] {trail}
bool

## TimingTables.__init__#assign:self.table["c"]/arg:(size, 10)/item:size {trail}
2d column

## TimingTables.other_table {lead}
Another table for testing joining

## TimingTables.other_table_2 {lead}
Another table for testing hstack

## complex_table {doc}

    Return a masked table from the io.votable test set that has a wide variety
    of stressing types.
    

## ArrayWrapperInfo._represent_as_dict {doc}
Represent Column as a dict that can be serialized.

## ArrayWrapperInfo._construct_from_dict {doc}
Construct Column from ``map``.

## ArrayWrapper {doc}

    Minimal mixin using a simple wrapper around a numpy array.

    TODO: think about the future of this class as it is mostly for demonstration
    purposes (of the mixin protocol). Consider taking it out of core and putting
    it into a tutorial. One advantage of having this in core is that it is
    getting tested in the mixin testing though it doesn't work for multidim
    data.
    

## ArrayWrapper.__eq__ {doc}
Minimal equality testing, mostly for mixin unit tests.
