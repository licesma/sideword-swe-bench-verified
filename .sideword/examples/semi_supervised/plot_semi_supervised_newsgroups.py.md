---
style: plain
---

## <module> {doc}

================================================
Semi-supervised Classification on a Text Dataset
================================================

In this example, semi-supervised classifiers are trained on the 20 newsgroups
dataset (which will be automatically downloaded).

You can adjust the number of categories by giving their names to the dataset
loader or setting them to `None` to get all 20 of them.



## data {lead}
Loading dataset containing first five categories

## sdg_params {lead}
Parameters

## pipeline {lead}
Supervised Pipeline

## st_pipeline {lead}
SelfTraining Pipeline

## ls_pipeline {lead}
LabelSpreading Pipeline

## ls_pipeline#arg:[ ("vect", CountVectorizer(**vectorizer_params)), ("tfidf", TfidfTransformer()), ("toarray", FunctionTransformer(lambda x: x.toarray())), ("clf", LabelSpreading()), ]/item:("toarray", FunctionTransformer(lambda x: x.toarray())) {lead}
LabelSpreading does not support dense matrices

## y_mask {lead}
select a mask of 20% of the train dataset

## <module>#if:__name__ == "__main__"/assign:X_20, y_20 {lead}
X_20 and y_20 are the subset of the train dataset indicated by the mask

## <module>#if:__name__ == "__main__"/assign:y_train[~y_mask] {lead}
set the non-masked subset to be unlabeled
