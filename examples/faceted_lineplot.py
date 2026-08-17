import seaborn as sns
sns.set_theme(style="ticks")

dots = sns.load_dataset("dots")

palette = sns.color_palette("rocket_r")

sns.relplot(
    data=dots,
    x="time", y="firing_rate",
    hue="coherence", size="choice", col="align",
    kind="line", size_order=["T1", "T2"], palette=palette,
    height=5, aspect=.75, facet_kws=dict(sharex=False),
)
