---
style: plain
---

## <module> {doc}
 Optimizations of the expression tree representation for better CSE
opportunities.


## sub_pre {doc}
 Replace y - x with -(x - y) if -1 can be extracted from y - x.
    

## sub_pre#assign:adds {lead}
replacing Add, A, from which -1 can be extracted with -1*-A

## sub_pre#for:a in adds/if:na.is_Mul {trail}
e.g. MatExpr

## sub_pre#if:isinstance(e, Basic) {lead}
repeat again for persisting Adds but mark these with a leading 1, -1
e.g. y - x -> 1*-1*(x - y)

## sub_post {doc}
 Replace 1*-1*x with -x.
    
