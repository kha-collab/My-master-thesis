"""Five-label metrics from the archived N12 evaluation cell.
來自 N12 評估程式的五類別指標。
"""

import numpy as np
from sklearn.metrics import average_precision_score, roc_auc_score


def metric_vector(y, probabilities, sample_weight=None):
    probabilities = np.clip(
        np.asarray(probabilities, dtype=np.float64), 1e-7, 1 - 1e-7
    )
    result = {"AUROC": [], "AP": [], "BCE": [], "Brier": []}

    for j in range(y.shape[1]):
        labels = y[:, j]
        if sample_weight is not None:
            present = sample_weight > 0
            if np.unique(labels[present]).size < 2:
                return None
        elif np.unique(labels).size < 2:
            return None

        pred = probabilities[:, j]
        result["AUROC"].append(
            roc_auc_score(labels, pred, sample_weight=sample_weight)
        )
        result["AP"].append(
            average_precision_score(labels, pred, sample_weight=sample_weight)
        )
        bce_values = -(
            labels * np.log(pred)
            + (1.0 - labels) * np.log(1.0 - pred)
        )
        brier_values = (pred - labels) ** 2
        result["BCE"].append(
            np.average(bce_values, weights=sample_weight)
        )
        result["Brier"].append(
            np.average(brier_values, weights=sample_weight)
        )

    return {name: np.asarray(values) for name, values in result.items()}
