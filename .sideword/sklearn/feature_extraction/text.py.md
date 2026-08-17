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
    accent_function: callable, default=None
        Function for handling accented characters. Common strategies include
        normalizing and removing.
    lower: bool, default=False
        Whether to use str.lower to lowercase all of the text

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
    analyzer: callable, default=None
    tokenizer: callable, default=None
    ngrams: callable, default=None
    preprocessor: callable, default=None
    decoder: callable, default=None
    stop_words: list, default=None

    Returns
    -------
    ngrams: list
        A sequence of tokens, possibly with pairs, triples, etc.
    

## strip_accents_unicode {doc}
Transform accentuated unicode symbols into their simple counterpart.

    Warning: the python-level loop and join operations make this
    implementation 20 times slower than the strip_accents_ascii basic
    normalization.

    Parameters
    ----------
    s : str
        The string to strip.

    Returns
    -------
    s : str
        The stripped string.

    See Also
    --------
    strip_accents_ascii : Remove accentuated char for any unicode symbol that
        has a direct ASCII equivalent.
    

## strip_accents_unicode#try/call:s.encode {lead}
If `s` is ASCII-compatible, then it does not contain any accented
characters and we can avoid an expensive list comprehension

## strip_accents_ascii {doc}
Transform accentuated unicode symbols into ascii or nothing.

    Warning: this solution is only suited for languages that have a direct
    transliteration to ASCII symbols.

    Parameters
    ----------
    s : str
        The string to strip.

    Returns
    -------
    s : str
        The stripped string.

    See Also
    --------
    strip_accents_unicode : Remove accentuated char for any unicode symbol.
    

## strip_tags {doc}
Basic regexp based HTML / XML tag stripper function.

    For serious HTML/XML preprocessing you should rather use an external
    library such as lxml or BeautifulSoup.

    Parameters
    ----------
    s : str
        The string to strip.

    Returns
    -------
    s : str
        The stripped string.
    

## _check_stop_list#if:stop == "english"/else {trail}
assume it's a collection

## _VectorizerMixin {doc}
Provides common code for text vectorizers (tokenization logic).

## _VectorizerMixin.decode {doc}
Decode the input into a string of unicode symbols.

        The decoding strategy depends on the vectorizer parameters.

        Parameters
        ----------
        doc : bytes or str
            The string to decode.

        Returns
        -------
        doc: str
            A string of unicode symbols.
        

## _VectorizerMixin._word_ngrams {doc}
Turn tokens into a sequence of n-grams after stop words filtering

## _VectorizerMixin._word_ngrams#if:stop_words is not None {lead}
handle stop words

## _VectorizerMixin._word_ngrams#assign:min_n, max_n {lead}
handle token n-grams

## _VectorizerMixin._word_ngrams#if:max_n != 1/if:min_n == 1/assign:tokens {lead}
no need to do any slicing for unigrams
just iterate through the original tokens

## _VectorizerMixin._word_ngrams#if:max_n != 1/assign:tokens_append {lead}
bind method outside of loop to reduce overhead

## _VectorizerMixin._char_ngrams {doc}
Tokenize text_document into a sequence of character n-grams

## _VectorizerMixin._char_ngrams#assign:text_document {lead}
normalize white spaces

## _VectorizerMixin._char_ngrams#if:min_n == 1/assign:ngrams {lead}
no need to do any slicing for unigrams
iterate through the string

## _VectorizerMixin._char_ngrams#assign:ngrams_append {lead}
bind method outside of loop to reduce overhead

## _VectorizerMixin._char_wb_ngrams {doc}
Whitespace sensitive char-n-gram tokenization.

        Tokenize text_document into a sequence of character n-grams
        operating only inside word boundaries. n-grams at the edges
        of words are padded with space.

## _VectorizerMixin._char_wb_ngrams#assign:text_document {lead}
normalize white spaces

## _VectorizerMixin._char_wb_ngrams#assign:ngrams_append {lead}
bind method outside of loop to reduce overhead

## _VectorizerMixin._char_wb_ngrams#for:w in text_document.split()/for:n in range(min_n, max_n + 1)/if:offset == 0 {trail}
count a short word (w_len < n) only once

## _VectorizerMixin.build_preprocessor {doc}
Return a function to preprocess the text before tokenization.

        Returns
        -------
        preprocessor: callable
              A function to preprocess the text before tokenization.
        

## _VectorizerMixin.build_preprocessor#if:not self.strip_accents {lead}
accent stripping

## _VectorizerMixin.build_tokenizer {doc}
Return a function that splits a string into a sequence of tokens.

        Returns
        -------
        tokenizer: callable
              A function to split a string into a sequence of tokens.
        

## _VectorizerMixin.get_stop_words {doc}
Build or fetch the effective stop words list.

        Returns
        -------
        stop_words: list or None
                A list of stop words.
        

## _VectorizerMixin._check_stop_words_consistency {doc}
Check if stop words are consistent

        Returns
        -------
        is_consistent : True if stop words are consistent with the preprocessor
                        and tokenizer, False if they are not, None if the check
                        was previously performed, "error" if it could not be
                        performed (e.g. because of the use of a custom
                        preprocessor / tokenizer)
        

## _VectorizerMixin._check_stop_words_consistency#if:id(self.stop_words) == getattr(self, "_stop_words_id", None)/return {lead}
Stop words are were previously validated

## _VectorizerMixin._check_stop_words_consistency#try {lead}
NB: stop_words is validated, unlike self.stop_words

## _VectorizerMixin._check_stop_words_consistency#try/except:Exception/assign:self._stop_words_id {lead}
Failed to check stop words consistency (e.g. because a custom
preprocessor or tokenizer was used)

## _VectorizerMixin.build_analyzer {doc}
Return a callable to process input data.

        The callable handles preprocessing, tokenization, and n-grams generation.

        Returns
        -------
        analyzer: callable
            A function to handle preprocessing, tokenization
            and n-grams generation.
        

## _VectorizerMixin._check_vocabulary {doc}
Check if vocabulary is empty or missing (not fitted)

## _VectorizerMixin._validate_ngram_range {doc}
Check validity of ngram_range parameter

## HashingVectorizer._parameter_constraints#key:dtype {trail}
delegate to numpy

## HashingVectorizer.partial_fit {doc}
Only validates estimator's parameters.

        This method allows to: (i) validate the estimator's parameters and
        (ii) be consistent with the scikit-learn transformer API.

        Parameters
        ----------
        X : ndarray of shape [n_samples, n_features]
            Training data.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            HashingVectorizer instance.
        

## HashingVectorizer.partial_fit#call:self._validate_params {lead}
TODO: only validate during the first call

## HashingVectorizer.fit {doc}
Only validates estimator's parameters.

        This method allows to: (i) validate the estimator's parameters and
        (ii) be consistent with the scikit-learn transformer API.

        Parameters
        ----------
        X : ndarray of shape [n_samples, n_features]
            Training data.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            HashingVectorizer instance.
        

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
        X : sparse matrix of shape (n_samples, n_features)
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
        X : sparse matrix of shape (n_samples, n_features)
            Document-term matrix.
        

## _document_frequency {doc}
Count the number of non-zero values for each feature in sparse X.

## CountVectorizer._parameter_constraints#key:dtype {trail}
delegate to numpy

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

## CountVectorizer._count_vocab#if:indptr[-1] > np.iinfo(np.int32).max {trail}
= 2**31 - 1

## CountVectorizer.fit {doc}
Learn a vocabulary dictionary of all tokens in the raw documents.

        Parameters
        ----------
        raw_documents : iterable
            An iterable which generates either str, unicode or file objects.

        y : None
            This parameter is ignored.

        Returns
        -------
        self : object
            Fitted vectorizer.
        

## CountVectorizer.fit_transform {doc}
Learn the vocabulary dictionary and return document-term matrix.

        This is equivalent to fit followed by transform, but more efficiently
        implemented.

        Parameters
        ----------
        raw_documents : iterable
            An iterable which generates either str, unicode or file objects.

        y : None
            This parameter is ignored.

        Returns
        -------
        X : array of shape (n_samples, n_features)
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
            An iterable which generates either str, unicode or file objects.

        Returns
        -------
        X : sparse matrix of shape (n_samples, n_features)
            Document-term matrix.
        

## CountVectorizer.transform#assign:_, X {lead}
use the same matrix-building strategy as fit_transform

## CountVectorizer.inverse_transform {doc}
Return terms per document with nonzero entries in X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Document-term matrix.

        Returns
        -------
        X_inv : list of arrays of shape (n_samples,)
            List of arrays of terms.
        

## CountVectorizer.inverse_transform#assign:X {lead}
We need CSR format for fast row manipulations.

## CountVectorizer.get_feature_names_out {doc}
Get output feature names for transformation.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Not used, present here for API consistency by convention.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## _make_int_array {doc}
Construct an array.array of a type suitable for scipy.sparse indices.

## TfidfTransformer.fit {doc}
Learn the idf vector (global term weights).

        Parameters
        ----------
        X : sparse matrix of shape n_samples, n_features)
            A matrix of term/token counts.

        y : None
            This parameter is not needed to compute tf-idf.

        Returns
        -------
        self : object
            Fitted transformer.
        

## TfidfTransformer.fit#assign:X {lead}
large sparse data is not supported for 32bit platforms because
_document_frequency uses np.bincount which works on arrays of
dtype NPY_INTP which is int32 for 32bit platforms. See #20923

## TfidfTransformer.fit#if:self.use_idf/assign:df~3 {lead}
perform idf smoothing if required

## TfidfTransformer.fit#if:self.use_idf/assign:idf {lead}
log+1 instead of log makes sure terms with zero idf don't get
suppressed entirely.

## TfidfTransformer.transform {doc}
Transform a count matrix to a tf or tf-idf representation.

        Parameters
        ----------
        X : sparse matrix of (n_samples, n_features)
            A matrix of term/token counts.

        copy : bool, default=True
            Whether to copy X and operate on the copy or perform in-place
            operations.

        Returns
        -------
        vectors : sparse matrix of shape (n_samples, n_features)
            Tf-idf-weighted document-term matrix.
        

## TfidfTransformer.transform#if:self.use_idf/call:check_is_fitted {lead}
idf_ being a property, the automatic attributes detection
does not work as usual and we need to specify the attribute
name:

## TfidfTransformer.transform#if:self.use_idf/assign:X {lead}
*= doesn't work

## TfidfTransformer.idf_~1 {doc}
Inverse document frequency vector, only defined if `use_idf=True`.

        Returns
        -------
        ndarray of shape (n_features,)
        

## TfidfTransformer.idf_~1#return {lead}
if _idf_diag is not set, this will raise an attribute error,
which means hasattr(self, "idf_") is False

## TfidfVectorizer.idf_~1#decorator:property {lead}
Broadcast the TF-IDF parameters to the underlying transformer instance
for easy grid search and repr

## TfidfVectorizer.idf_~1 {doc}
Inverse document frequency vector, only defined if `use_idf=True`.

        Returns
        -------
        ndarray of shape (n_features,)
        

## TfidfVectorizer._tfidf {lead}
We should support transferring `idf_` from another `TfidfTransformer`
and therefore, we need to create the transformer instance it does not
exist yet.

## TfidfVectorizer.fit {doc}
Learn vocabulary and idf from training set.

        Parameters
        ----------
        raw_documents : iterable
            An iterable which generates either str, unicode or file objects.

        y : None
            This parameter is not needed to compute tfidf.

        Returns
        -------
        self : object
            Fitted vectorizer.
        

## TfidfVectorizer.fit_transform {doc}
Learn vocabulary and idf, return document-term matrix.

        This is equivalent to fit followed by transform, but more efficiently
        implemented.

        Parameters
        ----------
        raw_documents : iterable
            An iterable which generates either str, unicode or file objects.

        y : None
            This parameter is ignored.

        Returns
        -------
        X : sparse matrix of (n_samples, n_features)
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
            An iterable which generates either str, unicode or file objects.

        Returns
        -------
        X : sparse matrix of (n_samples, n_features)
            Tf-idf-weighted document-term matrix.
        
