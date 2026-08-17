---
style: plain
---

## <module> {doc}

=================================================================
Displaying Pipelines
=================================================================

The default configuration for displaying a pipeline in a Jupyter Notebook is
`'diagram'` where `set_config(display='diagram')`. To deactivate HTML representation,
use `set_config(display='text')`.

To see more detailed steps in the visualization of the pipeline, click on the
steps in the pipeline.


## <module>#import:sklearn.pipeline~1 {lead}
Displaying a Pipeline with a Preprocessing Step and Classifier
\###############################################################################
This section constructs a :class:`~sklearn.pipeline.Pipeline` with a preprocessing
step, :class:`~sklearn.preprocessing.StandardScaler`, and classifier,
:class:`~sklearn.linear_model.LogisticRegression`, and displays its visual
representation.

## <module>#call:set_config~1 {lead}
To visualize the diagram, the default is `display='diagram'`.

## <module>#expr:pipe~1 {trail}
click on the diagram below to see the details of each step

## <module>#call:set_config~2 {lead}
To view the text pipeline, change to `display='text'`.

## <module>#call:set_config~3 {lead}
Put back the default display

## <module>#import:sklearn.pipeline~2 {lead}
Displaying a Pipeline Chaining Multiple Preprocessing Steps & Classifier
\###############################################################################
This section constructs a :class:`~sklearn.pipeline.Pipeline` with multiple
preprocessing steps, :class:`~sklearn.preprocessing.PolynomialFeatures` and
:class:`~sklearn.preprocessing.StandardScaler`, and a classifier step,
:class:`~sklearn.linear_model.LogisticRegression`, and displays its visual
representation.

## <module>#expr:pipe~3 {trail}
click on the diagram below to see the details of each step

## <module>#import:sklearn.pipeline~3 {lead}
Displaying a Pipeline and Dimensionality Reduction and Classifier
\###############################################################################
This section constructs a :class:`~sklearn.pipeline.Pipeline` with a
dimensionality reduction step, :class:`~sklearn.decomposition.PCA`,
a classifier, :class:`~sklearn.svm.SVC`, and displays its visual
representation.

## <module>#expr:pipe~4 {trail}
click on the diagram below to see the details of each step

## <module>#import:numpy~1 {lead}
Displaying a Complex Pipeline Chaining a Column Transformer
\###############################################################################
This section constructs a complex :class:`~sklearn.pipeline.Pipeline` with a
:class:`~sklearn.compose.ColumnTransformer` and a classifier,
:class:`~sklearn.linear_model.LogisticRegression`, and displays its visual
representation.

## <module>#expr:pipe~5 {trail}
click on the diagram below to see the details of each step

## <module>#import:numpy~2 {lead}
Displaying a Grid Search over a Pipeline with a Classifier
\###############################################################################
This section constructs a :class:`~sklearn.model_selection.GridSearchCV`
over a :class:`~sklearn.pipeline.Pipeline` with
:class:`~sklearn.ensemble.RandomForestClassifier` and displays its visual
representation.

## <module>#expr:grid_search {trail}
click on the diagram below to see the details of each step
