---
style: plain
---

## <module> {doc}

==================================================
Column Transformer with Heterogeneous Data Sources
==================================================

Datasets can often contain components that require different feature
extraction and processing pipelines. This scenario might occur when:

1. your dataset consists of heterogeneous data types (e.g. raster images and
   text captions),
2. your dataset is stored in a :class:`pandas.DataFrame` and different columns
   require different processing pipelines.

This example demonstrates how to use
:class:`~sklearn.compose.ColumnTransformer` on a dataset containing
different types of features. The choice of features is not particularly
helpful, but serves to illustrate the technique.



## <module>#import:numpy {lead}
Author: Matt Terry <matt.terry@gmail.com>

License: BSD 3 clause

## categories {lead}
\#############################################################################
20 newsgroups dataset
---------------------

We will use the :ref:`20 newsgroups dataset <20newsgroups_dataset>`, which
comprises posts from newsgroups on 20 topics. This dataset is split
into train and test subsets based on messages posted before and after
a specific date. We will only use posts from 2 categories to speed up running
time.

## <module>#call:print~1 {lead}
\#############################################################################
Each feature comprises meta information about that post, such as the subject,
and the body of the news post.

## subject_body_extractor {lead}
\#############################################################################
Creating transformers
---------------------

First, we would like a transformer that extracts the subject and
body of each post. Since this is a stateless transformation (does not
require state information from training data), we can define a function that
performs the data transformation then use
:class:`~sklearn.preprocessing.FunctionTransformer` to create a scikit-learn
transformer.

## subject_body_extractor#assign:features {lead}
construct object dtype array with two columns
first column = 'subject' and second column = 'body'

## subject_body_extractor#for:i, text in enumerate(posts)/assign:headers, _, body {lead}
temporary variable `_` stores '\n\n'

## subject_body_extractor#for:i, text in enumerate(posts)/assign:features[i, 1] {lead}
store body text in second column

## subject_body_extractor#for:i, text in enumerate(posts)/for:line in headers.split("\n") {lead}
save text after 'Subject:' in first column

## text_stats {lead}
\#############################################################################
We will also create a transformer that extracts the
length of the text and the number of sentences.

## pipeline {lead}
\#############################################################################
Classification pipeline
-----------------------

The pipeline below extracts the subject and body from each post using
``SubjectBodyExtractor``, producing a (n_samples, 2) array. This array is
then used to compute standard bag-of-words features for the subject and body
as well as text length and number of sentences on the body, using
``ColumnTransformer``. We combine them, with weights, then train a
classifier on the combined set of features.

## pipeline#arg:[ ("subjectbody", subject_body_transformer), ( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), ), ("svc", LinearSVC(dual=False)), ]/item:("subjectbody", subject_body_transformer) {lead}
Extract subject & body

## pipeline#arg:[ ("subjectbody", subject_body_transformer), ( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), ), ("svc", LinearSVC(dual=False)), ]/item:( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), ) {lead}
Use ColumnTransformer to combine the subject and body features

## pipeline#arg:[ ("subjectbody", subject_body_transformer), ( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), ), ("svc", LinearSVC(dual=False)), ]/item:( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), )/item:ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, )/arg:[ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ]/item:("subject", TfidfVectorizer(min_df=50), 0) {lead}
bag-of-words for subject (col 0)

## pipeline#arg:[ ("subjectbody", subject_body_transformer), ( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), ), ("svc", LinearSVC(dual=False)), ]/item:( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), )/item:ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, )/arg:[ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ]/item:( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ) {lead}
bag-of-words with decomposition for body (col 1)

## pipeline#arg:[ ("subjectbody", subject_body_transformer), ( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), ), ("svc", LinearSVC(dual=False)), ]/item:( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), )/item:ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, )/arg:[ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ]/item:( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ) {lead}
Pipeline for pulling text stats from post's body

## pipeline#arg:[ ("subjectbody", subject_body_transformer), ( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), ), ("svc", LinearSVC(dual=False)), ]/item:( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), )/item:ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, )/arg:[ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ]/item:( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, )/item:Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ) {lead~1}
returns a list of dicts

## pipeline#arg:[ ("subjectbody", subject_body_transformer), ( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), ), ("svc", LinearSVC(dual=False)), ]/item:( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), )/item:ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, )/arg:[ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ]/item:( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, )/item:Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ) {lead~2}
list of dicts -> feature matrix

## pipeline#arg:[ ("subjectbody", subject_body_transformer), ( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), ), ("svc", LinearSVC(dual=False)), ]/item:( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), )/item:ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, )/arg:transformer_weights {lead}
weight above ColumnTransformer features

## pipeline#arg:[ ("subjectbody", subject_body_transformer), ( "union", ColumnTransformer( [ ("subject", TfidfVectorizer(min_df=50), 0), ( "body_bow", Pipeline( [ ("tfidf", TfidfVectorizer()), ("best", TruncatedSVD(n_components=50)), ] ), 1, ), ( "body_stats", Pipeline( [ ( "stats", text_stats_transformer, ), ( "vect", DictVectorizer(), ), ] ), 1, ), ], transformer_weights={ "subject": 0.8, "body_bow": 0.5, "body_stats": 1.0, }, ), ), ("svc", LinearSVC(dual=False)), ]/item:("svc", LinearSVC(dual=False)) {lead}
Use a SVC classifier on the combined features

## <module>#call:pipeline.fit {lead}
\#############################################################################
Finally, we fit our pipeline on the training data and use it to predict
topics for ``X_test``. Performance metrics of our pipeline are then printed.
