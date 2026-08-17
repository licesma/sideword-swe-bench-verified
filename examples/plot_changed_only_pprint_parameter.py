print(__doc__)

from sklearn.linear_model import LogisticRegression
from sklearn import set_config


lr = LogisticRegression(penalty='l1')
print('Default representation:')
print(lr)

set_config(print_changed_only=True)
print('\nWith changed_only option:')
print(lr)
