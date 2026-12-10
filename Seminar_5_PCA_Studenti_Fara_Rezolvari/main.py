"""Seminarul 5 – PCA: completati sectiunile TODO, fara a modifica functiile oferite."""
from pathlib import Path
import numpy as np
import pandas as pd
from dotenv import dotenv_values
from functii import pregatire_date, acp, tabel_varianta
from grafice import grafic_scoruri

PROIECT = Path(__file__).resolve().parent
config = dotenv_values(PROIECT / ".env")
DATA_IN = PROIECT / config["DATA_IN"]
DATA_OUT = PROIECT / config["DATA_OUT"]
GRAPHICS = PROIECT / config["GRAPHICS"]
DATA_OUT.mkdir(parents=True, exist_ok=True)
GRAPHICS.mkdir(parents=True, exist_ok=True)

# PARTE OFERITA: citire, pregatire, selectie si PCA
# Observatie: ID este identificator numeric, NU variabila de analiza.
tabel = pd.read_csv(DATA_IN / config["DATA_FILE"], encoding="utf-8-sig")
tabel = pregatire_date(tabel)
variabile = [c for c in tabel.select_dtypes(include="number").columns if c != "ID"]
x = tabel[variabile].to_numpy(dtype=float)
z, alpha, a = acp(x)
varianta = tabel_varianta(alpha)
print("Date:", x.shape, "| variabile:", variabile)
print(varianta.round(2))

# CERINTA 1: scorurile PCA
# Indiciu: folositi z, a si operatorul de inmultire matriciala @.
#

# CERINTA 2: PC1 si PC2
# Indiciu: selectati toate randurile si primele doua coloane cu [:, :2].
# TODO: extrageti primele doua componente.

# CERINTA 3: tabelul scorurilor
# Indiciu: pd.DataFrame(), .copy(), .to_csv().
# TODO: pastrati ID si Companie; adaugati PC1 si PC2; salvati in data_out.

# CERINTA 4: corelatiile factoriale
# Indiciu: np.sqrt(), vectorii a si valorile proprii alpha.
# TODO: calculati matricea corelatiilor factoriale (PCA standardizata).

# CERINTA 5: tabelul corelatiilor
# Indiciu: pd.DataFrame(..., index=variabile, columns=["PC1", "PC2"]).
# TODO: creati tabelul si salvati-l in CSV.

# CERINTA 6: variabilele importante
# Indiciu: .abs().nlargest(3).
# TODO: top 3 corelatii in modul pentru fiecare componenta.

# CERINTA 7: observatii extreme
# Indiciu: .nlargest(3, "PC1") si .nsmallest(3, "PC1").
# TODO: identificati companiile extreme pe PC1.

# CERINTA 8: graficul scorurilor
# Indiciu: apelati grafic_scoruri() din grafice.py.
# TODO: salvati graficul in graphics/Scoruri_Companii_PC1_PC2.png.

# CERINTA 9: procentul explicat de PC1 si PC2
# Indiciu: tabelul varianta are coloana "Procent_varianta".
# TODO: calculati si afisati suma procentelor primelor doua componente.


# CERINTA 1: scorurile PCA
# scorurile se obtin prin proiectia datelor standardizate (z) pe vectorii proprii (a)
scoruri = z @ a
print("cerinta 1")
print("Dimensiune scoruri:", scoruri.shape)

# CERINTA 2: PC1 si PC2
# primele doua coloane corespund primelor doua componente principale
scoruri_2d = scoruri[:, :2]
print("cerinta 2\n")
print("Primele 5 linii (PC1, PC2):\n", scoruri_2d[:5])

# CERINTA 3: tabelul scorurilor
# Pastram identificatorii si adaugam componentele PC1 si PC2

#cream tabel nou si adaugam coloanele pc1 si pc2
tabel_scoruri = tabel[["ID", "Companie"]].copy()
tabel_scoruri["PC1"] = scoruri_2d[:, 0]
tabel_scoruri["PC2"] = scoruri_2d[:, 1]
tabel_scoruri.to_csv(DATA_OUT / "Scoruri_PCA.csv", index=False)

# CERINTA 4: corelatiile factoriale
# Factor loadings in PCA standardizata: r = a * sqrt(alpha)
#legatura dintre fiecare variabila initiala si noile componente
#extrage radicalul lui alpha
corelatii = a * np.sqrt(alpha)

# CERINTA 5: tabelul corelatiilor
tabel_corelatii = pd.DataFrame(
    #doar coloanele primelor doua componente
    corelatii[:, :2],
    index=variabile,
    columns=["PC1", "PC2"]
)
tabel_corelatii.to_csv(DATA_OUT / "Corelatii_Factoriale.csv")
print("Tabel corelatii factoriale:\n", tabel_corelatii.round(3))

# CERINTA 6: variabilele importante
# Top 3 corelatii in modul (valoare absoluta) pentru fiecare axa
#modul
top_pc1 = tabel_corelatii["PC1"].abs().nlargest(3).index.tolist()
top_pc2 = tabel_corelatii["PC2"].abs().nlargest(3).index.tolist()
print("Top 3 variabile PC1:", top_pc1)
print("Top 3 variabile PC2:", top_pc2)

# CERINTA 7: observatii extreme
# Companiile cu cele mai mari si cele mai mici valori pe prima axa
#randurile cu cel mai mare scor primele 3
max_pc1 = tabel_scoruri.nlargest(3, "PC1")[["Companie", "PC1"]]
#randurile cu cel mai mic scor primele 3
min_pc1 = tabel_scoruri.nsmallest(3, "PC1")[["Companie", "PC1"]]
print("Companii maxime pe PC1:\n", max_pc1)
print("Companii minime pe PC1:\n", min_pc1)

# CERINTA 8: graficul scorurilor
cale_grafic = GRAPHICS / "Scoruri_Companii_PC1_PC2.png"
grafic_scoruri(tabel_scoruri, cale_grafic, afiseaza=True)

# CERINTA 9: procentul explicat de PC1 si PC2
procent_cumulat_2d = varianta["Procent_varianta"].iloc[:2].sum()
print(f"Varianta explicata de PC1 si PC2: {procent_cumulat_2d:.2f}%")
