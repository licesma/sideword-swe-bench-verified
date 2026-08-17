---
style: plain
---

## Vector {doc}
The class used to define vectors.

    It along with ReferenceFrame are the building blocks of describing a
    classical mechanics system in PyDy and sympy.physics.vector.

    Attributes
    ==========

    simp : Boolean
        Let certain methods use trigsimp on their outputs

    

## Vector.__init__ {doc}
This is the constructor for the Vector class.  You should not be
        calling this, it should only be used by other functions. You should be
        treating Vectors like you would with if you were doing the math by
        hand, and getting the first 3 from the standard basis vectors from a
        ReferenceFrame.

        The only exception is to create a zero vector:
        zv = Vector(0)

        

## Vector.func {doc}
Returns the class Vector. 

## Vector.__add__ {doc}
The add operator for Vector. 

## Vector.__truediv__ {doc}
This uses mul and inputs self and 1 divided by other. 

## Vector.__eq__ {doc}
Tests for equality.

        It is very import to note that this is only as good as the SymPy
        equality test; False does not always mean they are not equivalent
        Vectors.
        If other is 0, and self is empty, returns True.
        If other is 0 and self is not empty, returns False.
        If none of the above, only accepts other as a Vector.

        

## Vector.__or__#for:i, v in enumerate(self.args)/for:i2, v2 in enumerate(other.args)/assign:ol~1 {lead}
it looks this way because if we are in the same frame and
use the enumerate function on the same frame in a nested
fashion, then bad things happen

## Vector._latex {doc}
Latex Printing method. 

## Vector._latex#assign:ar {trail}
just to shorten things

## Vector._latex#assign:ol {trail}
output list, to be concatenated to a string

## Vector._latex#for:i, v in enumerate(ar)/for:j in 0, 1, 2/if:ar[i][0][j] == 1 {lead}
if the coef of the basis vector is 1, we skip the 1

## Vector._latex#for:i, v in enumerate(ar)/for:j in 0, 1, 2/if:ar[i][0][j] == 1/elif:ar[i][0][j] == -1 {lead}
if the coef of the basis vector is -1, we skip the 1

## Vector._latex#for:i, v in enumerate(ar)/for:j in 0, 1, 2/if:ar[i][0][j] == 1/elif:ar[i][0][j] != 0/assign:arg_str {lead}
If the coefficient of the basis vector is not 1 or -1;
also, we might wrap it in parentheses, for readability.

## Vector._pretty {doc}
Pretty Printing method. 

## Vector._pretty.Fake.render#assign:ar {trail}
just to shorten things

## Vector._pretty.Fake.render#assign:pforms {trail}
output list, to be concatenated to a string

## Vector._pretty.Fake.render#for:i, v in enumerate(ar)/for:j in 0, 1, 2/if:ar[i][0][j] == 1 {lead}
if the coef of the basis vector is 1, we skip the 1

## Vector._pretty.Fake.render#for:i, v in enumerate(ar)/for:j in 0, 1, 2/if:ar[i][0][j] == 1/elif:ar[i][0][j] == -1 {lead}
if the coef of the basis vector is -1, we skip the 1

## Vector._pretty.Fake.render#for:i, v in enumerate(ar)/for:j in 0, 1, 2/if:ar[i][0][j] == 1/elif:ar[i][0][j] != 0/assign:pform~1 {lead}
If the basis vector coeff is not 1 or -1,
we might wrap it in parentheses, for readability.

## Vector.__ror__#for:i, v in enumerate(other.args)/for:i2, v2 in enumerate(self.args)/assign:ol~1 {lead}
it looks this way because if we are in the same frame and
use the enumerate function on the same frame in a nested
fashion, then bad things happen

## Vector._sympystr {doc}
Printing method. 

## Vector._sympystr#assign:ol {trail}
output list, to be concatenated to a string

## Vector._sympystr#for:i, v in enumerate(ar)/for:j in 0, 1, 2/if:ar[i][0][j] == 1 {lead}
if the coef of the basis vector is 1, we skip the 1

## Vector._sympystr#for:i, v in enumerate(ar)/for:j in 0, 1, 2/if:ar[i][0][j] == 1/elif:ar[i][0][j] == -1 {lead}
if the coef of the basis vector is -1, we skip the 1

## Vector._sympystr#for:i, v in enumerate(ar)/for:j in 0, 1, 2/if:ar[i][0][j] == 1/elif:ar[i][0][j] != 0/assign:arg_str {lead}
If the coefficient of the basis vector is not 1 or -1;
also, we might wrap it in parentheses, for readability.

## Vector.__sub__ {doc}
The subtraction operator. 

## Vector.__xor__._det {doc}
This is needed as a little method for to find the determinant
            of a list in python; needs to work for a 3x3 list.
            SymPy's Matrix will not take in Vector, so need a custom function.
            You should not be calling this.

            

## Vector.__xor__#assign:ar {trail}
For brevity

## Vector.diff#for:vector_component in self.args/if:component_frame == frame/else/if:not var_in_dcm or (frame.dcm(component_frame).diff(var) == zeros(3, 3)) {lead}
If the direction cosine matrix relating the component frame
with the derivative frame does not contain the variable.

## Vector.diff#for:vector_component in self.args/if:component_frame == frame/else/if:not var_in_dcm or (frame.dcm(component_frame).diff(var) == zeros(3, 3))/else {trail}
else express in the frame

## Vector.doit {doc}
Calls .doit() on each term in the Vector

## Vector.dt {doc}

        Returns a Vector which is the time derivative of
        the self Vector, taken in frame otherframe.

        Calls the global time_derivative method

        Parameters
        ==========

        otherframe : ReferenceFrame
            The frame to calculate the time derivative in

        

## Vector.simplify {doc}
Returns a simplified Vector.

## Vector.magnitude {doc}
Returns the magnitude (Euclidean norm) of self.

        Warnings
        ========

        Python ignores the leading negative sign so that might
        give wrong results.
        ``-A.x.magnitude()`` would be treated as ``-(A.x.magnitude())``,
        instead of ``(-A.x).magnitude()``.

        

## Vector.normalize {doc}
Returns a Vector of magnitude 1, codirectional with self.

## Vector.applyfunc {doc}
Apply a function to each component of a vector.

## Vector.free_symbols {doc}
Returns the free symbols in the measure numbers of the vector
        expressed in the given reference frame.

        Parameters
        ==========
        reference_frame : ReferenceFrame
            The frame with respect to which the free symbols of the given
            vector is to be determined.

        Returns
        =======
        set of Symbol
            set of symbols present in the measure numbers of
            ``reference_frame``.

        

## Vector.free_dynamicsymbols {doc}
Returns the free dynamic symbols (functions of time ``t``) in the
        measure numbers of the vector expressed in the given reference frame.

        Parameters
        ==========
        reference_frame : ReferenceFrame
            The frame with respect to which the free dynamic symbols of the
            given vector is to be determined.

        Returns
        =======
        set
            Set of functions of time ``t``, e.g.
            ``Function('f')(me.dynamicsymbols._t)``.

        

## Vector.free_dynamicsymbols#import:sympy.physics.mechanics.functions {lead}
TODO : Circular dependency if imported at top. Should move
find_dynamicsymbols into physics.vector.functions.
