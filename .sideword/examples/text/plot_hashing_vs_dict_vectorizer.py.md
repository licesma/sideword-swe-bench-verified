---
style: plain
---

## <module> {doc}

===========================================
FeatureHasher and DictVectorizer Comparison
===========================================

Compares FeatureHasher and DictVectorizer by using both to vectorize
text documents.

The example demonstrates syntax and speed only; it doesn't actually do
anything useful with the extracted vectors. See the example scripts
{document_classification_20newsgroups,clustering}.py for actual learning
on text documents.

A discrepancy between the number of terms reported for DictVectorizer and
for FeatureHasher is to be expected due to hash collisions.


## <module>#import:collections {lead}
Author: Lars Buitinck
License: BSD 3 clause

## n_nonzero_columns {doc}
Returns the number of non-zero columns in a CSR matrix X.

## tokens {doc}
Extract tokens from doc.

    This uses a simple regex to break strings into tokens. For a more
    principled approach, see CountVectorizer or TfidfVectorizer.
    

## token_freqs {doc}
Extract a dict mapping tokens from doc to their frequencies.

## categories {post}
Uncomment the following line to use a larger set (11k+ documents)
categories = None
