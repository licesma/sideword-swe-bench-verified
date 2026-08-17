---
style: plain
---

## <module> {doc}

Gaussian optics.

The module implements:

- Ray transfer matrices for geometrical and gaussian optics.

  See RayTransferMatrix, GeometricRay and BeamParameter

- Conjugation relations for geometrical and gaussian optics.

  See geometric_conj*, gauss_conj and conjugate_gauss_beams

The conventions for the distances are as follows:

focal distance
    positive for convergent lenses
object distance
    positive for real objects
image distance
    positive for real images


## RayTransferMatrix {lead}
\##
A, B, C, D matrices
\##

## GeometricRay {lead}
\##
Representation for geometric ray
\##

## BeamParameter {lead}
\##
Representation for gauss beam
\##

## BeamParameter.__slots__ {lead}
TODO A class Complex may be implemented. The BeamParameter may
subclass it. See:
https://groups.google.com/d/topic/sympy/7XkU07NRBEs/discussion

## waist2rayleigh {lead}
\##
Utilities
\##

## conjugate_gauss_beams#assign:wavelen, waist_in, waist_out {lead}
TODO add the other possible arguments

## conjugate_gauss_beams {post}
TODO
def plot_beam():
   """Plot the beam radius as it propagates in space."""
   pass

## <module> {post}
TODO
def plot_beam_conjugation():
   """
   Plot the intersection of two beams.

   Represents the conjugation relation.

   See Also
   ========

   conjugate_gauss_beams
   """
   pass
