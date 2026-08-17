import seaborn as sns
sns.set_theme(style="whitegrid", palette="muted")

df = sns.load_dataset("penguins")

ax = sns.swarmplot(data=df, x="body_mass_g", y="sex", hue="species")
ax.set(ylabel="")
