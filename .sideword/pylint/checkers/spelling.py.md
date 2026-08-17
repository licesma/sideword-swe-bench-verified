---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Checker for spelling errors in comments and docstrings.

## WordsWithDigitsFilter {doc}
Skips words with digits.

## WordsWithUnderscores {doc}
Skips words with underscores.

    They are probably function parameter names.
    

## RegExFilter {doc}
Parent class for filters using regular expressions.

    This filter skips any words the match the expression
    assigned to the class attribute ``_pattern``.

    

## CamelCasedWord {doc}
Filter skipping over camelCasedWords.
    This filter skips any words matching the following regular expression:

           ^([a-z]\w+[A-Z]+\w+)

    That is, any words that are camelCasedWords.
    

## SphinxDirectives {doc}
Filter skipping over Sphinx Directives.
    This filter skips any words matching the following regular expression:

           ^(:([a-z]+)){1,2}:`([^`]+)(`)?

    That is, for example, :class:`BaseQuery`
    

## SphinxDirectives._pattern {lead}
The final ` in the pattern is optional because enchant strips it out

## ForwardSlashChunker {doc}
This chunker allows splitting words like 'before/after' into 'before' and 'after'.

## _strip_code_flanked_in_backticks {doc}
Alter line so code flanked in back-ticks is ignored.

    Pyenchant automatically strips back-ticks when parsing tokens,
    so this cannot be done at the individual filter level.
    

## _strip_mypy_ignore_directive_rule {doc}
Alter line so mypy rule name is ignored.

    Pyenchant parses anything flanked by spaces as an individual token,
    so this cannot be done at the individual filter level.
    

## SpellingChecker {doc}
Check spelling in comments and docstrings.

## SpellingChecker.open#call:self.ignore_list.extend {lead}
"param" appears in docstring in param description and
"pylint" appears in comments in pylint pragmas.

## SpellingChecker._check_spelling#try/assign:initial_space {lead}
The mypy warning is caught by the except statement

## SpellingChecker._check_spelling#if:line.strip().startswith("#") and "docstring" not in msgid/for:iter_directive in self.ignore_comment_directive_list {lead}
A ``Filter`` cannot determine if the directive is at the beginning of a line,
  nor determine if a colon is present or not (``pyenchant`` strips trailing colons).
  So implementing this here.

## SpellingChecker._check_spelling#for:word, word_start_at in self.tokenizer(line.strip())/if:word in self.ignore_list or lower_cased_word in self.ignore_list {lead}
Skip words from ignore list.

## SpellingChecker._check_spelling#for:word, word_start_at in self.tokenizer(line.strip())/if:word.startswith(("u'", 'u"', "r'", 'r"')) and len(word) > 2 {lead}
Strip starting u' from unicode literals and r' from raw strings.

## SpellingChecker._check_spelling#for:word, word_start_at in self.tokenizer(line.strip())/try {lead}
If it is a known word, then continue.

## SpellingChecker._check_spelling#for:word, word_start_at in self.tokenizer(line.strip())/try/if:self.spelling_dict.check(lower_cased_word)/continue {lead}
The lower cased version of word passed spell checking

## SpellingChecker._check_spelling#for:word, word_start_at in self.tokenizer(line.strip())/try/if:self.spelling_dict.check(word) {lead}
If we reached this far, it means there was a spelling mistake.
Let's retry with the original work because 'unicode' is a
spelling mistake but 'Unicode' is not

## SpellingChecker._check_spelling#for:word, word_start_at in self.tokenizer(line.strip())/if:self.linter.config.spelling_store_unknown_words {lead}
Store word to private dict or raise a message.

## SpellingChecker._check_spelling#for:word, word_start_at in self.tokenizer(line.strip())/if:self.linter.config.spelling_store_unknown_words/else/assign:suggestions {lead}
Present up to N suggestions.

## SpellingChecker._check_spelling#for:word, word_start_at in self.tokenizer(line.strip())/if:self.linter.config.spelling_store_unknown_words/else/if:match/assign:col {lead}
Start position of second group in regex.

## SpellingChecker.process_tokens#for:(tok_type, token, (start_row, _), _, _) in tokens {lead}
Process tokens and look for comments.

## SpellingChecker.process_tokens#for:(tok_type, token, (start_row, _), _, _) in tokens/if:tok_type == tokenize.COMMENT/if:start_row == 1 and token.startswith("#!/")/continue {lead}
Skip shebang lines

## SpellingChecker.process_tokens#for:(tok_type, token, (start_row, _), _, _) in tokens/if:tok_type == tokenize.COMMENT/if:token.startswith("# pylint:")/continue {lead}
Skip pylint enable/disable comments

## SpellingChecker._check_docstring {doc}
Check the node has any spelling errors.

## SpellingChecker._check_docstring#for:idx, line in enumerate(node.doc_node.value.splitlines()) {lead}
Go through lines of docstring
