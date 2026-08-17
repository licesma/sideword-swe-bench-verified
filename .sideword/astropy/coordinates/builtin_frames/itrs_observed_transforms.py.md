---
style: plain
---

## CELMIN {lead}
Minimum cos(alt) and sin(alt) for refraction purposes

## NORTH_POLE {lead}
Latitude of the north pole.

## itrs_to_altaz_mat#assign:minus_x {lead}
form ITRS to AltAz matrix
AltAz frame is left handed

## itrs_to_hadec_mat#assign:minus_y {lead}
form ITRS to HADec matrix
HADec frame is left handed

## altaz_to_hadec_mat#assign:z180 {lead}
form AltAz to HADec matrix

## add_refraction#assign:refa, refb {lead}
add refraction to AltAz cartesian representation

## add_refraction#assign:norm, uv {lead}
reference: erfa.atioq()

## add_refraction#assign:sel {lead}
Cosine and sine of altitude, with precautions.

## add_refraction#assign:tan_z {lead}
A*tan(z)+B*tan^3(z) model, with Newton-Raphson correction.

## add_refraction#assign:cosdel {lead}
Apply the change, giving observed vector

## add_refraction#assign:norm2, uv {lead}
Need to renormalize to get agreement with CIRS->Observed on distance

## remove_refraction#assign:refa, refb {lead}
remove refraction from AltAz cartesian representation

## remove_refraction#assign:norm, uv {lead}
reference: erfa.atoiq()

## remove_refraction#assign:sel {lead}
Cosine and sine of altitude, with precautions.

## remove_refraction#assign:tan_z {lead}
A*tan(z)+B*tan^3(z) model

## remove_refraction#assign:az, el {lead}
Apply the change, giving observed vector.

## itrs_to_observed#if:np.any(itrs_coo.location != observed_frame.location) or np.any( itrs_coo.obstime != observed_frame.obstime )/assign:itrs_coo {lead}
This transform will go through the CIRS and alter stellar aberration.

## observed_to_itrs#return {lead}
This final transform may be a no-op if the obstimes and locations are the same.
Otherwise, this transform will go through the CIRS and alter stellar aberration.
