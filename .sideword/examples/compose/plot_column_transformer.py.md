---
style: plain
---

## <module> {doc}

==================================================
Column Transformer with Heterogeneous Data Sources
==================================================

Datasets can often contain components of that require different feature
extraction and processing pipelines.  This scenario might occur when:

1. Your dataset consists of heterogeneous data types (e.g. raster images and
   text captions)
2. Your dataset is stored in a Pandas DataFrame and different columns
   require different processing pipelines.

This example demonstrates how to use
:class:`sklearn.compose.ColumnTransformer` on a dataset containing
different types of features.  We use the 20-newsgroups dataset and compute
standard bag-of-words features for the subject line and body in separate
pipelines as well as ad hoc features on the body. We combine them (with
weights) using a ColumnTransformer and finally train a classifier on the
combined set of features.

The choice of features is not particularly helpful, but serves to illustrate
the technique.


## <module>#import:numpy {lead}
Author: Matt Terry <matt.terry@gmail.com>

License: BSD 3 clause

## TextStats {doc}
Extract features from each document for DictVectorizer

## SubjectBodyExtractor {doc}
Extract the subject & body from a usenet post in a single pass.

    Takes a sequence of strings and produces a dict of sequences.  Keys are
    `subject` and `body`.
    

## SubjectBodyExtractor.transform#assign:features {lead}
construct object dtype array with two columns
first column = 'subject' and second column = 'body'

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )), ('svc', LinearSVC(dual=False)), ]/item:('subjectbody', SubjectBodyExtractor()) {lead}
Extract the subject & body

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )), ('svc', LinearSVC(dual=False)), ]/item:('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )) {lead}
Use ColumnTransformer to combine the features from subject and body

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )), ('svc', LinearSVC(dual=False)), ]/item:('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } ))/item:ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )/arg:[ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ]/item:('subject', TfidfVectorizer(min_df=50), 0) {lead}
Pulling features from the post's subject line (first column)

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )), ('svc', LinearSVC(dual=False)), ]/item:('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } ))/item:ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )/arg:[ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ]/item:('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1) {lead}
Pipeline for standard bag-of-words model for body (second column)

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )), ('svc', LinearSVC(dual=False)), ]/item:('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } ))/item:ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )/arg:[ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ]/item:('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1) {lead~1}
Pipeline for pulling ad hoc features from post's body

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )), ('svc', LinearSVC(dual=False)), ]/item:('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } ))/item:ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )/arg:[ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ]/item:('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1) {lead~2}
returns a list of dicts

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )), ('svc', LinearSVC(dual=False)), ]/item:('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } ))/item:ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )/arg:[ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ]/item:('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1) {lead~3}
list of dicts -> feature matrix

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )), ('svc', LinearSVC(dual=False)), ]/item:('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } ))/item:ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )/arg:transformer_weights {lead}
weight components in ColumnTransformer

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', ColumnTransformer( [ ('subject', TfidfVectorizer(min_df=50), 0), ('body_bow', Pipeline([ ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ]), 1), ('body_stats', Pipeline([ ('stats', TextStats()), ('vect', DictVectorizer()), ]), 1), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, } )), ('svc', LinearSVC(dual=False)), ]/item:('svc', LinearSVC(dual=False)) {lead}
Use a SVC classifier on the combined features

## categories {lead}
limit the list of categories to make running this example faster.
