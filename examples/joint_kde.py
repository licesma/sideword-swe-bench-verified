import seaborn as sns
sns.set_theme(style="ticks")

penguins = sns.load_dataset("penguins")

g = sns.jointplot(
    data=penguins,
    x="bill_length_mm", y="bill_depth_mm", hue="species",
    kind="kde",
)
