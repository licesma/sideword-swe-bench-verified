---
style: numpy
---

## <module> {doc}

=============================================
Feature Union with Heterogeneous Data Sources
=============================================

Datasets can often contain components of that require different feature
extraction and processing pipelines.  This scenario might occur when:

1. Your dataset consists of heterogeneous data types (e.g. raster images and
   text captions)
2. Your dataset is stored in a Pandas DataFrame and different columns
   require different processing pipelines.

This example demonstrates how to use
:class:`sklearn.feature_extraction.FeatureUnion` on a dataset containing
different types of features.  We use the 20-newsgroups dataset and compute
standard bag-of-words features for the subject line and body in separate
pipelines as well as ad hoc features on the body. We combine them (with
weights) using a FeatureUnion and finally train a classifier on the combined
set of features.

The choice of features is not particularly helpful, but serves to illustrate
the technique.


## <module>#import:__future__ {lead}
Author: Matt Terry <matt.terry@gmail.com>

License: BSD 3 clause

## ItemSelector {doc}
For data grouped by feature, select subset of data at a provided key.

    The data is expected to be stored in a 2D data structure, where the first
    index is over features and the second is over samples.  i.e.

    >> len(data[key]) == n_samples

    Please note that this is the opposite convention to scikit-learn feature
    matrixes (where the first index corresponds to sample).

    ItemSelector only requires that the collection implement getitem
    (data[key]).  Examples include: a dict of lists, 2D numpy array, Pandas
    DataFrame, numpy record array, etc.

    >> data = {'a': [1, 5, 2, 5, 2, 8],
               'b': [9, 4, 1, 4, 1, 3]}
    >> ds = ItemSelector(key='a')
    >> data['a'] == ds.transform(data)

    ItemSelector is not designed to handle data grouped by sample.  (e.g. a
    list of dicts).  If your data is structured this way, consider a
    transformer along the lines of `sklearn.feature_extraction.DictVectorizer`.

    Parameters
    ----------
    key : hashable, required
        The key corresponding to the desired value in a mappable.
    

## TextStats {doc}
Extract features from each document for DictVectorizer

## SubjectBodyExtractor {doc}
Extract the subject & body from a usenet post in a single pass.

    Takes a sequence of strings and produces a dict of sequences.  Keys are
    `subject` and `body`.
    

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )), ('svc', SVC(kernel='linear')), ]/item:('subjectbody', SubjectBodyExtractor()) {lead}
Extract the subject & body

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )), ('svc', SVC(kernel='linear')), ]/item:('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )) {lead}
Use FeatureUnion to combine the features from subject and body

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )), ('svc', SVC(kernel='linear')), ]/item:('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, ))/item:FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )/arg:transformer_list/item:('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])) {lead}
Pipeline for pulling features from the post's subject line

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )), ('svc', SVC(kernel='linear')), ]/item:('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, ))/item:FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )/arg:transformer_list/item:('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])) {lead}
Pipeline for standard bag-of-words model for body

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )), ('svc', SVC(kernel='linear')), ]/item:('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, ))/item:FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )/arg:transformer_list/item:('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])) {lead~1}
Pipeline for pulling ad hoc features from post's body

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )), ('svc', SVC(kernel='linear')), ]/item:('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, ))/item:FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )/arg:transformer_list/item:('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])) {lead~2}
returns a list of dicts

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )), ('svc', SVC(kernel='linear')), ]/item:('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, ))/item:FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )/arg:transformer_list/item:('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])) {lead~3}
list of dicts -> feature matrix

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )), ('svc', SVC(kernel='linear')), ]/item:('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, ))/item:FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )/arg:transformer_weights {lead}
weight components in FeatureUnion

## pipeline#arg:[ ('subjectbody', SubjectBodyExtractor()), ('union', FeatureUnion( transformer_list=[ ('subject', Pipeline([ ('selector', ItemSelector(key='subject')), ('tfidf', TfidfVectorizer(min_df=50)), ])), ('body_bow', Pipeline([ ('selector', ItemSelector(key='body')), ('tfidf', TfidfVectorizer()), ('best', TruncatedSVD(n_components=50)), ])), ('body_stats', Pipeline([ ('selector', ItemSelector(key='body')), ('stats', TextStats()), ('vect', DictVectorizer()), ])), ], transformer_weights={ 'subject': 0.8, 'body_bow': 0.5, 'body_stats': 1.0, }, )), ('svc', SVC(kernel='linear')), ]/item:('svc', SVC(kernel='linear')) {lead}
Use a SVC classifier on the combined features

## categories {lead}
limit the list of categories to make running this example faster.
