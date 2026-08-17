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

## TimingTables.__init__#assign:self.table['a']/arg:size {trail}
float

## TimingTables.__init__#assign:self.table['b'] {trail}
bool

## TimingTables.__init__#assign:self.table['c']/arg:(size, 10)/item:size {trail}
2d column

## TimingTables.other_table {lead}
Another table for testing joining

## TimingTables.other_table_2 {lead}
Another table for testing hstack

## complex_table {doc}

    Return a masked table from the io.votable test set that has a wide variety
    of stressing types.
    

## ArrayWrapper {doc}

    Minimal mixin using a simple wrapper around a numpy array
    
