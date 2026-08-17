---
style: plain
---

## <module> {doc}
 Optimizations of the expression tree representation for better CSE
opportunities.


## sub_pre {doc}
 Replace y - x with -(x - y) if -1 can be extracted from y - x.
    

## sub_pre#call:reps.sort {lead}
make it canonical

## sub_pre#if:isinstance(e, Basic) {lead}
repeat again for persisting Adds but mark these with a leading 1, -1
e.g. y - x -> 1*-1*(x - y)

## sub_post {doc}
 Replace 1*-1*x with -x.
    
