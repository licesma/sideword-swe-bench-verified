---
style: plain
---

## <module> {doc}

    sphinx.util.stemmer.porter
    ~~~~~~~~~~~~~~~~~~~~~~~~~~

    Porter Stemming Algorithm

    This is the Porter stemming algorithm, ported to Python from the
    version coded up in ANSI C by the author. It may be be regarded
    as canonical, in that it follows the algorithm presented in

    Porter, 1980, An algorithm for suffix stripping, Program, Vol. 14,
    no. 3, pp 130-137,

    only differing from it at the points maked --DEPARTURE-- below.

    See also https://tartarus.org/martin/PorterStemmer/

    The algorithm as described in the paper could be exactly replicated
    by adjusting the points of DEPARTURE, but this is barely necessary,
    because (a) the points of DEPARTURE are definitely improvements, and
    (b) no encoding of the Porter stemmer I have seen is anything like
    as exact as this version, even with the points of DEPARTURE!

    Release 1: January 2001

    :copyright: Copyright 2001 by Vivake Gupta <v@nano.com>.
    :license: Public Domain ("can be used free of charge for any purpose").


## PorterStemmer.__init__ {doc}
The main part of the stemming algorithm starts here.
        b is a buffer holding a word to be stemmed. The letters are in b[k0],
        b[k0+1] ... ending at b[k]. In fact k0 = 0 in this demo program. k is
        readjusted downwards as the stemming progresses. Zero termination is
        not in fact used in the algorithm.

        Note that only lower case sequences are stemmed. Forcing to lower case
        should be done before stem(...) is called.
        

## PorterStemmer.b {trail}
buffer for word to be stemmed

## PorterStemmer.j {trail}
j is a general offset into the string

## PorterStemmer.cons {doc}
cons(i) is TRUE <=> b[i] is a consonant.

## PorterStemmer.m {doc}
m() measures the number of consonant sequences between k0 and j.
        if c is a consonant sequence and v a vowel sequence, and <..>
        indicates arbitrary presence,

           <c><v>       gives 0
           <c>vc<v>     gives 1
           <c>vcvc<v>   gives 2
           <c>vcvcvc<v> gives 3
           ....
        

## PorterStemmer.vowelinstem {doc}
vowelinstem() is TRUE <=> k0,...j contains a vowel

## PorterStemmer.doublec {doc}
doublec(j) is TRUE <=> j,(j-1) contain a double consonant.

## PorterStemmer.cvc {doc}
cvc(i) is TRUE <=> i-2,i-1,i has the form
             consonant - vowel - consonant
        and also if the second c is not w,x or y. this is used when trying to
        restore an e at the end of a short  e.g.

           cav(e), lov(e), hop(e), crim(e), but
           snow, box, tray.
        

## PorterStemmer.ends {doc}
ends(s) is TRUE <=> k0,...k ends with the string s.

## PorterStemmer.ends#if:s[length - 1] != self.b[self.k] {trail}
tiny speed-up

## PorterStemmer.setto {doc}
setto(s) sets (j+1),...k to the characters in the string s,
        readjusting k.

## PorterStemmer.r {doc}
r(s) is used further down.

## PorterStemmer.step1ab {doc}
step1ab() gets rid of plurals and -ed or -ing. e.g.

           caresses  ->  caress
           ponies    ->  poni
           ties      ->  ti
           caress    ->  caress
           cats      ->  cat

           feed      ->  feed
           agreed    ->  agree
           disabled  ->  disable

           matting   ->  mat
           mating    ->  mate
           meeting   ->  meet
           milling   ->  mill
           messing   ->  mess

           meetings  ->  meet
        

## PorterStemmer.step1c {doc}
step1c() turns terminal y to i when there is another vowel in
        the stem.

## PorterStemmer.step2 {doc}
step2() maps double suffices to single ones.
        so -ization ( = -ize plus -ation) maps to -ize etc. note that the
        string before the suffix must give m() > 0.
        

## PorterStemmer.step2#if:self.b[self.k - 1] == 'a'/elif:self.b[self.k - 1] == 'l'/if:self.ends("bli")/call:self.r/arg:"ble" {trail}
--DEPARTURE--

## PorterStemmer.step2#if:self.b[self.k - 1] == 'a'/elif:self.b[self.k - 1] == 'l'/if:self.ends("bli")/elif:self.ends("alli") {lead}
To match the published algorithm, replace this phrase with
  if self.ends("abli"):      self.r("able")

## PorterStemmer.step2#if:self.b[self.k - 1] == 'a'/elif:self.b[self.k - 1] == 'g' {trail}
--DEPARTURE--

## PorterStemmer.step2#if:self.b[self.k - 1] == 'a'/elif:self.b[self.k - 1] == 'g' {post}
To match the published algorithm, delete this phrase

## PorterStemmer.step3 {doc}
step3() dels with -ic-, -full, -ness etc. similar strategy
        to step2.

## PorterStemmer.step4 {doc}
step4() takes off -ant, -ence etc., in context <c>vcvc<v>.

## PorterStemmer.step4#if:self.b[self.k - 1] == 'a'/elif:self.b[self.k - 1] == 'o'/if:self.ends("ion") and (self.b[self.j] == 's' or self.b[self.j] == 't')/else {lead}
takes care of -ous

## PorterStemmer.step5 {doc}
step5() removes a final -e if m() > 1, and changes -ll to -l if
        m() > 1.
        

## PorterStemmer.stem {doc}
In stem(p,i,j), p is a char pointer, and the string to be stemmed
        is from p[i] to p[j] inclusive. Typically i is zero and j is the
        offset to the last character of a string, (p[j+1] == '\0'). The
        stemmer adjusts the characters p[i] ... p[j] and returns the new
        end-point of the string, k. Stemming never increases word length, so
        i <= k <= j. To turn the stemmer into a module, declare 'stem' as
        extern, and delete the remainder of this file.
        

## PorterStemmer.stem#assign:self.b {lead}
copy the parameters into statics

## PorterStemmer.stem#if:self.k <= self.k0 + 1/return {trail}
--DEPARTURE--

## PorterStemmer.stem#call:self.step1ab {lead}
With this line, strings of length 1 or 2 don't go through the
stemming process, although no mention is made of this in the
published algorithm. Remove the line to match the published
algorithm.
