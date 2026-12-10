"""Funcții auxiliare oferite. Nu conține rezolvarea cerințelor."""
from pathlib import Path
import numpy as np
import pandas as pd

def verifica_date(df, predictori, tinta):
    if tinta not in df.columns or any(c not in df.columns for c in predictori):
        raise ValueError("Lipsesc coloane obligatorii.")
    if df[predictori + [tinta]].isna().any().any():
        raise ValueError("Există valori lipsă.")
    X = df[predictori].to_numpy(dtype=float)
    if not np.isfinite(X).all():
        raise ValueError("Predictorii trebuie să fie numerici și finiți.")
    return X, df[tinta].to_numpy()

def salveaza_csv(tabel, destinatie):
    destinatie = Path(destinatie)
    destinatie.parent.mkdir(parents=True, exist_ok=True)
    tabel.to_csv(destinatie, index=True)
