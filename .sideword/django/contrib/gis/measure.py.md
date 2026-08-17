---
style: plain
---

## <module>#import:decimal {lead}
Copyright (c) 2007, Robert Coup <robert.coup@onetrackmind.co.nz>
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

  1. Redistributions of source code must retain the above copyright notice,
     this list of conditions and the following disclaimer.

  2. Redistributions in binary form must reproduce the above copyright
     notice, this list of conditions and the following disclaimer in the
     documentation and/or other materials provided with the distribution.

  3. Neither the name of Distance nor the names of its contributors may be used
     to endorse or promote products derived from this software without
     specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON
ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.


## <module> {doc}

Distance and Area objects to allow for sensible and convenient calculation
and conversions.

Authors: Robert Coup, Justin Bronn, Riccardo Di Virgilio

Inspired by GeoPy (https://github.com/geopy/geopy)
and Geoff Biggs' PhD work on dimensioned units for robotics.


## MeasureBase.__eq__ {lead}
**** Comparison methods ****

## MeasureBase.__add__ {lead}
**** Operators methods ****

## MeasureBase.__div__ {trail}
Python 2 compatibility

## MeasureBase.__idiv__ {trail}
Python 2 compatibility

## MeasureBase.__nonzero__ {trail}
Python 2 compatibility

## MeasureBase.default_units {doc}

        Return the unit value and the default units specified
        from the given keyword arguments dictionary.
        

## MeasureBase.unit_attname {doc}

        Retrieves the unit attribute name for the given unit string.
        For example, if the given unit string is 'metre', 'm' would be returned.
        An exception is raised if an attribute cannot be found.
        

## Distance.ALIAS {lead}
Unit aliases for `UNIT` terms encountered in Spatial Reference WKT.

## Area.UNITS {lead}
Getting the square units values and the alias dictionary.

## Area.__div__ {trail}
Python 2 compatibility

## D {lead}
Shortcuts
