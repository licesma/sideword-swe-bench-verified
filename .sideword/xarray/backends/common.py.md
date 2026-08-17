---
style: numpy
---

## logger {lead}
Create a logger object, but don't add any handlers. Leave that to user code.

## find_root_and_group {doc}
Find the root and group name of a netCDF4/h5netcdf dataset.

## robust_getitem {doc}

    Robustly index an array, using retry logic with exponential backoff if any
    of the errors ``catch`` are raised. The initial_delay is measured in ms.

    With the default settings, the maximum delay will be in the range of 32-64
    seconds.
    

## AbstractDataStore.load {doc}

        This loads the variables and attributes simultaneously.
        A centralized loading function makes it easier to create
        data stores that do automatic encoding/decoding.

        For example::

            class SuffixAppendingDataStore(AbstractDataStore):

                def load(self):
                    variables, attributes = AbstractDataStore.load(self)
                    variables = {'%s_suffix' % k: v
                                 for k, v in variables.items()}
                    attributes = {'%s_suffix' % k: v
                                  for k, v in attributes.items()}
                    return variables, attributes

        This function will be called anytime variables or attributes
        are requested, so care should be taken to make sure its fast.
        

## ArrayWriter.sync#if:self.sources/assign:delayed_store {lead}
TODO: consider wrapping targets with dask.delayed, if this makes
for any discernable difference in perforance, e.g.,
targets = [dask.delayed(t) for t in self.targets]

## AbstractWritableDataStore.encode {doc}

        Encode the variables and attributes in this store

        Parameters
        ----------
        variables : dict-like
            Dictionary of key/value (variable name / xr.Variable) pairs
        attributes : dict-like
            Dictionary of key/value (attribute name / attribute) pairs

        Returns
        -------
        variables : dict-like
        attributes : dict-like

        

## AbstractWritableDataStore.encode_variable {doc}
encode one variable

## AbstractWritableDataStore.encode_attribute {doc}
encode one attribute

## AbstractWritableDataStore.store_dataset {doc}

        in stores, variables are all variables AND coordinates
        in xarray.Dataset variables are variables NOT coordinates,
        so here we pass the whole dataset in instead of doing
        dataset.variables
        

## AbstractWritableDataStore.store {doc}

        Top level method for putting data on this store, this method:
          - encodes variables/attributes
          - sets dimensions
          - sets variables

        Parameters
        ----------
        variables : dict-like
            Dictionary of key/value (variable name / xr.Variable) pairs
        attributes : dict-like
            Dictionary of key/value (attribute name / attribute) pairs
        check_encoding_set : list-like
            List of variables that should be checked for invalid encoding
            values
        writer : ArrayWriter
        unlimited_dims : list-like
            List of dimension names that should be treated as unlimited
            dimensions.
        

## AbstractWritableDataStore.set_attributes {doc}

        This provides a centralized method to set the dataset attributes on the
        data store.

        Parameters
        ----------
        attributes : dict-like
            Dictionary of key/value (attribute name / attribute) pairs
        

## AbstractWritableDataStore.set_variables {doc}

        This provides a centralized method to set the variables on the data
        store.

        Parameters
        ----------
        variables : dict-like
            Dictionary of key/value (variable name / xr.Variable) pairs
        check_encoding_set : list-like
            List of variables that should be checked for invalid encoding
            values
        writer : ArrayWriter
        unlimited_dims : list-like
            List of dimension names that should be treated as unlimited
            dimensions.
        

## AbstractWritableDataStore.set_dimensions {doc}

        This provides a centralized method to set the dimensions on the data
        store.

        Parameters
        ----------
        variables : dict-like
            Dictionary of key/value (variable name / xr.Variable) pairs
        unlimited_dims : list-like
            List of dimension names that should be treated as unlimited
            dimensions.
        

## AbstractWritableDataStore.set_dimensions#for:v in unlimited_dims {trail}
put unlimited_dims first

## WritableCFDataStore.encode#assign:variables, attributes {lead}
All NetCDF files get CF encoded by default, without this attempting
to write times, for example, would fail.
