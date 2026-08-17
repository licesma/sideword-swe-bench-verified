---
style: plain
---

## <module> {doc}

This implementation is a heavily modified fixed point implementation of
BBP_formula for calculating the nth position of pi. The original hosted
at: http://en.literateprograms.org/Pi_with_the_BBP_formula_(Python)

\# Permission is hereby granted, free of charge, to any person obtaining
\# a copy of this software and associated documentation files (the
\# "Software"), to deal in the Software without restriction, including
\# without limitation the rights to use, copy, modify, merge, publish,
\# distribute, sub-license, and/or sell copies of the Software, and to
\# permit persons to whom the Software is furnished to do so, subject to
\# the following conditions:
\#
\# The above copyright notice and this permission notice shall be
\# included in all copies or substantial portions of the Software.
\#
\# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
\# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
\# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
\# IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
\# CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
\# TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
\# SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

Modifications:

1.Once the nth digit and desired number of digits is selected, the
number of digits of working precision is calculated to ensure that
the hexadecimal digits returned are accurate. This is calculated as

    int(math.log(start + prec)/math.log(16) + prec + 3)
    ---------------------------------------   --------
                      /                          /
    number of hex digits           additional digits

This was checked by the following code which completed without
errors (and dig are the digits included in the test_bbp.py file):

    for i in range(0,1000):
     for j in range(1,1000):
      a, b = pi_hex_digits(i, j), dig[i:i+j]
      if a != b:
        print('%s\n%s'%(a,b))

Deceasing the additional digits by 1 generated errors, so '3' is
the smallest additional precision needed to calculate the above
loop without errors. The following trailing 10 digits were also
checked to be accurate (and the times were slightly faster with
some of the constant modifications that were made):

    >> from time import time
    >> t=time();pi_hex_digits(10**2-10 + 1, 10), time()-t
    ('e90c6cc0ac', 0.0)
    >> t=time();pi_hex_digits(10**4-10 + 1, 10), time()-t
    ('26aab49ec6', 0.17100000381469727)
    >> t=time();pi_hex_digits(10**5-10 + 1, 10), time()-t
    ('a22673c1a5', 4.7109999656677246)
    >> t=time();pi_hex_digits(10**6-10 + 1, 10), time()-t
    ('9ffd342362', 59.985999822616577)
    >> t=time();pi_hex_digits(10**7-10 + 1, 10), time()-t
    ('c1a42e06a1', 689.51800012588501)

2. The while loop to evaluate whether the series has converged quits
when the addition amount `dt` has dropped to zero.

3. the formatting string to convert the decimal to hexidecimal is
calculated for the given precision.

4. pi_hex_digits(n) changed to have coefficient to the formula in an
array (perhaps just a matter of preference).



## _series#assign:s {lead}
Left sum from the bbp algorithm

## _series#assign:t {lead}
Right sum iterates to infinity for full precision, but we
stop at the point where one iteration is beyond the precision
specified.

## _series#while:True/assign:e {lead}
k += 1

## pi_hex_digits#assign:n {lead}
main of implementation arrays holding formulae coefficients

## pi_hex_digits#assign:D {lead}
formulae

## _dn#assign:n {lead}
controller for n dependence on precision
n = starting digit index
prec = the number of total digits to compute

## _dn#assign:n {trail}
because we subtract 1 for _series
