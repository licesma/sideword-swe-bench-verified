import numpy as np
import seaborn as sns
sns.set_theme(style="whitegrid")

rs = np.random.RandomState(7)
x = rs.normal(2, 1, 75)
y = 2 + 1.5 * x + rs.normal(0, 2, 75)

sns.residplot(x=x, y=y, lowess=True, color="g")
