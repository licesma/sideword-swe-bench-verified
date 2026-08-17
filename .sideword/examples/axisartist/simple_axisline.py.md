---
style: plain
---

## <module> {doc}

===============
Simple Axisline
===============



## <module>#call:ax.axis["right"].set_visible {lead}
make right and top axis invisible

## <module>#call:ax.axis["xzero"].set_visible {lead}
make xzero axis (horizontal axis line through y=0) visible.

## <module>#call:ax.set_ylabel/arg:"Label Y" {post}
or
ax.axis["bottom"].label.set_text("Label X")
ax.axis["left"].label.set_text("Label Y")

## offset {lead}
make new (right-side) yaxis, but with some offset
