---
style: plain
---

## <module> {doc}
Compatibility interface between dense and sparse polys. 

## IPolys.dup_resultant {trail}
, includePRS=False):

## IPolys.dup_resultant#return/arg:self.to_dense(f)/arg:f {trail}
, includePRS=includePRS)

## IPolys.dmp_resultant {trail}
, includePRS=False):

## IPolys.dmp_resultant#assign:res/arg:self.to_dense(f)/arg:f {trail}
, includePRS=includePRS)

## IPolys.dmp_zz_wang_non_divisors {lead}
E: List[ZZ], cs: ZZ, ct: ZZ

## IPolys.dmp_zz_wang_lead_coeffs {lead~1}
f: Poly, T: List[(Poly, int)], ct: ZZ, A: List[ZZ]
def dmp_zz_wang_test_points(f, T, ct, A):
  dmp_zz_wang_test_points(self.to_dense(f), T, ct, A, self.ngens-1, self.domain)

## IPolys.dmp_zz_wang_lead_coeffs {lead~2}
f: Poly, T: List[(Poly, int)], cs: ZZ, E: List[ZZ], H: List[Poly], A: List[ZZ]

## IPolys.dup_zz_diophantine {lead}
f: List[Poly], m: int, p: ZZ

## IPolys.dmp_zz_diophantine {lead}
f: List[Poly], c: List[Poly], A: List[ZZ], d: int, p: ZZ

## IPolys.dmp_zz_wang_hensel_lifting {lead}
f: Poly, H: List[Poly], LC: List[Poly], A: List[ZZ], p: ZZ
