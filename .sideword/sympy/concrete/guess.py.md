---
style: plain
---

## <module> {doc}
Various algorithms for helping identifying numbers and sequences.

## find_simple_recurrence_vector#while:len(q2) <= z/while:m[-1]==0/call:m.pop {trail}
because trailing zeros can occur

## guess_generating_function_rational#assign:q {lead}
  a) compute the denominator as q

## guess_generating_function_rational#assign:p {lead}
  b) compute the numerator as p

## guess_generating_function#if:'all' in types {lead}
List of all types of all g.f. known by the algorithm

## guess_generating_function#if:'ogf' in types {lead}
Ordinary Generating Function (ogf)

## guess_generating_function#if:'ogf' in types/assign:t {lead}
Perform some convolutions of the sequence with itself

## guess_generating_function#if:'egf' in types {lead}
Exponential Generating Function (egf)

## guess_generating_function#if:'egf' in types/assign:w, f {lead}
Transform sequence (division by factorial)

## guess_generating_function#if:'egf' in types/assign:t {lead}
Perform some convolutions of the sequence with itself

## guess_generating_function#if:'lgf' in types {lead}
Logarithmic Generating Function (lgf)

## guess_generating_function#if:'lgf' in types/assign:w, f {lead}
Transform sequence (multiplication by (-1)^(n+1) / n)

## guess_generating_function#if:'lgf' in types/assign:t {lead}
Perform some convolutions of the sequence with itself

## guess_generating_function#if:'hlgf' in types {lead}
Hyperbolic logarithmic Generating Function (hlgf)

## guess_generating_function#if:'hlgf' in types/assign:w {lead}
Transform sequence (division by n+1)

## guess_generating_function#if:'hlgf' in types/assign:t {lead}
Perform some convolutions of the sequence with itself

## guess_generating_function#if:v[0] != 0 and ('lgdogf' in types or ('ogf' in types and 'ogf' not in result)) {lead}
Logarithmic derivative of ordinary generating Function (lgdogf)

## guess_generating_function#if:v[0] != 0 and ('lgdogf' in types or ('ogf' in types and 'ogf' not in result))/assign:a, w {lead}
Transform sequence by computing f'(x)/f(x)
because log(f(x)) = integrate( f'(x)/f(x) )

## guess_generating_function#if:v[0] != 0 and ('lgdogf' in types or ('ogf' in types and 'ogf' not in result))/assign:t {lead}
Perform some convolutions of the sequence with itself

## guess_generating_function#if:v[0] != 0 and ('lgdegf' in types or ('egf' in types and 'egf' not in result)) {lead}
Logarithmic derivative of exponential generating Function (lgdegf)

## guess_generating_function#if:v[0] != 0 and ('lgdegf' in types or ('egf' in types and 'egf' not in result))/assign:z, f {lead}
Transform sequence / step 1 (division by factorial)

## guess_generating_function#if:v[0] != 0 and ('lgdegf' in types or ('egf' in types and 'egf' not in result))/assign:a, w {lead}
Transform sequence / step 2 by computing f'(x)/f(x)
because log(f(x)) = integrate( f'(x)/f(x) )

## guess_generating_function#if:v[0] != 0 and ('lgdegf' in types or ('egf' in types and 'egf' not in result))/assign:t {lead}
Perform some convolutions of the sequence with itself
