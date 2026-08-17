---
style: plain
---

## <module> {doc}

    sphinx.search
    ~~~~~~~~~~~~~

    Create a full-text search index for offline search.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## SearchLanguage {doc}

    This class is the base class for search natural language preprocessors.  If
    you want to add support for a new language, you should override the methods
    of this class.

    You should override `lang` class property too (e.g. 'en', 'fr' and so on).

    .. attribute:: stopwords

       This is a set of stop words of the target language.  Default `stopwords`
       is empty.  This word is used for building index and embedded in JS.

    .. attribute:: js_splitter_code

       Return splitter funcion of JavaScript version.  The function should be
       named as ``splitQuery``.  And it should take a string and return list of
       strings.

       .. versionadded:: 3.0

    .. attribute:: js_stemmer_code

       Return stemmer class of JavaScript version.  This class' name should be
       ``Stemmer`` and this class must have ``stemWord`` method.  This string is
       embedded as-is in searchtools.js.

       This class is used to preprocess search word which Sphinx HTML readers
       type, before searching index. Default implementation does nothing.
    

## SearchLanguage.init {doc}

        Initialize the class with the options the user has given.
        

## SearchLanguage.split {doc}

        This method splits a sentence into words.  Default splitter splits input
        at white spaces, which should be enough for most languages except CJK
        languages.
        

## SearchLanguage.stem {doc}

        This method implements stemming algorithm of the Python version.

        Default implementation does nothing.  You should implement this if the
        language has any stemming rules.

        This class is used to preprocess search words before registering them in
        the search index.  The stemming of the Python version and the JS version
        (given in the js_stemmer_code attribute) must be compatible.
        

## SearchLanguage.word_filter {doc}

        Return true if the target word should be registered in the search index.
        This method is called after stemming.
        

## <module>#import:sphinx.search.en {lead}
SearchEnglish imported after SearchLanguage is defined due to circular import

## parse_stop_word {doc}

    parse snowball style word list like this:

    * http://snowball.tartarus.org/algorithms/finnish/stop.txt
    

## parse_stop_word#for:line in source.splitlines()/assign:line/arg:'|' {trail}
remove comment

## languages {lead}
maps language name to module.class or directly a class

## _JavaScriptIndex {doc}

    The search index as javascript file that calls a function
    on the documentation search object to register the index.
    

## WordCollector {doc}

    A special visitor that collects words for the `IndexBuilder`.
    

## WordCollector.is_meta_keywords#if:isinstance(node, addnodes.meta) and node.get('name') == 'keywords'/if:meta_lang is None {trail}
lang not specified

## WordCollector.is_meta_keywords#if:isinstance(node, addnodes.meta) and node.get('name') == 'keywords'/if:meta_lang is None/elif:meta_lang == self.lang.lang {trail}
matched to html_search_language

## WordCollector.dispatch_visit#if:isinstance(node, nodes.comment)/elif:isinstance(node, nodes.raw)/if:'html' in node.get('format', '').split()/assign:nodetext~1 {lead}
Some people might put content in raw HTML that should be searched,
so we just amateurishly strip HTML tags and index the remaining
content

## IndexBuilder {doc}

    Helper class that creates a searchindex based on the doctrees
    passed to the `feed` method.
    

## IndexBuilder._titles {post}
docname -> title

## IndexBuilder._filenames {post}
docname -> filename

## IndexBuilder._mapping {post}
stemmed word -> set(docname)

## IndexBuilder._title_mapping {post}
stemmed words in titles -> set(docname)

## IndexBuilder._stem_cache {post}
word -> stemmed word

## IndexBuilder._objtypes {post}
objtype -> index

## IndexBuilder._objnames {post}
objtype index -> (domain, type, objname (localized))

## IndexBuilder.__init__#assign:lang_class/arg:lang {post}
add language-specific SearchLanguage instance

## IndexBuilder.__init__#if:lang_class is None and '_' in lang {lead}
fallback; try again with language-code

## IndexBuilder.__init__#if:lang_class is None/else/assign:self.lang {lead}
it's directly a class (e.g. added by app.add_search_language)

## IndexBuilder.load {doc}
Reconstruct from frozen data.

## IndexBuilder.load#if:not isinstance(frozen, dict) or frozen.get('envversion') != self.env.version {lead}
if an old index is present, we treat it as not existing.

## IndexBuilder.load#assign:self._title_mapping/arg:frozen['titleterms'] {post}
no need to load keywords/objtypes

## IndexBuilder.dump {doc}
Dump the frozen index to a stream.

## IndexBuilder.get_objects#for:domainname, domain in sorted(self.env.domains.items())/for:fullname, dispname, type, docname, anchor, prio in sorted(domain.get_objects())/try/except:KeyError/if:otype/assign:onames[typeindex] {lead}
use str() to fire translation proxies

## IndexBuilder.freeze {doc}
Create a usable data structure for serializing.

## IndexBuilder.freeze#assign:objects/arg:fn2index {trail}
populates _objtypes

## IndexBuilder.prune {doc}
Remove data for all docnames not in the list.

## IndexBuilder.feed {doc}
Feed a doctree to the index.

## IndexBuilder.feed.stem {lead}
memoize self.lang.stem

## IndexBuilder.feed#for:word in visitor.found_title_words/if:_filter(stemmed_word)/elif:_filter(word) {trail}
stemmer must not remove words from search index

## IndexBuilder.feed#for:word in visitor.found_words/if:not _filter(stemmed_word) and _filter(word) {lead}
again, stemmer must not remove words from search index
