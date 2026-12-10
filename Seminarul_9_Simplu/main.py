import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.linalg import eigh
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import confusion_matrix, accuracy_score

# Datele de intrare și directoarele de rezultate
P = Path(__file__).resolve().parent
OUT = P / "data_out"
OUT.mkdir(exist_ok=True)
date = pd.read_csv(P / "data_in/observatii_grupuri.csv")
cols = [c for c in date.columns if c.startswith("Indicator_")]
X = date[cols].to_numpy(dtype=float)
y = date["Grup"].to_numpy()
print(date.head())

# CERINȚA 1 – Separarea datelor
# Folosiți train_test_split cu test_size=0.25, stratify=y, random_state=42.
# n, m = Xtr.shape; clase = np.unique(ytr); q = len(clase).
# TODO: scrieți codul aici.

# CERINȚA 2 – Centrele și matricile T, B, W
# Calculați media generală cu mean(axis=0). Pentru fiecare clasă selectați Xtr[ytr == k].
# T = Xc.T @ Xc / n; B = suma n_k * outer(g-media,g-media) / n.
# W = suma abaterilor intragrup înmulțite matricial, împărțită la n.
# Verificați cu np.allclose(T, B+W).
# TODO: scrieți codul aici.

# CERINȚA 3 – Operatorul Fisher
# T⁻¹B se calculează cu np.linalg.solve(T, B), fără inversare explicită.
# TODO: scrieți codul aici.

# CERINȚA 4 – Valori și vectori proprii
# Folosiți eigh(B,T) pentru B u = alpha T u. Sortați descrescător cu argsort.
# Păstrați cel mult min(m,q-1) valori pozitive (toleranță 1e-10).
# TODO: scrieți codul aici.

# CERINȚA 5 – Proiecțiile Fisher
# Z = (Xtr-media) @ U; proiectați și centrele G cu aceeași medie.
# TODO: scrieți codul aici.

# CERINȚA 6 – Puterea de discriminare
# Aplicați F = (n-q)/(q-1) * alpha/(1-alpha). Interpretați descriptiv.
# TODO: scrieți codul aici.

# CERINȚA 7 – Graficul Fisher
# Folosiți plt.scatter pentru fiecare grup, apoi pentru centrele ZG.
# TODO: scrieți codul aici.

# CERINȚA 8 – Distanțe Mahalanobis
# Pentru fiecare centru g, d = Xte-g. Calculați d² = dᵀT⁻¹d.
# solve(T,d.T).T și sum(...,axis=1) calculează distanțele pe rânduri.
# TODO: scrieți codul aici.

# CERINȚA 9 – Funcțiile de clasificare
# F = solve(T,G.T); F0 = -0.5 * sum(G.T*F,axis=0).
# Folosiți centrele originale, nu centrate, pentru scorurile pe date originale.
# TODO: scrieți codul aici.

# CERINȚA 10 – Scoruri și predicții
# S = Xte @ F + F0. Alegeți clasa cu scor maxim folosind argmax(axis=1).
# Verificați că este aceeași clasă ca la argmin pentru distanțe.
# TODO: scrieți codul aici.

# CERINȚA 11 – Clasificarea observațiilor noi
# Citiți observatii_noi.csv; aplicați coeficienții F și F0 deja calculați.
# TODO: scrieți codul aici.

# CERINȚA 12 – Evaluare și comparație
# Calculați accuracy_score și confusion_matrix. Antrenați și LDA cu priori egali.
# LDA sklearn folosește covarianța intragrup, nu T.
# TODO: scrieți codul aici.


# CERINȚA 1 – Separarea datelor
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)
n, m = Xtr.shape
clase = np.unique(ytr)
q = len(clase)
print(f"\n[Cerința 1] Dimensiuni train: {n} x {m}, Clase ({q}): {clase}")

# CERINȚA 2 – Centrele și matricile T, B, W
media = Xtr.mean(axis=0)
Xc = Xtr - media
T = (Xc.T @ Xc) / n

G = np.zeros((q, m))
B = np.zeros((m, m))
W = np.zeros((m, m))

for idx, k in enumerate(clase):
    Xk = Xtr[ytr == k]
    nk = Xk.shape[0]
    gk = Xk.mean(axis=0)
    G[idx] = gk

    diff_g = gk - media
    B += (nk * np.outer(diff_g, diff_g)) / n

    Xk_c = Xk - gk
    W += (Xk_c.T @ Xk_c) / n

print("[Cerința 2] Verificare T == B + W:", np.allclose(T, B + W))

# CERINȚA 3 – Operatorul Fisher
invT_B = np.linalg.solve(T, B)
print("[Cerința 3] Operatorul Fisher (T^-1 B) calculat. Dimensiune:", invT_B.shape)

# CERINȚA 4 – Valori și vectori proprii
vals, vecs = eigh(B, T)
idx_sort = np.argsort(vals)[::-1]
vals = vals[idx_sort]
vecs = vecs[:, idx_sort]

max_comp = min(m, q - 1)
valid_mask = vals > 1e-10
k_comp = min(max_comp, np.sum(valid_mask))

alpha = vals[:k_comp]
U = vecs[:, :k_comp]
print("[Cerința 4] Valori proprii reținute (alpha):", alpha)

# CERINȚA 5 – Proiecțiile Fisher
Z = (Xtr - media) @ U
ZG = (G - media) @ U
print("[Cerința 5] Dimensiune proiecții Z:", Z.shape, "| Centre ZG:", ZG.shape)

# CERINȚA 6 – Puterea de discriminare
F_stat = ((n - q) / (q - 1)) * (alpha / (1.0 - alpha))
print("\n[Cerința 6] Puterea de discriminare:")
for i, (a, f_val) in enumerate(zip(alpha, F_stat), start=1):
    procent_var = (a / np.sum(alpha)) * 100
    print(f"  Axa {i}: alpha = {a:.4f} ({procent_var:.2f}% din puterea totală), F = {f_val:.4f}")
print("  Interpretare: Cu cât alpha este mai aproape de 1 și F este mai mare, cu atât axa separă mai bine grupurile.")

# CERINȚA 7 – Graficul Fisher
plt.figure(figsize=(9, 6))
for idx, k in enumerate(clase):
    mask = (ytr == k)
    if k_comp >= 2:
        plt.scatter(Z[mask, 0], Z[mask, 1], label=f"Grup {k}", alpha=0.7)
    else: