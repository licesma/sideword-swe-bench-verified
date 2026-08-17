---
style: numpy
---

## <module> {lead}
Authors: Olivier Grisel <olivier.grisel@ensta.org>
         Mathieu Blondel <mathieu@mblondel.org>
         Lars Buitinck
         Robert Layton <robertlayton@gmail.com>
         Jochen Wersdörfer <jochen@wersdoerfer.de>
         Roman Sinayev <roman.sinayev@gmail.com>

License: BSD 3 clause

## <module> {doc}

The :mod:`sklearn.feature_extraction.text` submodule gathers utilities to
build feature vectors from text documents.


## _preprocess {doc}
Chain together an optional series of text preprocessing steps to
    apply to a document.

    Parameters
    ----------
    doc: str
        The string to preprocess
    accent_function: callable
        Function for handling accented characters. Common strategies include
        normalizing and removing.
    lower: bool
        Whether to use str.lower to lowercase all fo the text

    Returns
    -------
    doc: str
        preprocessed string
    

## _analyze {doc}
Chain together an optional series of text processing steps to go from
    a single document to ngrams, with or without tokenizing or preprocessing.

    If analyzer is used, only the decoder argument is used, as the analyzer is
    intended to replace the preprocessor, tokenizer, and ngrams steps.

    Parameters
    ----------
    analyzer: callable
    tokenizer: callable
    ngrams: callable
    preprocessor: callable
    decoder: callable
    stop_words: list

    Returns
    -------
    ngrams: list
        A sequence of tokens, possibly with pairs, triples, etc.
    

## strip_accents_unicode {doc}
Transform accentuated unicode symbols into their simple counterpart

    Warning: the python-level loop and join operations make this
    implementation 20 times slower than the strip_accents_ascii basic
    normalization.

    Parameters
    ----------
    s : string
        The string to strip

    See also
    --------
    strip_accents_ascii
        Remove accentuated char for any unicode symbol that has a direct
        ASCII equivalent.
    

## strip_accents_ascii {doc}
Transform accentuated unicode symbols into ascii or nothing

    Warning: this solution is only suited for languages that have a direct
    transliteration to ASCII symbols.

    Parameters
    ----------
    s : string
        The string to strip

    See also
    --------
    strip_accents_unicode
        Remove accentuated char for any unicode symbol.
    

## strip_tags {doc}
Basic regexp based HTML / XML tag stripper function

    For serious HTML/XML preprocessing you should rather use an external
    library such as lxml or BeautifulSoup.

    Parameters
    ----------
    s : string
        The string to strip
    

## _check_stop_list#if:stop == "english"/else {trail}
assume it's a collection

## VectorizerMixin {doc}
Provides common code for text vectorizers (tokenization logic).

## VectorizerMixin.decode {doc}
Decode the input into a string of unicode symbols

        The decoding strategy depends on the vectorizer parameters.

        Parameters
        ----------
        doc : string
            The string to decode
        

## VectorizerMixin._word_ngrams {doc}
Turn tokens into a sequence of n-grams after stop words filtering

## VectorizerMixin._word_ngrams#if:stop_words is not None {lead}
handle stop words

## VectorizerMixin._word_ngrams#assign:min_n, max_n {lead}
handle token n-grams

## VectorizerMixin._word_ngrams#if:max_n != 1/if:min_n == 1/assign:tokens {lead}
no need to do any slicing for unigrams
just iterate through the original tokens

## VectorizerMixin._word_ngrams#if:max_n != 1/assign:tokens_append {lead}
bind method outside of loop to reduce overhead

## VectorizerMixin._char_ngrams {doc}
Tokenize text_document into a sequence of character n-grams

## VectorizerMixin._char_ngrams#assign:text_document {lead}
normalize white spaces

## VectorizerMixin._char_ngrams#if:min_n == 1/assign:ngrams {lead}
no need to do any slicing for unigrams
iterate through the string

## VectorizerMixin._char_ngrams#assign:ngrams_append {lead}
bind method outside of loop to reduce overhead

## VectorizerMixin._char_wb_ngrams {doc}
Whitespace sensitive char-n-gram tokenization.

        Tokenize text_document into a sequence of character n-grams
        operating only inside word boundaries. n-grams at the edges
        of words are padded with space.

## VectorizerMixin._char_wb_ngrams#assign:text_document {lead}
normalize white spaces

## VectorizerMixin._char_wb_ngrams#assign:ngrams_append {lead}
bind method outside of loop to reduce overhead

## VectorizerMixin._char_wb_ngrams#for:w in text_document.split()/for:n in range(min_n, max_n + 1)/if:offset == 0 {trail}
count a short word (w_len < n) only once

## VectorizerMixin.build_preprocessor {doc}
Return a function to preprocess the text before tokenization

## VectorizerMixin.build_preprocessor#if:not self.strip_accents {lead}
accent stripping

## VectorizerMixin.build_tokenizer {doc}
Return a function that splits a string into a sequence of tokens

## VectorizerMixin.get_stop_words {doc}
Build or fetch the effective stop words list

## VectorizerMixin._check_stop_words_consistency {doc}
Check if stop words are consistent

        Returns
        -------
        is_consistent : True if stop words are consistent with the preprocessor
                        and tokenizer, False if they are not, None if the check
                        was previously performed, "error" if it could not be
                        performed (e.g. because of the use of a custom
                        preprocessor / tokenizer)
        

## VectorizerMixin._check_stop_words_consistency#if:id(self.stop_words) == getattr(self, '_stop_words_id', None)/return {lead}
Stop words are were previously validated

## VectorizerMixin._check_stop_words_consistency#try {lead}
NB: stop_words is validated, unlike self.stop_words

## VectorizerMixin._check_stop_words_consistency#try/except:Exception/assign:self._stop_words_id {lead}
Failed to check stop words consistency (e.g. because a custom
preprocessor or tokenizer was used)

## VectorizerMixin._validate_custom_analyzer#import:tempfile {lead}
This is to check if the given custom analyzer expects file or a
filename instead of data.
Behavior changed in v0.21, function could be removed in v0.23

## VectorizerMixin._validate_custom_analyzer#with:tempfile.NamedTemporaryFile() {post}
now we're sure fname doesn't exist

## VectorizerMixin.build_analyzer {doc}
Return a callable that handles preprocessing, tokenization

        and n-grams generation.
        

## VectorizerMixin._check_vocabulary {doc}
Check if vocabulary is empty or missing (not fitted)

## VectorizerMixin._validate_params {doc}
Check validity of ngram_range parameter

## HashingVectorizer.partial_fit {doc}
Does nothing: this transformer is stateless.

        This method is just there to mark the fact that this transformer
        can work in a streaming setup.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            Training data.
        

## HashingVectorizer.fit {doc}
Does nothing: this transformer is stateless.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            Training data.
        

## HashingVectorizer.fit#if:isinstance(X, str) {lead}
triggers a parameter validation

## HashingVectorizer.transform {doc}
Transform a sequence of documents to a document-term matrix.

        Parameters
        ----------
        X : iterable over raw text documents, length = n_samples
            Samples. Each sample must be a text document (either bytes or
            unicode strings, file name or file object depending on the
            constructor argument) which will be tokenized and hashed.

        Returns
        -------
        X : scipy.sparse matrix, shape = (n_samples, self.n_features)
            Document-term matrix.
        

## HashingVectorizer.fit_transform {doc}
Transform a sequence of documents to a document-term matrix.

        Parameters
        ----------
        X : iterable over raw text documents, length = n_samples
            Samples. Each sample must be a text document (either bytes or
            unicode strings, file name or file object depending on the
            constructor argument) which will be tokenized and hashed.
        y : any
            Ignored. This parameter exists only for compatibility with
            sklearn.pipeline.Pipeline.

        Returns
        -------
        X : scipy.sparse matrix, shape = (n_samples, self.n_features)
            Document-term matrix.
        

## _document_frequency {doc}
Count the number of non-zero values for each feature in sparse X.

## CountVectorizer._sort_features {doc}
Sort features by name

        Returns a reordered matrix and modifies the vocabulary in place
        

## CountVectorizer._limit_features {doc}
Remove too rare or too common features.

        Prune features that are non zero in more samples than high or less
        documents than low, modifying the vocabulary, and restricting it to
        at most the limit most frequent.

        This does not prune samples with zero features.
        

## CountVectorizer._limit_features#assign:dfs {lead}
Calculate a mask based on document frequencies

## CountVectorizer._limit_features#assign:new_indices {trail}
maps old indices to new

## CountVectorizer._count_vocab {doc}
Create sparse feature matrix, and vocabulary where fixed_vocab=False
        

## CountVectorizer._count_vocab#if:fixed_vocab/else/assign:vocabulary {lead}
Add a new value when a new vocabulary item is seen

## CountVectorizer._count_vocab#for:doc in raw_documents/for:feature in analyze(doc)/try/except:KeyError/continue {lead}
Ignore out-of-vocabulary items for fixed_vocab=True

## CountVectorizer._count_vocab#if:not fixed_vocab/assign:vocabulary {lead}
disable defaultdict behaviour

## CountVectorizer._count_vocab#if:indptr[-1] > 2147483648 {trail}
= 2**31 - 1

## CountVectorizer.fit {doc}
Learn a vocabulary dictionary of all tokens in the raw documents.

        Parameters
        ----------
        raw_documents : iterable
            An iterable which yields either str, unicode or file objects.

        Returns
        -------
        self
        

## CountVectorizer.fit_transform {doc}
Learn the vocabulary dictionary and return term-document matrix.

        This is equivalent to fit followed by transform, but more efficiently
        implemented.

        Parameters
        ----------
        raw_documents : iterable
            An iterable which yields either str, unicode or file objects.

        Returns
        -------
        X : array, [n_samples, n_features]
            Document-term matrix.
        

## CountVectorizer.fit_transform#if:isinstance(raw_documents, str) {lead}
We intentionally don't call the transform method to make
fit_transform overridable without unwanted side effects in
TfidfVectorizer.

## CountVectorizer.transform {doc}
Transform documents to document-term matrix.

        Extract token counts out of raw text documents using the vocabulary
        fitted with fit or the one provided to the constructor.

        Parameters
        ----------
        raw_documents : iterable
            An iterable which yields either str, unicode or file objects.

        Returns
        -------
        X : sparse matrix, [n_samples, n_features]
            Document-term matrix.
        

## CountVectorizer.transform#assign:_, X {lead}
use the same matrix-building strategy as fit_transform

## CountVectorizer.inverse_transform {doc}
Return terms per document with nonzero entries in X.

        Parameters
        ----------
        X : {array, sparse matrix}, shape = [n_samples, n_features]

        Returns
        -------
        X_inv : list of arrays, len = n_samples
            List of arrays of terms.
        

## CountVectorizer.inverse_transform#if:sp.issparse(X)/assign:X {lead}
We need CSR format for fast row manipulations.

## CountVectorizer.inverse_transform#if:sp.issparse(X)/else/assign:X {lead}
We need to convert X to a matrix, so that the indexing
returns 2D objects

## CountVectorizer.get_feature_names {doc}
Array mapping from feature integer indices to feature name

## _make_int_array {doc}
Construct an array.array of a type suitable for scipy.sparse indices.

## TfidfTransformer {doc}
Transform a count matrix to a normalized tf or tf-idf representation

    Tf means term-frequency while tf-idf means term-frequency times inverse
    document-frequency. This is a common term weighting scheme in information
    retrieval, that has also found good use in document classification.

    The goal of using tf-idf instead of the raw frequencies of occurrence of a
    token in a given document is to scale down the impact of tokens that occur
    very frequently in a given corpus and that are hence empirically less
    informative than features that occur in a small fraction of the training
    corpus.

    The formula that is used to compute the tf-idf for a term t of a document d
    in a document set is tf-idf(t, d) = tf(t, d) * idf(t), and the idf is
    computed as idf(t) = log [ n / df(t) ] + 1 (if ``smooth_idf=False``), where
    n is the total number of documents in the document set and df(t) is the
    document frequency of t; the document frequency is the number of documents
    in the document set that contain the term t. The effect of adding "1" to
    the idf in the equation above is that terms with zero idf, i.e., terms
    that occur in all documents in a training set, will not be entirely
    ignored.
    (Note that the idf formula above differs from the standard textbook
    notation that defines the idf as
    idf(t) = log [ n / (df(t) + 1) ]).

    If ``smooth_idf=True`` (the default), the constant "1" is added to the
    numerator and denominator of the idf as if an extra document was seen
    containing every term in the collection exactly once, which prevents
    zero divisions: idf(d, t) = log [ (1 + n) / (1 + df(d, t)) ] + 1.

    Furthermore, the formulas used to compute tf and idf depend
    on parameter settings that correspond to the SMART notation used in IR
    as follows:

    Tf is "n" (natural) by default, "l" (logarithmic) when
    ``sublinear_tf=True``.
    Idf is "t" when use_idf is given, "n" (none) otherwise.
    Normalization is "c" (cosine) when ``norm='l2'``, "n" (none)
    when ``norm=None``.

    Read more in the :ref:`User Guide <text_feature_extraction>`.

    Parameters
    ----------
    norm : 'l1', 'l2' or None, optional (default='l2')
        Each output row will have unit norm, either:
        * 'l2': Sum of squares of vector elements is 1. The cosine
        similarity between two vectors is their dot product when l2 norm has
        been applied.
        * 'l1': Sum of absolute values of vector elements is 1.
        See :func:`preprocessing.normalize`

    use_idf : boolean (default=True)
        Enable inverse-document-frequency reweighting.

    smooth_idf : boolean (default=True)
        Smooth idf weights by adding one to document frequencies, as if an
        extra document was seen containing every term in the collection
        exactly once. Prevents zero divisions.

    sublinear_tf : boolean (default=False)
        Apply sublinear tf scaling, i.e. replace tf with 1 + log(tf).

    Attributes
    ----------
    idf_ : array, shape (n_features)
        The inverse document frequency (IDF) vector; only defined
        if  ``use_idf`` is True.

    References
    ----------

    .. [Yates2011] R. Baeza-Yates and B. Ribeiro-Neto (2011). Modern
                   Information Retrieval. Addison Wesley, pp. 68-74.

    .. [MRS2008] C.D. Manning, P. Raghavan and H. Schütze  (2008).
                   Introduction to Information Retrieval. Cambridge University
                   Press, pp. 118-120.
    

## TfidfTransformer.fit {doc}
Learn the idf vector (global term weights)

        Parameters
        ----------
        X : sparse matrix, [n_samples, n_features]
            a matrix of term/token counts
        

## TfidfTransformer.fit#if:self.use_idf/assign:df~3 {lead}
perform idf smoothing if required

## TfidfTransformer.fit#if:self.use_idf/assign:idf {lead}
log+1 instead of log makes sure terms with zero idf don't get
suppressed entirely.

## TfidfTransformer.transform {doc}
Transform a count matrix to a tf or tf-idf representation

        Parameters
        ----------
        X : sparse matrix, [n_samples, n_features]
            a matrix of term/token counts

        copy : boolean, default True
            Whether to copy X and operate on the copy or perform in-place
            operations.

        Returns
        -------
        vectors : sparse matrix, [n_samples, n_features]
        

## TfidfTransformer.transform#if:self.use_idf/assign:X {lead}
*= doesn't work

## TfidfTransformer.idf_~1#return {lead}
if _idf_diag is not set, this will raise an attribute error,
which means hasattr(self, "idf_") is False

## TfidfVectorizer.norm~1#decorator:property {lead}
Broadcast the TF-IDF parameters to the underlying transformer instance
for easy grid search and repr

## TfidfVectorizer.fit {doc}
Learn vocabulary and idf from training set.

        Parameters
        ----------
        raw_documents : iterable
            an iterable which yields either str, unicode or file objects

        Returns
        -------
        self : TfidfVectorizer
        

## TfidfVectorizer.fit_transform {doc}
Learn vocabulary and idf, return term-document matrix.

        This is equivalent to fit followed by transform, but more efficiently
        implemented.

        Parameters
        ----------
        raw_documents : iterable
            an iterable which yields either str, unicode or file objects

        Returns
        -------
        X : sparse matrix, [n_samples, n_features]
            Tf-idf-weighted document-term matrix.
        

## TfidfVectorizer.fit_transform#return {lead}
X is already a transformed view of raw_documents so
we set copy to False

## TfidfVectorizer.transform {doc}
Transform documents to document-term matrix.

        Uses the vocabulary and document frequencies (df) learned by fit (or
        fit_transform).

        Parameters
        ----------
        raw_documents : iterable
            an iterable which yields either str, unicode or file objects

        copy : boolean, default True
            Whether to copy X and operate on the copy or perform in-place
            operations.

            .. deprecated:: 0.22
               The `copy` parameter is unused and was deprecated in version
               0.22 and will be removed in 0.24. This parameter will be
               ignored.

        Returns
        -------
        X : sparse matrix, [n_samples, n_features]
            Tf-idf-weighted document-term matrix.
        

## TfidfVectorizer.transform#if:copy != "deprecated" {lead}
FIXME Remove copy parameter support in 0.24
