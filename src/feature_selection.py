"""Unsupervised feature selection: Laplacian Score and correlation redundancy filter."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler

SEED = 42


def laplacian_score(features: pd.DataFrame, seed: int = SEED, n: int = 4000, k: int = 10) -> pd.Series:
    sample = features.sample(n=min(n, len(features)), random_state=seed)
    X = StandardScaler().fit_transform(sample)
    G = NearestNeighbors(n_neighbors=k + 1).fit(X).kneighbors_graph(X, mode="distance")
    t = np.median(G.data[G.data > 0]) ** 2
    S = G.copy()
    S.data = np.exp(-G.data ** 2 / t)
    S.setdiag(0)
    S = S.maximum(S.T)
    deg = np.asarray(S.sum(1)).ravel()
    out = {}
    for i, col in enumerate(features.columns):
        f = X[:, i] - (X[:, i] @ deg) / deg.sum()
        vd = (deg * f * f).sum()
        out[col] = (vd - f @ (S @ f)) / vd
    return pd.Series(out)


def select_features(
    features: pd.DataFrame,
    seed: int = SEED,
    corr_threshold: float = 0.8,
) -> tuple[list[str], pd.DataFrame]:
    scores = laplacian_score(features, seed=seed).sort_values()
    corr = features.corr().abs()
    keep: list[str] = []
    reasons: dict[str, str] = {}
    for col in scores.index:
        redundant = [c for c in keep if corr.loc[col, c] > corr_threshold]
        if redundant:
            reasons[col] = "redundan dengan " + redundant[0]
        elif scores[col] <= scores.mean():
            keep.append(col)
            reasons[col] = "dipertahankan"
        else:
            reasons[col] = "skor di atas rata-rata"
    table = pd.DataFrame({"skor": scores, "keputusan": pd.Series(reasons)}).loc[scores.index]
    return keep, table
