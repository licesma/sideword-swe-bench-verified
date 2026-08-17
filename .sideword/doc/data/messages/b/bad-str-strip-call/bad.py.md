---
style: plain
---

## <module>#call:"Hello World".strip/arg:"Hello" {trail}
[bad-str-strip-call]

## <module>#call:"abcbc def bacabc".strip {lead}
>>> ' World'

## <module>#call:"abcbc def bacabc".strip/arg:"abcbc " {trail}
[bad-str-strip-call]

## <module>#call:"abcbc def bacabc".strip/arg:"abcbc " {post}
>>> 'def'
