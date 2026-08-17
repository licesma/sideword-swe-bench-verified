---
style: plain
---

## AccumulationBounds.__new__#if:not min.is_extended_real or not max.is_extended_real {lead}
Only allow real intervals (use symbols with 'is_extended_real=True').

## AccumulationBounds.__new__#if:max.is_number and min.is_number {lead}
Make sure that the created AccumBounds object will be valid.

## AccumulationBounds._op_priority {lead}
setting the operation priority

## AccumulationBounds.__truediv__#if:isinstance(other, Expr)/if:isinstance(other, AccumBounds)/if:self.max.is_extended_negative/if:other.min.is_extended_negative/if:other.max.is_extended_positive/return {lead}
if we were dealing with intervals we would return
Union(Interval(-oo, self.max/other.max),
      Interval(self.max/other.min, oo))

## AccumulationBounds.__truediv__#if:isinstance(other, Expr)/if:isinstance(other, AccumBounds)/if:self.min.is_extended_positive/if:other.min.is_extended_negative/if:other.max.is_extended_positive/return {lead}
if we were dealing with intervals we would return
Union(Interval(-oo, self.min/other.min),
      Interval(self.min/other.max, oo))

## AccumulationBounds.__pow__#if:isinstance(other, Expr)/if:(self.max - self.min).is_nonnegative {lead}
generically true

## AccumulationBounds.__pow__#if:isinstance(other, Expr)/if:(self.max - self.min).is_nonnegative/if:self.min.is_nonnegative {lead}
well defined

## AccumulationBounds.__pow__#if:isinstance(other, Expr)/if:(self.max - self.min).is_nonnegative/if:self.min.is_nonnegative/if:other.is_nonnegative {lead}
no 0 to worry about

## AccumulationBounds.__pow__#if:isinstance(other, Expr)/if:(self.max - self.min).is_nonnegative/if:self.min.is_nonnegative/if:other.is_nonnegative/return {lead}
no infinity to worry about

## AccumulationBounds.__pow__#if:isinstance(other, Expr)/if:other.is_zero/return {trail}
x**0 = 1

## AccumulationBounds.__pow__#if:isinstance(other, Expr)/if:(other.is_number or other.is_rational) and ( self.min.is_extended_nonnegative or ( other.is_extended_nonnegative and self.min.is_extended_nonnegative)) {lead}
non-integer exponent
0**neg or neg**frac yields complex

## AccumulationBounds.__pow__#if:isinstance(other, Expr)/if:(other.is_number or other.is_rational) and ( self.min.is_extended_nonnegative or ( other.is_extended_nonnegative and self.min.is_extended_nonnegative))/if:num is S.One/elif:den is not S.One {trail}
e.g. if other is not Float

## AccumulationBounds.__pow__#if:isinstance(other, Expr)/if:(other.is_number or other.is_rational) and ( self.min.is_extended_nonnegative or ( other.is_extended_nonnegative and self.min.is_extended_nonnegative))/if:num is S.One/elif:den is not S.One/return {trail}
ok for non-negative base

## AccumulationBounds.__pow__#if:isinstance(other, Expr)/if:isinstance(other, AccumBounds)/if:self.min.is_extended_positive or self.min.is_extended_nonnegative and other.min.is_extended_nonnegative/if:not any(i.is_Pow for i in p)/try/except:TypeError {trail}
can't sort

## AccumulationBounds.union#if:not isinstance(other, AccumBounds) {lead}
TODO : Devise a better method for Union of AccumBounds
this method is not actually correct and
can be made better

## AccumBounds {lead}
setting an alias for AccumulationBounds
