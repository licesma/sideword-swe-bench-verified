---
style: plain
---

## <module> {doc}

============
PGF preamble
============


## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": "\n".join([ r"\usepackage{url}", r"\usepackage{unicode-math}", r"\setmainfont{DejaVu Serif}", ]) }/key:font.family {trail}
use serif/main font for text elements

## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": "\n".join([ r"\usepackage{url}", r"\usepackage{unicode-math}", r"\setmainfont{DejaVu Serif}", ]) }/key:text.usetex {trail}
use inline math for ticks

## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": "\n".join([ r"\usepackage{url}", r"\usepackage{unicode-math}", r"\setmainfont{DejaVu Serif}", ]) }/key:pgf.rcfonts {trail}
don't setup fonts from rc parameters

## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": "\n".join([ r"\usepackage{url}", r"\usepackage{unicode-math}", r"\setmainfont{DejaVu Serif}", ]) }/key:pgf.preamble/arg:[ r"\usepackage{url}", r"\usepackage{unicode-math}", r"\setmainfont{DejaVu Serif}", ]/item:r"\usepackage{url}" {trail}
load additional packages

## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": "\n".join([ r"\usepackage{url}", r"\usepackage{unicode-math}", r"\setmainfont{DejaVu Serif}", ]) }/key:pgf.preamble/arg:[ r"\usepackage{url}", r"\usepackage{unicode-math}", r"\setmainfont{DejaVu Serif}", ]/item:r"\usepackage{unicode-math}" {trail}
unicode math setup

## <module>#call:plt.rcParams.update/arg:{ "font.family": "serif", "text.usetex": True, "pgf.rcfonts": False, "pgf.preamble": "\n".join([ r"\usepackage{url}", r"\usepackage{unicode-math}", r"\setmainfont{DejaVu Serif}", ]) }/key:pgf.preamble/arg:[ r"\usepackage{url}", r"\usepackage{unicode-math}", r"\setmainfont{DejaVu Serif}", ]/item:r"\setmainfont{DejaVu Serif}" {trail}
serif font via preamble
