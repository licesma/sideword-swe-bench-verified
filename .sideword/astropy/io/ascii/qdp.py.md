---
style: numpy
---

## <module>#import:copy {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This package contains functions for reading and writing QDP tables that are
not meant to be used directly, but instead are available as readers/writers in
`astropy.table`. See :ref:`astropy:table_io` for more details.


## _interpret_err_lines#if:err_specs is None/else/assign:err_specs {lead}
I don't want to empty the original one when using `pop` below

## _get_tables_from_qdp_file {doc}
Get all tables from a QDP file.

    Parameters
    ----------
    qdp_file : str
        Input QDP file name

    Other Parameters
    ----------------
    input_colnames : list of str
        Name of data columns (defaults to ['col1', 'col2', ...]), _not_
        including error columns.
    delimiter : str
        Delimiter for the values in the table.

    Returns
    -------
    list of `~astropy.table.Table`
        List containing all the tables present inside the QDP file
    

## _get_tables_from_qdp_file#for:line, datatype in zip(lines, contents)/if:datatype == "comment" {lead}
Is this a comment?

## _get_tables_from_qdp_file#for:line, datatype in zip(lines, contents)/if:datatype == "command"/if:command_lines == "" {lead}
The first time I find commands, I save whatever comments into
The initial comments.

## _get_tables_from_qdp_file#for:line, datatype in zip(lines, contents)/if:datatype.startswith("data")/if:err_specs == {} and command_lines != "" {lead}
The first time I find data, I define err_specs

## _get_tables_from_qdp_file#for:line, datatype in zip(lines, contents)/if:datatype.startswith("data")/if:err_specs == {} and command_lines != ""/for:cline in command_lines.strip().split("\n")/if:len(command) < 3 {lead}
This should never happen, but just in case.

## _get_tables_from_qdp_file#for:line, datatype in zip(lines, contents)/if:datatype.startswith("data")/for:v in line.split(delimiter)/if:v.upper() == "NO"/else/try {lead}
Understand if number is int or float

## _get_tables_from_qdp_file#for:line, datatype in zip(lines, contents)/if:datatype == "new"/if:current_rows is not None {lead}
Save table to table_list and reset

## _get_tables_from_qdp_file#for:line, datatype in zip(lines, contents)/if:datatype == "new"/if:current_rows is not None/assign:comment_text {lead}
Reset comments

## _get_tables_from_qdp_file#if:current_rows is not None {lead}
At the very end, if there is still a table being written, let's save
it to the table_list

## _understand_err_col#for:i, col in enumerate(colnames)/if:col.endswith("_err")/call:serr.append {lead}
The previous column, but they're numbered from 1!
Plus, take shift into account

## _read_table_qdp {doc}
Read a table from a QDP file.

    Parameters
    ----------
    qdp_file : str
        Input QDP file name

    Other Parameters
    ----------------
    names : list of str
        Name of data columns (defaults to ['col1', 'col2', ...]), _not_
        including error columns.

    table_id : int, default 0
        Number of the table to be read from the QDP file. This is useful
        when multiple tables present in the file. By default, the first is read.

    delimiter : str
        Any delimiter accepted by the `sep` argument of str.split()

    Returns
    -------
    tables : list of `~astropy.table.Table`
        List containing all the tables present inside the QDP file
    

## _write_table_qdp {doc}
Write a table to a QDP file.

    Parameters
    ----------
    table : :class:`~astropy.table.Table`
        Input table to be written
    filename : str
        Output QDP file name

    Other Parameters
    ----------------
    err_specs : dict
        Dictionary of the format {'serr': [1], 'terr': [2, 3]}, specifying
        which columns have symmetric and two-sided errors (see QDP format
        specification)
    

## QDPSplitter {doc}

    Split on space for QDP tables.
    

## QDPHeader {doc}

    Header that uses the :class:`astropy.io.ascii.basic.QDPSplitter`.
    

## QDPData {doc}

    Data that uses the :class:`astropy.io.ascii.basic.CsvSplitter`.
    
