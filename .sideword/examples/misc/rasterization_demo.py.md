---
style: plain
---

## <module> {doc}

==================
Rasterization Demo
==================



## <module>#call:plt.savefig~1 {lead}
ax2.title.set_rasterized(True) # should display a warning

## <module>#if:not plt.rcParams["text.usetex"]/call:plt.savefig/arg:"test_rasterization.svg" {post}
svg backend currently ignores the dpi
