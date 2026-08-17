---
style: plain
---

## <module> {doc}

===================================
Shaded & power normalized rendering
===================================

The Mandelbrot set rendering can be improved by using a normalized recount
associated with a power normalized colormap (gamma=0.3). Rendering can be
further enhanced thanks to shading.

The ``maxiter`` gives the precision of the computation. ``maxiter=200`` should
take a few seconds on most modern laptops.


## <module>#if:__name__ == '__main__'/with:np.errstate(invalid='ignore') {lead~1}
Normalized recount as explained in:
https://linas.org/art-gallery/escape/smooth.html
https://web.archive.org/web/20160331171238/https://www.ibm.com/developerworks/community/blogs/jfp/entry/My_Christmas_Gift?lang=en

## <module>#if:__name__ == '__main__'/with:np.errstate(invalid='ignore') {lead~2}
This line will generate warnings for null values, but it is faster to
process them afterwards using the nan_to_num

## light {lead}
Shaded rendering

## year {lead}
Some advertisement for matplotlib
