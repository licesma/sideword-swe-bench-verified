---
style: plain
---

## get_issues#while:1/if:r.status_code == 403/call:print {lead}
API request limit exceeded

## get_issues#while:1/assign:links {lead}
Look for next page

## report#for:issue in issues/assign:kind {lead}
body = issue["body"]

## report#for:issue in issues/call:print~3/arg:title {post}
print()
lines = body.split("\n")
print("\n".join(lines[:3]))
if len(lines) > 3 or len(body) > 240:
   print("...")
