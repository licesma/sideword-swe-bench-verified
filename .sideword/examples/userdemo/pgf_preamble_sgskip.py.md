---
style: plain
---

## <module> {doc}

============
Pgf Preamble
============



## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": [ "\\usepackage{units}", "\\usepackage{metalogo}", "\\usepackage{unicode-math}", r"\setmathfont{xits-math.otf}", r"\setmainfont{DejaVu Serif}", ] }/key:font.family {trail}
use serif/main font for text elements

## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": [ "\\usepackage{units}", "\\usepackage{metalogo}", "\\usepackage{unicode-math}", r"\setmathfont{xits-math.otf}", r"\setmainfont{DejaVu Serif}", ] }/key:text.usetex {trail}
use inline math for ticks

## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": [ "\\usepackage{units}", "\\usepackage{metalogo}", "\\usepackage{unicode-math}", r"\setmathfont{xits-math.otf}", r"\setmainfont{DejaVu Serif}", ] }/key:pgf.rcfonts {trail}
don't setup fonts from rc parameters

## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": [ "\\usepackage{units}", "\\usepackage{metalogo}", "\\usepackage{unicode-math}", r"\setmathfont{xits-math.otf}", r"\setmainfont{DejaVu Serif}", ] }/key:pgf.preamble/item:"\\usepackage{units}" {trail}
load additional packages

## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": [ "\\usepackage{units}", "\\usepackage{metalogo}", "\\usepackage{unicode-math}", r"\setmathfont{xits-math.otf}", r"\setmainfont{DejaVu Serif}", ] }/key:pgf.preamble/item:"\\usepackage{unicode-math}" {trail}
unicode math setup

## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": [ "\\usepackage{units}", "\\usepackage{metalogo}", "\\usepackage{unicode-math}", r"\setmathfont{xits-math.otf}", r"\setmainfont{DejaVu Serif}", ] }/key:pgf.preamble/item:r"\setmainfont{DejaVu Serif}" {trail}
serif font via preamble
