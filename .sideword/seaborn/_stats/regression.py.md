---
style: plain
---

## PolyFit {doc}

    Fit a polynomial of the given order and resample data onto predicted curve.
    

## PolyFit#decorator:dataclass {post}
This is a provisional class that is useful for building out functionality.
It may or may not change substantially in form or dissappear as we think
through the organization of the stats subpackage.

## PolyFit._fit_predict#if:x.nunique() <= self.order/assign:xx {lead}
TODO warn?

## PolyFit.__call__ {lead}
TODO we should have a way of identifying the method that will be applied
and then only define __call__ on a base-class of stats with this pattern
