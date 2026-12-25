"""Clustering evaluation metrics, validation folds, stability, and cluster profiling."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics import (
    adjusted_rand_score,
    calinski_harabasz_score,
    davies_bouldin_score,
    silhouette_samples,
    silhouette_score,
)

SEED = 42
SIL_SAMPLE = 5000


def clustering_metrics(X: np.ndarray, labels: np.ndarray, seed: int = SEED) -> dict:
    mask = labels >= 0
    n = len(np.unique(labels[mask]))
    out = dict(
        n_cluster=n,
        noise_pct=100 * (~mask).mean(),
        terbesar_pct=100 * np.bincount(labels[mask]).max() / len(labels) if mask.any() else 0,
    )
    if n < 2:
        return {**out, "silhouette": np.nan, "davies_bouldin": np.nan, "calinski_harabasz": np.nan}
    return {
        **out,
        "silhouette": silhouette_score(X[mask], labels[mask], sample_size=min(SIL_SAMPLE, mask.sum()), random_state=seed),
        "davies_bouldin": davies_bouldin_score(X[mask], labels[mask]),
        "calinski_harabasz": calinski_harabasz_score(X[mask], labels[mask]),
    }


def expanding_window_folds(train: pd.DataFrame, first_year: int = 2013, last_year: int = 2017):
    return [
        (np.where(train.year < year)[0], np.where(train.year == year)[0])
        for year in range(first_year, last_year + 1)
    ]


def bootstrap_ari(fit_fn, X: np.ndarray, n_rep: int = 10, frac: float = 0.8, seed: int = SEED) -> tuple[float, float]:
    ref = fit_fn(X)
    rng = np.random.RandomState(seed)
    scores = []
    for i in range(n_rep):
        idx = rng.choice(len(X), int(frac * len(X)), replace=False)
        scores.append(adjusted_rand_score(ref[idx], fit_fn(X[idx])))
    return float(np.mean(scores)), float(np.std(scores))


def stability_ari(fit_predict, tr: np.ndarray, va: np.ndarray, n_rep: int = 3, seed: int = SEED) -> tuple[float, float]:
    rng = np.random.RandomState(seed)
    ref = fit_predict(tr, va, seed)
    scores = [
        adjusted_rand_score(ref, fit_predict(rng.choice(tr, int(0.8 * len(tr)), replace=False), va, seed + i + 1))
        for i in range(n_rep)
    ]
    return float(np.mean(scores)), float(np.std(scores))


def cluster_profile(df: pd.DataFrame, labels_col: str = "c", X: np.ndarray | None = None) -> tuple[pd.DataFrame, np.ndarray]:
    s = silhouette_samples(X, df[labels_col].to_numpy()) if X is not None else np.zeros(len(df))
    d = df.assign(s=s)
    g = d.groupby(labels_col)
    profile = pd.DataFrame({
        "n": g.size(),
        "lat": g.latitude.mean(),
        "lon": g.longitude.mean(),
        "depth_median": g.depth.median(),
        "depth_p90": g.depth.quantile(0.9),
        "mag_mean": g.mag.mean(),
        "silhouette": g.s.mean(),
        "meragukan_pct": g.s.apply(lambda v: (v < 0.1).mean() * 100),
        "tempat_tersering": g.place.apply(
            lambda v: v.str.extract(r"of (.*?),", expand=False).fillna(v).mode()[0]
        ),
    })
    return profile, s
