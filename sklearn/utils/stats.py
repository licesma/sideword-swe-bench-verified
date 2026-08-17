import numpy as np

from sklearn.utils.extmath import stable_cumsum


def _weighted_percentile(array, sample_weight, percentile=50):
    sorted_idx = np.argsort(array)

    weight_cdf = stable_cumsum(sample_weight[sorted_idx])
    percentile_idx = np.searchsorted(
        weight_cdf, (percentile / 100.) * weight_cdf[-1])
    percentile_idx = np.clip(percentile_idx, 0, len(sorted_idx)-1)
    return array[sorted_idx[percentile_idx]]
