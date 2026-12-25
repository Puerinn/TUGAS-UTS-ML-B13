"""Visualization helpers for cluster maps, silhouette diagnostics, and feature importance."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def save_figure(fig, path: str, dpi: int = 150) -> None:
    fig.tight_layout()
    fig.savefig(path, dpi=dpi, bbox_inches="tight")


def plot_cluster_map(
    df: pd.DataFrame,
    labels: np.ndarray,
    title: str = "",
    ax=None,
    markersize: float = 2,
) -> None:
    own_fig = ax is None
    if own_fig:
        _, ax = plt.subplots(figsize=(8, 6))
    mask = labels >= 0
    ax.scatter(df.longitude[~mask], df.latitude[~mask], s=1, c="lightgrey")
    ax.scatter(df.longitude[mask], df.latitude[mask], s=markersize, c=labels[mask], cmap="tab20")
    ax.set_xlabel("Bujur")
    ax.set_ylabel("Lintang")
    ax.set_title(title)
    if own_fig:
        plt.show()


def plot_silhouette_distribution(sil: np.ndarray, threshold: float = 0.1, path: str | None = None) -> None:
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.hist(sil, bins=50)
    ax.axvline(threshold, color="r")
    ax.set_xlabel("Silhouette per titik")
    ax.set_title(f"Sebaran silhouette (meragukan < {threshold}: {(sil < threshold).mean() * 100:.1f}%)")
    if path:
        save_figure(fig, path)


def plot_feature_importance(importance: pd.DataFrame, path: str | None = None) -> None:
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.barh(importance["fitur"][::-1], importance["penurunan_akurasi"][::-1])
    ax.set_xlabel("Penurunan akurasi saat fitur diacak")
    if path:
        save_figure(fig, path)
