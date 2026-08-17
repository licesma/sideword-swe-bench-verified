---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## Conf {doc}

    Configuration parameters for `astropy.table.jsviewer`.
    

## DEFAULT_CSS {lead}
Default CSS for the JSViewer writer

## DEFAULT_CSS_NB {lead}
Default CSS used when rendering a table in the IPython notebook

## JSViewer {doc}
Provides an interactive HTML export of a Table.

    This class provides an interface to the `DataTables
    <https://datatables.net/>`_ library, which allow to visualize interactively
    an HTML table. It is used by the `~astropy.table.Table.show_in_browser`
    method.

    Parameters
    ----------
    use_local_files : bool, optional
        Use local files or a CDN for JavaScript libraries. Default False.
    display_length : int, optional
        Number or rows to show. Default to 50.

    
