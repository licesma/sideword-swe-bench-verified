---
style: plain
---

## Dyadic {doc}
A Dyadic object.

    See:
    https://en.wikipedia.org/wiki/Dyadic_tensor
    Kane, T., Levinson, D. Dynamics Theory and Applications. 1985 McGraw-Hill

    A more powerful way to represent a rigid body's inertia. While it is more
    complex, by choosing Dyadic components to be in body fixed basis vectors,
    the resulting matrix is equivalent to the inertia tensor.

    

## Dyadic.__init__ {doc}

        Just like Vector's init, you should not call this unless creating a
        zero dyadic.

        zd = Dyadic(0)

        Stores a Dyadic as a list of lists; the inner list has the measure
        number and the two unit vectors; the outerlist holds each unique
        unit vector pair.

        

## Dyadic.__init__#while:i < len(self.args) {lead}
This code is to remove empty parts from the list

## Dyadic.func {doc}
Returns the class Dyadic. 

## Dyadic.__add__ {doc}
The add operator for Dyadic. 

## Dyadic.__truediv__ {doc}
Divides the Dyadic by a sympifyable expression. 

## Dyadic.__eq__ {doc}
Tests for equality.

        Is currently weak; needs stronger comparison testing

        

## Dyadic._latex#assign:ar {trail}
just to shorten things

## Dyadic._latex#assign:ol {trail}
output list, to be concatenated to a string

## Dyadic._latex#for:i, v in enumerate(ar)/if:ar[i][0] == 1 {lead}
if the coef of the dyadic is 1, we skip the 1

## Dyadic._latex#for:i, v in enumerate(ar)/if:ar[i][0] == 1/elif:ar[i][0] == -1 {lead}
if the coef of the dyadic is -1, we skip the 1

## Dyadic._latex#for:i, v in enumerate(ar)/if:ar[i][0] == 1/elif:ar[i][0] != 0 {lead}
If the coefficient of the dyadic is not 1 or -1,
we might wrap it in parentheses, for readability.

## Dyadic._pretty.Fake.render#assign:ar {trail}
just to shorten things

## Dyadic._pretty.Fake.render#assign:ol {trail}
output list, to be concatenated to a string

## Dyadic._pretty.Fake.render#for:i, v in enumerate(ar)/if:ar[i][0] == 1 {lead}
if the coef of the dyadic is 1, we skip the 1

## Dyadic._pretty.Fake.render#for:i, v in enumerate(ar)/if:ar[i][0] == 1/elif:ar[i][0] == -1 {lead}
if the coef of the dyadic is -1, we skip the 1

## Dyadic._pretty.Fake.render#for:i, v in enumerate(ar)/if:ar[i][0] == 1/elif:ar[i][0] != 0 {lead}
If the coefficient of the dyadic is not 1 or -1,
we might wrap it in parentheses, for readability.

## Dyadic._sympystr {doc}
Printing method. 

## Dyadic._sympystr#assign:ar {trail}
just to shorten things

## Dyadic._sympystr#assign:ol {trail}
output list, to be concatenated to a string

## Dyadic._sympystr#for:i, v in enumerate(ar)/if:ar[i][0] == 1 {lead}
if the coef of the dyadic is 1, we skip the 1

## Dyadic._sympystr#for:i, v in enumerate(ar)/if:ar[i][0] == 1/elif:ar[i][0] == -1 {lead}
if the coef of the dyadic is -1, we skip the 1

## Dyadic._sympystr#for:i, v in enumerate(ar)/if:ar[i][0] == 1/elif:ar[i][0] != 0 {lead}
If the coefficient of the dyadic is not 1 or -1,
we might wrap it in parentheses, for readability.

## Dyadic.__sub__ {doc}
The subtraction operator. 

## Dyadic.doit {doc}
Calls .doit() on each term in the Dyadic

## Dyadic.simplify {doc}
Returns a simplified Dyadic.

## Dyadic.applyfunc {doc}
Apply a function to each component of a Dyadic.
