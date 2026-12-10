"""Funcții auxiliare oferite studenților. Calculele Varimax sunt TODO în main.py."""
from pathlib import Path
import numpy as np
import pandas as pd


def verifica_matrice(L, nr_factori=2):
    """Verifică dacă matricea are forma corectă și conține valori finite."""
    matrice = np.asarray(L, dtype=float)
    if matrice.ndim != 2 or matrice.shape[1] != nr_factori:
        raise ValueError(f"Matricea trebuie să aibă {nr_factori} coloane.")
    if not np.isfinite(matrice).all():
        raise ValueError("Matricea conține valori nevalide.")
    return matrice


def salveaza_tabel(matrice, variabile, factori, destinatie):
    """Construiește și salvează un tabel CSV."""
    tabel = pd.DataFrame(matrice, index=variabile, columns=factori)
    tabel.index.name = "Variabila"
    destinatie = Path(destinatie)
    destinatie.parent.mkdir(parents=True, exist_ok=True)
    tabel.to_csv(destinatie)
    return tabel
