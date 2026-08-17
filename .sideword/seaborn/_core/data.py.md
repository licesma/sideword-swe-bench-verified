---
style: numpy
---

## <module> {doc}

Components for parsing variable assignments and internally representing plot data.


## PlotData {doc}

    Data table with plot variable schema and mapping to original names.

    Contains logic for parsing variable specification arguments and updating
    the table with layer-specific data and/or mappings.

    Parameters
    ----------
    data
        Input data where variable names map to vector values.
    variables
        Keys are names of plot variables (x, y, ...) each value is one of:

        - name of a column (or index level, or dictionary entry) in `data`
        - vector in any format that can construct a :class:`pandas.DataFrame`

    Attributes
    ----------
    frame
        Data table with column names having defined plot variables.
    names
        Dictionary mapping plot variable names to names in source data structure(s).
    ids
        Dictionary mapping plot variable names to unique data source identifiers.

    

## PlotData.__init__#assign:self.frames {trail}
TODO this is a hack, remove

## PlotData.__contains__ {doc}
Boolean check on whether a variable is defined in this dataset.

## PlotData.join {doc}
Add, replace, or drop variables and return as a new dataset.

## PlotData.join#if:data is None {lead}
Inherit the original source of the upsteam data by default

## PlotData.join#if:not variables {lead}
TODO allow `data` to be a function (that is called on the source data?)

## PlotData.join#assign:disinherit {lead}
Passing var=None implies that we do not want that variable in this layer

## PlotData.join#assign:new {lead}
Create a new dataset with just the info passed here

## PlotData.join#assign:drop_cols {lead}
-- Update the inherited DataSource with this new information

## PlotData.join#assign:frame {lead}
Because we are combining distinct columns, this is perhaps more
naturally thought of as a "merge"/"join". But using concat because
some simple testing suggests that it is marginally faster.

## PlotData.join#assign:new.source_data {lead}
Multiple chained operations should always inherit from the original object

## PlotData._assign_variables {doc}

        Assign values for plot variables given long-form data and/or vector inputs.

        Parameters
        ----------
        data
            Input data where variable names map to vector values.
        variables
            Keys are names of plot variables (x, y, ...) each value is one of:

            - name of a column (or index level, or dictionary entry) in `data`
            - vector in any format that can construct a :class:`pandas.DataFrame`

        Returns
        -------
        frame
            Table mapping seaborn variables (x, y, color, ...) to data vectors.
        names
            Keys are defined seaborn variables; values are names inferred from
            the inputs (or None when no name can be determined).
        ids
            Like the `names` dict, but `None` values are replaced by the `id()`
            of the data object that defined the variable.

        Raises
        ------
        ValueError
            When variables are strings that don't appear in `data`, or when they are
            non-indexed vector datatypes that have a different length from `data`.

        

## PlotData._assign_variables#if:data is not None/else/assign:source_data {lead}
Data is optional; all variables can be defined as vectors
But simplify downstream code by always having a usable source data object

## PlotData._assign_variables#if:isinstance(source_data, pd.DataFrame) {lead~1}
TODO Generally interested in accepting a generic DataFrame interface
Track https://data-apis.org/ for development

## PlotData._assign_variables#if:isinstance(source_data, pd.DataFrame) {lead~2}
Variables can also be extracted from the index of a DataFrame

## PlotData._assign_variables#for:key, val in variables.items()/if:val is None {lead}
Simply ignore variables with no specification

## PlotData._assign_variables#for:key, val in variables.items()/try {lead~1}
Try to treat the argument as a key for the data collection.
But be flexible about what can be used as a key.
Usually it will be a string, but allow other hashables when
taking from the main data object. Allow only strings to reference
fields in the index, because otherwise there is too much ambiguity.

## PlotData._assign_variables#for:key, val in variables.items()/try {lead~2}
TODO this will be rendered unnecessary by the following pandas fix:
https://github.com/pandas-dev/pandas/pull/41283

## PlotData._assign_variables#for:key, val in variables.items()/assign:val_as_data_key {lead}
See https://github.com/pandas-dev/pandas/pull/41283
(isinstance(val, abc.Hashable) and val in source_data)

## PlotData._assign_variables#for:key, val in variables.items()/if:val_as_data_key/elif:isinstance(val, str)/assign:err {lead}
This looks like a column name but, lookup failed.

## PlotData._assign_variables#for:key, val in variables.items()/if:val_as_data_key/else/if:isinstance(val, Sized) and len(val) == 0 {lead~1}
Otherwise, assume the value somehow represents data

## PlotData._assign_variables#for:key, val in variables.items()/if:val_as_data_key/else/if:isinstance(val, Sized) and len(val) == 0 {lead~2}
Ignore empty data structures

## PlotData._assign_variables#for:key, val in variables.items()/if:val_as_data_key/else/if:isinstance(data, pd.DataFrame) and not isinstance(val, pd.Series) {lead}
If vector has no index, it must match length of data table

## PlotData._assign_variables#for:key, val in variables.items()/if:val_as_data_key/else/if:hasattr(val, "name") {lead}
Try to infer the original name using pandas-like metadata

## PlotData._assign_variables#assign:frame~2 {lead}
Construct a tidy plot DataFrame. This will convert a number of
types automatically, aligning on index in case of pandas objects
TODO Note: this fails when variable specs *only* have scalars!
