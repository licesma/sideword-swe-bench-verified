---
style: plain
---

## <module> {doc}

=========================================================
Using FunctionTransformer to select columns
=========================================================

Shows how to use a function transformer in a pipeline. If you know your
dataset's first principle component is irrelevant for a classification task,
you can use the FunctionTransformer to select all but the first column of the
PCA transformed data.


## generate_dataset {doc}

    This dataset is two lines with a slope ~ 1, where one has
    a y offset of ~100
    

## drop_first_component {doc}

    Create a pipeline with PCA and the column selector and use it to
    transform the dataset.
    
