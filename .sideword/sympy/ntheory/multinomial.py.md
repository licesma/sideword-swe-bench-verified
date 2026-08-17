---
style: plain
---

## multinomial_coefficients#if:n/assign:j {trail}
j will be the leftmost nonzero position

## multinomial_coefficients#while:j < m - 1 {lead}
enumerate tuples in co-lex order

## multinomial_coefficients#while:j < m - 1/assign:tj {lead}
compute next tuple

## multinomial_coefficients#while:j < m - 1/for:k in range(start, m) {lead}
compute the value
NB: the initialization of v was done above

## multinomial_coefficients_iterator#if:m < 2*n or n == 1/else/if:n/assign:j {trail}
j will be the leftmost nonzero position

## multinomial_coefficients_iterator#if:m < 2*n or n == 1/else/while:j < m - 1 {lead}
enumerate tuples in co-lex order

## multinomial_coefficients_iterator#if:m < 2*n or n == 1/else/while:j < m - 1/assign:tj {lead}
compute next tuple
