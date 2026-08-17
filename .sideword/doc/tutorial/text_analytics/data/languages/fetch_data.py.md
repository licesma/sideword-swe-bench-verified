---
style: plain
---

## <module>#import:os {lead}
simple python script to collect text paragraphs from various languages on the
same topic namely the Wikipedia encyclopedia itself

## <module>#try/import:urllib2 {lead}
Python 2 compat

## <module>#try/except:ImportError/import:urllib.request {lead}
Python 3

## pages {lead}
   u'zh': u'http://zh.wikipedia.org/wiki/Wikipedia',

## <module>#for:lang, page in pages.items()/if:not os.path.exists(html_filename)/call:request.add_header {lead}
change the User Agent to avoid being blocked by Wikipedia
downloading a couple of articles should not be considered abusive

## <module>#for:lang, page in pages.items()/with:codecs.open(html_filename,'r','utf-8') {lead}
decode the payload explicitly as UTF-8 since lxml is confused for some
reason

## <module>#for:lang, page in pages.items()/for:p in tree.findall('//p')/if:len(content) < 100/continue {lead}
skip paragraphs that are too short - probably too noisy and not
representative of the actual language

## <module>#for:lang, page in pages.items()/for:p in tree.findall('//p')/if:lang in ('zh', 'ja') {lead}
split the paragraph into fake smaller paragraphs to make the
problem harder e.g. more similar to tweets

## <module>#for:lang, page in pages.items()/for:p in tree.findall('//p')/if:lang in ('zh', 'ja')/continue {lead}
FIXME: whitespace tokenizing does not work on chinese and japanese
