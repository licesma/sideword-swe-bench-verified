---
style: plain
---

## R_nl#assign:n, l, r, Z {lead}
sympify arguments

## R_nl#assign:n_r {lead}
radial quantum number

## R_nl#assign:a {lead}
rescaled "r"

## R_nl#assign:a {trail}
Bohr radius

## R_nl#assign:C {lead}
normalization coefficient

## R_nl#return {lead}
This is an equivalent normalization coefficient, that can be found in
some books. Both coefficients seem to be the same fast:
C =  S(2)/n**2 * sqrt(1/a**3 * factorial(n_r) / (factorial(n+l)))

## Psi_nlm#assign:n, l, m, r, phi, theta, Z {lead}
sympify arguments

## Psi_nlm#if:n.is_integer and n < 1 {lead}
check if values for n,l,m make physically sense

## Psi_nlm#return {lead}
return the hydrogen wave function

## E_nl_dirac#if:spin_up {lead}
skappa is sign*kappa, where sign contains the correct sign
