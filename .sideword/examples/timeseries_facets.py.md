---
style: plain
---

## <module> {doc}

Small multiple time series
--------------------------

_thumb: .42, .58



## g {lead}
Plot each year's time series in its own facet

## <module>#for:year, ax in g.axes_dict.items() {lead}
Iterate over each subplot to customize further

## <module>#for:year, ax in g.axes_dict.items()/call:ax.text {lead}
Add the title as an annotation within the plot

## <module>#for:year, ax in g.axes_dict.items()/call:sns.lineplot {lead}
Plot every year's time series in the background

## <module>#call:ax.set_xticks {lead}
Reduce the frequency of the x axis ticks

## <module>#call:g.set_titles {lead}
Tweak the supporting aspects of the plot
