
import numpy as np

from ..base import TransformerMixin
from ..utils import check_array
from ..utils.validation import check_is_fitted
from scipy.sparse import issparse



class AgglomerationTransform(TransformerMixin):

    pooling_func = np.mean

    def transform(self, X):
        check_is_fitted(self, "labels_")

        pooling_func = self.pooling_func
        X = check_array(X)
        if len(self.labels_) != X.shape[1]:
            raise ValueError("X has a different number of features than "
                             "during fitting.")
        if pooling_func == np.mean and not issparse(X):
            size = np.bincount(self.labels_)
            n_samples = X.shape[0]
            nX = np.array([np.bincount(self.labels_, X[i, :]) / size
                          for i in range(n_samples)])
        else:
            nX = []
            for l in np.unique(self.labels_):
                nX.append(pooling_func(X[:, self.labels_ == l], axis=1))
            nX = np.array(nX).T
        return nX

    def inverse_transform(self, Xred):
        check_is_fitted(self, "labels_")

        unil, inverse = np.unique(self.labels_, return_inverse=True)
        return Xred[..., inverse]
