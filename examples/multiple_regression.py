import seaborn as sns
sns.set_theme()

penguins = sns.load_dataset("penguins")

g = sns.lmplot(
    data=penguins,
    x="bill_length_mm", y="bill_depth_mm", hue="species",
    height=5
)

g.set_axis_labels("Snoot length (mm)", "Snoot depth (mm)")
