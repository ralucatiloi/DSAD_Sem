"""Funcții proprii reutilizabile pentru analiza PCA."""
import numpy as np
import pandas as pd

def pregatire_date(tabel):
    """Completează lipsurile numerice cu media, dacă există."""
    rezultat = tabel.copy()
    for coloana in rezultat.select_dtypes(include="number").columns:
        rezultat[coloana] = rezultat[coloana].fillna(rezultat[coloana].mean())
    return rezultat

def acp(x):
    """PCA standardizată: întoarce datele z, valorile alpha și vectorii a."""
    x = np.asarray(x, dtype=float)
    medii = np.mean(x, axis=0)
    abateri = np.std(x, axis=0, ddof=0)
    if np.any(abateri == 0):
        raise ValueError("Există variabile constante.")
    z = (x - medii) / abateri
    R = np.corrcoef(z, rowvar=False)
    alpha, a = np.linalg.eigh(R)
    ordine = np.argsort(alpha)[::-1]
    return z, alpha[ordine], a[:, ordine]

def tabel_varianta(alpha):
    procente = alpha / alpha.sum() * 100
    return pd.DataFrame({
        "Varianta": alpha,
        "Procent_varianta": procente,
        "Procent_cumulat": np.cumsum(procente)
    }, index=[f"PC{i+1}" for i in range(len(alpha))])
