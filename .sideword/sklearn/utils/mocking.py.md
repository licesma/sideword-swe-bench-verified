---
style: plain
---

## MockDataFrame.__init__ {lead}
have shape an length but don't support indexing.

## MockDataFrame.iloc {lead}
ugly hack to make iloc work.

## MockDataFrame.__array__#return {lead}
Pandas data frames also are array-like: we want to make sure that
input validation in cross-validation does not try to call that
method.

## CheckingClassifier {doc}
Dummy classifier to test pipelining and meta-estimators.

    Checks some property of X and y in fit / predict.
    This allows testing whether pipelines / cross-validation or metaestimators
    changed the input.
    
