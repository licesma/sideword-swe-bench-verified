---
style: plain
---

## ATan2.as_sqlite#assign:clone {lead}
This function is usually ATan2(y, x), returning the inverse tangent
of y / x, but it's ATan2(x, y) on SpatiaLite < 5.0.0.
Cast integers to float to avoid inconsistent/buggy behavior if the
arguments are mixed between integer and float or decimal.
https://www.gaia-gis.it/fossil/libspatialite/tktview?name=0f72cca3a2

## Log.as_sqlite#assign:clone {lead}
This function is usually Log(b, x) returning the logarithm of x to
the base b, but on SpatiaLite it's Log(x, b).

## Round.arity {trail}
Override Transform's arity=1 to enable passing precision.
