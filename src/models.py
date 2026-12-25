"""Clustering model factories, 1-NN label propagation, and final model helpers."""

from __future__ import annotations

import json

import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from sklearn.cluster import DBSCAN, HDBSCAN, KMeans
from sklearn.mixture import GaussianMixture
from sklearn.neighbors import KNeighborsClassifier

SEED = 42
R_EARTH_KM = 6371.0


def fit_predict(kind: str, params: dict, X: np.ndarray, seed: int = SEED) -> np.ndarray:
    if kind == "kmeans":
        return KMeans(params["k"], n_init=10, random_state=seed).fit_predict(X)
    if kind == "gmm":
        return GaussianMixture(
            params["k"], covariance_type=params["cov"], n_init=2,
            reg_covar=1e-3, random_state=seed,
        ).fit(X).predict(X)
    if kind == "ward":
        return fcluster(linkage(X, method="ward"), params["k"], criterion="maxclust") - 1
    if kind == "dbscan":
        return DBSCAN(eps=params["eps"], min_samples=params["ms"], metric="haversine", algorithm="ball_tree").fit_predict(X)
    if kind == "hdbscan":
        return HDBSCAN(
            min_cluster_size=params["mcs"], min_samples=params["ms"],
            cluster_selection_method=params["sel"], copy=True,
        ).fit_predict(X)
    if kind == "hdbscan_3d":
        return HDBSCAN(
            min_cluster_size=params["min_cluster_size"], min_samples=params["min_samples"],
            cluster_selection_method=params["method"], copy=True,
        ).fit_predict(X)
    raise ValueError(f"Model tidak dikenal: {kind}")


def fit_and_predict_1nn(kind: str, params: dict, X_train: np.ndarray, X_new: np.ndarray, seed: int = SEED) -> tuple[np.ndarray, np.ndarray]:
    if kind in ("kmeans", "gmm"):
        estimator = (
            KMeans(params["k"], n_init=10, random_state=seed)
            if kind == "kmeans"
            else GaussianMixture(params["k"], covariance_type=params["cov"], n_init=2, reg_covar=1e-3, random_state=seed)
        ).fit(X_train)
        return estimator.labels_, estimator.predict(X_new)
    labels = fit_predict(kind, params, X_train, seed=seed)
    nn = KNeighborsClassifier(1).fit(X_train, labels)
    return labels, nn.predict(X_new)


def train_final_kmeans(X: np.ndarray, config: dict, seed: int | None = None) -> KMeans:
    seed = config.get("random_state", SEED) if seed is None else seed
    return KMeans(config["k"], n_init=config.get("n_init", 10), random_state=seed).fit(X)


def west_to_east_order(centers: np.ndarray) -> np.ndarray:
    lon_c = np.degrees(np.arctan2(centers[:, 1], centers[:, 0]))
    return np.argsort(np.argsort(lon_c))


def load_config(path: str = "models/model_config.json") -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)
