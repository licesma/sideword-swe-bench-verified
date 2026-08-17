---
style: plain
---

## <module> {doc}

======================================================
Out-of-core classification of text documents
======================================================

This is an example showing how scikit-learn can be used for classification
using an out-of-core approach: learning from data that doesn't fit into main
memory. We make use of an online classifier, i.e., one that supports the
partial_fit method, that will be fed with batches of examples. To guarantee
that the features space remains the same over time we leverage a
HashingVectorizer that will project each example into the same feature space.
This is especially useful in the case of text classification where new
features (words) may appear in each batch.

The dataset used in this example is Reuters-21578 as provided by the UCI ML
repository. It will be automatically downloaded and uncompressed on first run.

The plot represents the learning curve of the classifier: the evolution
of classification accuracy over the course of the mini-batches. Accuracy is
measured on the first 1000 samples, held out as a validation set.

To limit the memory consumption, we queue examples up to a fixed amount before
feeding them to the learner.


## <module>#import:__future__ {lead}
Authors: Eustache Diemert <eustache@diemert.fr>
         @FedericoV <https://github.com/FedericoV/>
License: BSD 3 clause

## _not_in_sphinx#return {lead}
Hack to detect whether we are running by the sphinx builder

## ReutersParser {lead}
\##############################################################################
Reuters Dataset related routines
--------------------------------


## ReutersParser {doc}
Utility class to parse a SGML file and yield documents one at a time.

## stream_reuters_documents {doc}
Iterate over documents of the Reuters dataset.

    The Reuters archive will automatically be downloaded and uncompressed if
    the `data_path` directory does not exist.

    Documents are represented as dictionaries with 'body' (str),
    'title' (str), 'topics' (list(str)) keys.

    

## vectorizer {lead}
\##############################################################################
Main
----

Create the vectorizer and limit the number of features to a reasonable
maximum

## data_stream {lead}
Iterator over parsed Reuters SGML files.

## all_classes {lead}
We learn a binary classification between the "acq" class and all the others.
"acq" was chosen as it is more or less evenly distributed in the Reuters
files. For other datasets, one should take care of creating a test set with
a realistic portion of positive instances.

## partial_fit_classifiers {lead}
Here are some classifiers that support the `partial_fit` method

## get_minibatch {doc}
Extract a minibatch of examples, return a tuple X_text, y.

    Note: size is before excluding invalid docs with no topics assigned.

    

## iter_minibatches {doc}
Generator of minibatches.

## test_stats {lead}
test data statistics

## n_test_documents {lead}
First we hold out a number of examples to estimate accuracy

## progress {doc}
Report progress information, return a string.

## <module>#call:get_minibatch/arg:data_stream {post}
Discard test set

## minibatch_size {lead}
We will feed the classifier with mini-batches of 1000 documents; this means
we have at most 1000 docs in memory at any time.  The smaller the document
batch, the bigger the relative overhead of the partial fit methods.

## minibatch_iterators {lead}
Create the data_stream that parses Reuters SGML files and iterates on
documents as a stream.

## <module>#for:i, (X_train_text, y_train) in enumerate(minibatch_iterators) {lead}
Main loop : iterate on mini-batches of examples

## <module>#for:i, (X_train_text, y_train) in enumerate(minibatch_iterators)/for:cls_name, cls in partial_fit_classifiers.items()/call:cls.partial_fit {lead}
update estimator with examples in the current mini-batch

## <module>#for:i, (X_train_text, y_train) in enumerate(minibatch_iterators)/for:cls_name, cls in partial_fit_classifiers.items()/assign:cls_stats[cls_name]['total_fit_time'] {lead}
accumulate test accuracy stats

## plot_accuracy {lead}
\##############################################################################
Plot results
------------

## plot_accuracy {doc}
Plot accuracy as a function of x.

## <module>#call:plt.figure~1 {lead}
Plot accuracy evolution

## <module>#for:_, stats in sorted(cls_stats.items())~1/assign:accuracy, n_examples {lead}
Plot accuracy evolution with #examples

## <module>#for:_, stats in sorted(cls_stats.items())~2/assign:accuracy, runtime {lead}
Plot accuracy evolution with runtime

## <module>#call:plt.figure~3 {lead}
Plot fitting times

## autolabel {doc}
attach some text vi autolabel on rectangles.

## <module>#call:plt.figure~4 {lead}
Plot prediction times
