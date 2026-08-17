---
style: plain
---

## <module> {doc}

==============================================
Plot randomly generated multilabel dataset
==============================================

This illustrates the :func:`~sklearn.datasets.make_multilabel_classification`
dataset generator. Each sample consists of counts of two features (up to 50 in
total), which are differently distributed in each of two classes.

Points are labeled as follows, where Y means the class is present:

    =====  =====  =====  ======
      1      2      3    Color
    =====  =====  =====  ======
      Y      N      N    Red
      N      Y      N    Blue
      N      N      Y    Yellow
      Y      Y      N    Purple
      Y      N      Y    Orange
      Y      Y      N    Green
      Y      Y      Y    Brown
    =====  =====  =====  ======

A star marks the expected sample for each class; its size reflects the
probability of selecting that class label.

The left and right examples highlight the ``n_labels`` parameter:
more of the samples in the right plot have 2 or 3 labels.

Note that this two-dimensional example is very degenerate:
generally the number of features would be much greater than the
"document length", while here we have much larger documents than vocabulary.
Similarly, with ``n_classes > n_features``, it is much less likely that a
feature distinguishes a particular class.



## COLORS#arg:[ "!", "#FF3333", "#0198E1", "#BF5FFF", "#FCD116", "#FF7216", "#4DBD33", "#87421F", ]/item:"#FF3333" {trail}
red

## COLORS#arg:[ "!", "#FF3333", "#0198E1", "#BF5FFF", "#FCD116", "#FF7216", "#4DBD33", "#87421F", ]/item:"#0198E1" {trail}
blue

## COLORS#arg:[ "!", "#FF3333", "#0198E1", "#BF5FFF", "#FCD116", "#FF7216", "#4DBD33", "#87421F", ]/item:"#BF5FFF" {trail}
purple

## COLORS#arg:[ "!", "#FF3333", "#0198E1", "#BF5FFF", "#FCD116", "#FF7216", "#4DBD33", "#87421F", ]/item:"#FCD116" {trail}
yellow

## COLORS#arg:[ "!", "#FF3333", "#0198E1", "#BF5FFF", "#FCD116", "#FF7216", "#4DBD33", "#87421F", ]/item:"#FF7216" {trail}
orange

## COLORS#arg:[ "!", "#FF3333", "#0198E1", "#BF5FFF", "#FCD116", "#FF7216", "#4DBD33", "#87421F", ]/item:"#4DBD33" {trail}
green

## COLORS#arg:[ "!", "#FF3333", "#0198E1", "#BF5FFF", "#FCD116", "#FF7216", "#4DBD33", "#87421F", ]/item:"#87421F" {trail}
brown

## RANDOM_SEED {lead}
Use same random seed for multiple calls to make_multilabel_classification to
ensure same distributions
