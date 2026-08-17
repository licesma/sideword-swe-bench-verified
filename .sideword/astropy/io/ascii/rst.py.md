---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license

## <module> {doc}

:Author: Simon Gibbons (simongibbons@gmail.com)


## SimpleRSTHeader.get_fixedwidth_params#assign:ends[-1] {lead}
The right hand column can be unbounded

## RST {doc}

    Read or write a `reStructuredText simple format table
    <http://docutils.sourceforge.net/docs/ref/rst/restructuredtext.html#simple-tables>`_.

    Example::

        ==== ===== ======
        Col1  Col2  Col3
        ==== ===== ======
          1    2.3  Hello
          2    4.5  Worlds
        ==== ===== ======

    Currently there is no support for reading tables which utilize continuation lines,
    or for ones which define column spans through the use of an additional
    line of dashes in the header.
    
