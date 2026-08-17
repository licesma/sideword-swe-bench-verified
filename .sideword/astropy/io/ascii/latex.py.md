---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
An extensible ASCII table reader and writer.

latex.py:
  Classes to read and write LaTeX tables

:Copyright: Smithsonian Astrophysical Observatory (2011)
:Author: Tom Aldcroft (aldcroft@head.cfa.harvard.edu)


## RE_COMMENT#arg:r'(?<!\\)%' {trail}
% character but not \%

## add_dictval_to_list {doc}

    Add a value from a dictionary to a list

    Parameters
    ----------
    adict : dictionary
    key : hashable
    alist : list
        List where value should be added
    

## find_latex_line {doc}

    Find the first line which matches a patters

    Parameters
    ----------
    lines : list
        List of strings
    latex : str
        Search pattern

    Returns
    -------
    line_num : int, None
        Line number. Returns None, if no match was found

    

## LatexSplitter {doc}
Split LaTeX table date. Default delimiter is `&`.
    

## LatexSplitter.process_line {doc}
Remove whitespace at the beginning or end of line. Also remove
        \\ at end of line

## LatexSplitter.process_val {doc}
Remove whitespace and {} at the beginning or end of value.

## LatexSplitter.join {doc}
Join values together and add a few extra spaces for readability

## LatexHeader {doc}
Class to read the header of Latex Tables

## LatexData {doc}
Class to read the data in LaTeX tables

## Latex.max_ndim {lead}
Strictly speaking latex only supports 1-d columns so this should inherit
the base max_ndim = 1. But as reported in #11695 this causes a strange
problem with Jupyter notebook, which displays a table by first calling
_repr_latex_. For a multidimensional table this issues a stack traceback
before moving on to _repr_html_. Here we prioritize fixing the issue with
Jupyter displaying a Table with multidimensional columns.

## Latex.__init__#assign:self.header.latex {lead}
The latex dict drives the format of the table and needs to be shared
with data and header

## AASTexHeaderSplitter {doc}
Extract column names from a `deluxetable`_.

    This splitter expects the following LaTeX code **in a single line**:

        \tablehead{\colhead{col1} & ... & \colhead{coln}}
    

## AASTexHeaderSplitter.process_line {doc}
extract column names from tablehead
        

## AASTexHeader {doc}
In a `deluxetable
    <http://fits.gsfc.nasa.gov/standard30/deluxetable.sty>`_ some header
    keywords differ from standard LaTeX.

    This header is modified to take that into account.
    

## AASTexData {doc}
In a `deluxetable`_ the data is enclosed in `\startdata` and `\enddata`
    

## AASTexData.write#if:len(lines) > lines_length_initial {lead}
To remove extra space(s) and // appended which creates an extra new line
in the end.

## AASTex._io_registry_suffix {trail}
AASTex inherits from Latex, so override this class attr

## AASTex.__init__#if:not (('latexdict' in kwargs) and ('tabletype' in kwargs['latexdict'])) {lead}
check if tabletype was explicitly set by the user
