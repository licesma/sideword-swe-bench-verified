---
style: numpy
---

## <module> {lead}
Authors: Lars Buitinck
         Dan Blanchard <dblanchard@ets.org>
License: BSD 3 clause

## DictVectorizer._parameter_constraints#key:dtype {trail}
validation delegated to numpy,

## DictVectorizer._add_iterable_element {doc}
Add feature names for iterable of strings

## DictVectorizer.fit {doc}
Learn a list of feature name -> indices mappings.

        Parameters
        ----------
        X : Mapping or iterable over Mappings
            Dict(s) or Mapping(s) from feature names (arbitrary Python
            objects) to feature values (strings or convertible to dtype).

            .. versionchanged:: 0.24
               Accepts multiple string values for one categorical feature.

        y : (ignored)
            Ignored parameter.

        Returns
        -------
        self : object
            DictVectorizer class instance.
        

## DictVectorizer._transform#assert:array("i").itemsize == 4 {lead}
Sanity check: Python's array has no way of explicitly requesting the
signed 32-bit integers that scipy.sparse needs, so we use the next
best thing: typecode "i" (int). However, if that gives larger or
smaller integers than 32-bit ones, np.frombuffer screws up.

## DictVectorizer._transform#assign:X {lead}
Process everything as sparse regardless of setting

## DictVectorizer._transform#assign:values {lead}
XXX we could change values to an array.array as well, but it
would require (heuristic) conversion of dtype to typecode...

## DictVectorizer._transform#for:x in X {lead}
collect all the possible feature names and build sparse matrix at
same time

## DictVectorizer._transform#if:fitting and self.sort {lead}
Sort everything if asked

## DictVectorizer.fit_transform {doc}
Learn a list of feature name -> indices mappings and transform X.

        Like fit(X) followed by transform(X), but does not require
        materializing X in memory.

        Parameters
        ----------
        X : Mapping or iterable over Mappings
            Dict(s) or Mapping(s) from feature names (arbitrary Python
            objects) to feature values (strings or convertible to dtype).

            .. versionchanged:: 0.24
               Accepts multiple string values for one categorical feature.

        y : (ignored)
            Ignored parameter.

        Returns
        -------
        Xa : {array, sparse matrix}
            Feature vectors; always 2-d.
        

## DictVectorizer.inverse_transform {doc}
Transform array or sparse matrix X back to feature mappings.

        X must have been produced by this DictVectorizer's transform or
        fit_transform method; it may only have passed through transformers
        that preserve the number of features and their order.

        In the case of one-hot/one-of-K coding, the constructed feature
        names and values are returned rather than the original ones.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Sample matrix.
        dict_type : type, default=dict
            Constructor for feature mappings. Must conform to the
            collections.Mapping API.

        Returns
        -------
        D : list of dict_type objects of shape (n_samples,)
            Feature mappings for the samples in X.
        

## DictVectorizer.inverse_transform#assign:X {lead}
COO matrix is not subscriptable

## DictVectorizer.transform {doc}
Transform feature->value dicts to array or sparse matrix.

        Named features not encountered during fit or fit_transform will be
        silently ignored.

        Parameters
        ----------
        X : Mapping or iterable over Mappings of shape (n_samples,)
            Dict(s) or Mapping(s) from feature names (arbitrary Python
            objects) to feature values (strings or convertible to dtype).

        Returns
        -------
        Xa : {array, sparse matrix}
            Feature vectors; always 2-d.
        

## DictVectorizer.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Not used, present here for API consistency by convention.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        
