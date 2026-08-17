---
style: plain
---

## <module> {doc}

 The GDAL/OGR library uses an Envelope structure to hold the bounding
 box information for a geometry.  The envelope (bounding box) contains
 two pairs of coordinates, one for the lower left coordinate and one
 for the upper right coordinate:

                           +----------o Upper right; (max_x, max_y)
                           |          |
                           |          |
                           |          |
 Lower left (min_x, min_y) o----------+


## OGREnvelope {lead}
The OGR definition of an Envelope is a C structure containing four doubles.
 See the 'ogr_core.h' source file for more information:
  http://www.gdal.org/ogr__core_8h_source.html

## OGREnvelope {doc}
Represents the OGREnvelope C Structure.

## Envelope {doc}

    The Envelope object is a C structure that contains the minimum and
    maximum X, Y coordinates for a rectangle bounding box.  The naming
    of the variables is compatible with the OGR Envelope structure.
    

## Envelope.__init__ {doc}

        The initialization function may take an OGREnvelope structure, 4-element
        tuple or list, or 4 individual arguments.
        

## Envelope._envelope {lead}
OGREnvelope (a ctypes Structure) was passed in.

## Envelope.__init__#if:len(args) == 1/if:isinstance(args[0], OGREnvelope)/elif:isinstance(args[0], (tuple, list))/if:len(args[0]) != 4 {lead}
A tuple was passed in.

## Envelope.__init__#if:len(args) == 1/elif:len(args) == 4/call:self._from_sequence {lead}
Individual parameters passed in.
 Thanks to ww for the help

## Envelope.__init__#if:self.min_x > self.max_x {lead}
Checking the x,y coordinates

## Envelope.__eq__ {doc}

        Returns True if the envelopes are equivalent; can compare against
        other Envelopes and 4-tuples.
        

## Envelope.__str__ {doc}
Returns a string representation of the tuple.

## Envelope._from_sequence {doc}
Initializes the C OGR Envelope structure from the given sequence.

## Envelope.expand_to_include {doc}

        Modifies the envelope to expand to include the boundaries of
        the passed-in 2-tuple (a point), 4-tuple (an extent) or
        envelope.
        

## Envelope.expand_to_include#if:len(args) == 1 {lead}
We provide a number of different signatures for this method,
and the logic here is all about converting them into a
4-tuple single parameter which does the actual work of
expanding the envelope.

## Envelope.expand_to_include#if:len(args) == 1/if:isinstance(args[0], Envelope)/elif:isinstance(args[0], (tuple, list))/if:len(args[0]) == 2 {lead}
A tuple was passed in.

## Envelope.expand_to_include#if:len(args) == 1/elif:len(args) == 2/return {lead}
An x and an y parameter were passed in

## Envelope.expand_to_include#if:len(args) == 1/elif:len(args) == 4/return {lead}
Individual parameters passed in.

## Envelope.min_x {doc}
Returns the value of the minimum X coordinate.

## Envelope.min_y {doc}
Returns the value of the minimum Y coordinate.

## Envelope.max_x {doc}
Returns the value of the maximum X coordinate.

## Envelope.max_y {doc}
Returns the value of the maximum Y coordinate.

## Envelope.ur {doc}
Returns the upper-right coordinate.

## Envelope.ll {doc}
Returns the lower-left coordinate.

## Envelope.tuple {doc}
Returns a tuple representing the envelope.

## Envelope.wkt {doc}
Returns WKT representing a Polygon for this envelope.

## Envelope.wkt#return {lead}
TODO: Fix significant figures.
