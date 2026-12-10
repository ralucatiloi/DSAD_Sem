"""Seminarul 7 – Varimax. Completați TODO-urile; rezolvările nu sunt incluse."""
from pathlib import Path

import numpy as np
import pandas as pd
from dotenv import dotenv_values

from functii import verifica_matrice, salveaza_tabel
from grafice import cerc_corelatii

PROIECT = Path(__file__).resolve().parent
config = dotenv_values(PROIECT / ".env")
DATA_IN = PROIECT / config["DATA_IN"]
DATA_OUT = PROIECT / config["DATA_OUT"]
GRAPHICS = PROIECT / config["GRAPHICS"]
DATA_OUT.mkdir(parents=True, exist_ok=True)
GRAPHICS.mkdir(parents=True, exist_ok=True)

# PARTE OFERITĂ: încărcarea matricei inițiale.
date = pd.read_csv(DATA_IN / config["DATA_FILE"], index_col=0)
variabile = date.index.tolist()
factori = ["F1", "F2"]
L_date = verifica_matrice(date[factori].to_numpy(dtype=float))
unghi_grade = float(config["UNGHI_EXEMPLU"])
afiseaza = config.get("AFISEAZA_GRAFIC", "false").lower() == "true"

print("Matricea de intrare:", L_date.shape)
print(date)

# CERINȚA 1 – Definiți matricea L din datele citite.
# Indiciu: matricea are 6 rânduri și 2 coloane; puteți folosi .copy().
# TODO: L = ...

# CERINȚA 2 – Calculați pătratele încărcărilor factoriale.
# Formula: l_jk². Indiciu: operatorul ** 2.
# TODO: L2 = ...

# CERINȚA 3 – Media pătratelor pe fiecare factor.
# Formula: media_k = (1/m) * suma_j(l_jk²).
# Indiciu: np.mean(..., axis=0) calculează media pe coloane.
# TODO: medii = ...

# CERINȚA 4 – Calculați criteriul Varimax inițial.
# Formula: F = suma_k suma_j (l_jk² - media_k)².
# Indiciu: np.sum(...); creați o funcție criteriu_varimax(matrice)
# pe care o veți reutiliza la cerința 8.
# TODO: definiți funcția și calculați F_initial.

# CERINȚA 5 – Matricea de rotație pentru unghiul din .env.
# Formula: R = [[cos(theta), -sin(theta)], [sin(theta), cos(theta)]].
# Indiciu: np.radians(), np.cos(), np.sin(), np.array().
# TODO: theta = ...
# TODO: R = ...

# CERINȚA 6 – Aplicați rotația.
# Formula: L_rotit = L @ R. Indiciu: @ este înmulțire matricială.
# TODO: L_rotit = ...

# CERINȚA 7 – Verificați ortogonalitatea și conservarea varianței.
# Indicii: R.T @ R, np.eye(2), np.allclose(), np.sum(... ** 2).
# TODO: verificați R.T @ R ≈ I și suma pătratelor înainte/după.

# CERINȚA 8 – Găsiți unghiul optim Varimax.
# Indiciu: np.linspace(-90, 90, 1801), for, np.argmax().
# Pentru fiecare unghi, construiți R, rotiți L și calculați criteriul.
# TODO: unghi_optim = ...
# TODO: R_optim = ...
# TODO: L_varimax = ...

# CERINȚA 9 – Salvați rezultatele și realizați graficele.
# Indicii: salveaza_tabel() și cerc_corelatii() sunt deja oferite.
# Fișiere: L_initial.csv, L_varimax.csv, R_rotatie.csv.
# Grafice: Corelatii_initiale.png, Corelatii_varimax.png.
# TODO: salvați matricile și apelați funcția de desenare de două ori.

# CERINȚA 10 – Interpretați rezultatele în 5–8 propoziții.
# Indicii: comparați F înainte/după, factorul dominant pentru fiecare
# variabilă și varianța totală. Scrieți în Interpretare.txt.
# TODO: completați fișierul Interpretare.txt.

print("\nProiect inițial încărcat. Completați TODO-urile în ordinea cerințelor.")


from pathlib import Path

import numpy as np
import pandas as pd
from dotenv import dotenv_values

from functii import verifica_matrice, salveaza_tabel
from grafice import cerc_corelatii

PROIECT = Path(__file__).resolve().parent
config = dotenv_values(PROIECT / ".env")
DATA_IN = PROIECT / config["DATA_IN"]
DATA_OUT = PROIECT / config["DATA_OUT"]
GRAPHICS = PROIECT / config["GRAPHICS"]
DATA_OUT.mkdir(parents=True, exist_ok=True)
GRAPHICS.mkdir(parents=True, exist_ok=True)

date = pd.read_csv(DATA_IN / config["DATA_FILE"], index_col=0)
variabile = date.index.tolist()
factori = ["F1", "F2"]
L_date = verifica_matrice(date[factori].to_numpy(dtype=float))
unghi_grade = float(config["UNGHI_EXEMPLU"])
afiseaza = config.get("AFISEAZA_GRAFIC", "false").lower() == "true"

print("Matricea de intrare:", L_date.shape)
print(date)

# CERINȚA 1 – Definiți matricea L din datele citite.
L = L_date.copy()

# CERINȚA 2 – Calculați pătratele încărcărilor factoriale.
L2 = L ** 2

# CERINȚA 3 – Media pătratelor pe fiecare factor.
medii = np.mean(L2, axis=0)

# CERINȚA 4 – Calculați criteriul Varimax inițial.
def criteriu_varimax(matrice: np.ndarray) -> float:
    matrice_patrate = matrice ** 2
    medii_coloane = np.mean(matrice_patrate, axis=0)
    return float(np.sum((matrice_patrate - medii_coloane) ** 2))

F_initial = criteriu_varimax(L)
print(f"\n[Cerinta 4] Criteriul Varimax initial (F_initial): {F_initial:.6f}")

# CERINȚA 5 – Matricea de rotație pentru unghiul din .env.
def construieste_matrice_rotatie(unghi_deg: float) -> np.ndarray:
    theta_rad = np.radians(unghi_deg)
    return np.array([
        [np.cos(theta_rad), -np.sin(theta_rad)],
        [np.sin(theta_rad),  np.cos(theta_rad)]
    ], dtype=float)

theta = np.radians(unghi_grade)
R = construieste_matrice_rotatie(unghi_grade)
print(f"\n[Cerința 5] Matricea de rotație R pentru {unghi_grade}°:\n{R}")

# CERINȚA 6 – Aplicați rotația.
L_rotit = L @ R
print(f"\n[Cerința 6] Matricea rotita cu {unghi_grade}°:\n{L_rotit}")

# CERINȚA 7 – Verificați ortogonalitatea și conservarea varianței.
este_ortogonala = np.allclose(R.T @ R, np.eye(2))
varianta_initiala = float(np.sum(L ** 2))
varianta_rotita = float(np.sum(L_rotit ** 2))
conserva_varianta = np.isclose(varianta_initiala, varianta_rotita)

print(f"\n[Cerința 7] Ortogonalitate (R.T @ R ≈ I): {este_ortogonala}")
print(f"[Cerința 7] Varianțǎ inițiala: {varianta_initiala:.6f} | Rotita: {varianta_rotita:.6f} | Conservata: {conserva_varianta}")

# CERINȚA 8 – Găsiți unghiul optim Varimax.
unghiuri = np.linspace(-90, 90, 1801)
valori_f = [criteriu_varimax(L @ construieste_matrice_rotatie(u)) for u in unghiuri]

index_optim = int(np.argmax(valori_f))
unghi_optim = float(unghiuri[index_optim])
R_optim = construieste_matrice_rotatie(unghi_optim)
L_varimax = L @ R_optim
F_varimax = criteriu_varimax(L_varimax)

print(f"\n[Cerința 8] Unghi optim: {unghi_optim:.2f}° | F_varimax: {F_varimax:.6f}")
print(f"Matricea L_varimax:\n{L_varimax}")

# CERINȚA 9 – Salvați rezultatele și realizați graficele.
salveaza_tabel(L, variabile, factori, DATA_OUT / "L_initial.csv")
salveaza_tabel(L_varimax, variabile, factori, DATA_OUT / "L_varimax.csv")
salveaza_tabel(R_optim, factori, factori, DATA_OUT / "R_rotatie.csv")

cerc_corelatii(
    L,
    variabile,
    destinatie=GRAPHICS / "Corelatii_initiale.png",
    titlu="Cercul corelațiilor - Inițial",
    afiseaza=afiseaza
)
cerc_corelatii(
    L_varimax,
    variabile,
    destinatie=GRAPHICS / "Corelatii_varimax.png",
    titlu=f"Cercul corelațiilor - Varimax ({unghi_optim:.2f}°)",
    afiseaza=afiseaza
)

# CERINȚA 10 – Interpretați rezultatele în 5–8 propoziții.
factori_dominanti = []
for i, var in enumerate(variabile):
    idx_dom = int(np.argmax(np.abs(L_varimax[i])))
    factori_dominanti.append(f"{var} -> {factori[idx_dom]} ({L_varimax[i, idx_dom]:.3f})")

text_interpretare = (
    f"Aplicarea rotatiei ortogonale Varimax la unghiul optim de {unghi_optim:.2f} grade a condus la creșterea criteriului Varimax de la {F_initial:.4f} la {F_varimax:.4f}. "
    f"Această maximizare indică o structură factorială mult mai clară, în care încărcările variabilelor tind fie spre valori apropiate de 1 (sau -1), fie spre 0. "
    f"Varianța totală explicată de cei doi factori a rămas neschimbată în urma rotației, păstrând valoarea de {varianta_initiala:.4f}, ceea ce confirmă proprietatea de ortogonalitate a matricei R. "
    f"Deși varianța totală este conservată, aceasta este redistribuită mai echilibrat între factorii F1 și F2 pentru a facilita interpretarea. "
    f"După rotație, repartizarea variabilelor pe factorul dominant este următoarea: {', '.join(factori_dominanti)}. "
    f"Pe graficul cercului corelațiilor după rotația Varimax se observă migrarea punctelor în imediata apropiere a axelor de coordonate, eliminând ambiguitățile din soluția inițială."
)

with open(DATA_OUT / "Interpretare.txt", "w", encoding="utf-8") as f:
    f.write(text_interpretare + "\n")

print("\nExecuție finalizată cu succes. Fișierele și graficele au fost salvate.")
