"""Seminarul 8 – Analiza discriminantă | Fișa studenților
Completați TODO-urile. Nu sunt incluse rezolvările.
Curs 8: SST = SSW + SSB; T = W + B; varianță generalizată; teste.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from dotenv import dotenv_values
from functii import verifica_date, salveaza_csv
from grafice import scatter_grupuri

PROIECT = Path(__file__).resolve().parent
config = dotenv_values(PROIECT / ".env")
DATA_IN = PROIECT / config["DATA_IN"]
DATA_OUT = PROIECT / config["DATA_OUT"]
GRAPHICS = PROIECT / config["GRAPHICS"]
DATA_OUT.mkdir(parents=True, exist_ok=True)
GRAPHICS.mkdir(parents=True, exist_ok=True)

date = pd.read_csv(DATA_IN / config["DATA_FILE"])
predictori = ["Indicator_1", "Indicator_2", "Indicator_3", "Indicator_4"]
tinta = "Grup"
X, y = verifica_date(date, predictori, tinta)
grupuri = np.unique(y)
n, m = X.shape
q = len(grupuri)
print("Date încărcate:", n, "observații,", m, "predictori,", q, "grupuri")
print(date.head())

# CERINȚA 1 – Identificați eșantionul de bază, predictorii și variabila țintă.
# Afișați frecvențele claselor (n_k).
# Indiciu: value_counts(), groupby().
# TODO:

print("\n---CERINTA 1---")
frecvente = date[tinta].value_counts().sort_index()
print("Frecvențele claselor (n_k):")
print(frecvente)

# CERINȚA 2 – Calculați media generală și centrele grupurilor (G).
# Formule: x_bar = (1/n) * sum_i x_i; g_k = (1/n_k) * sum_{i in k} x_i.
# Indicii: np.mean(..., axis=0), filtrare booleană y == grup.
# TODO:
print("\n--- CERINTA 2 ---")
x_bar = np.mean(X, axis=0)
G = np.zeros((q, m))
n_k = np.zeros(q, dtype=int)

for idx, grup in enumerate(grupuri):
    X_k = X[y == grup]
    n_k[idx] = X_k.shape[0]
    G[idx] = np.mean(X_k, axis=0)

df_centre = pd.DataFrame(G, index=grupuri, columns=predictori)
df_centre.loc["Media_Generala"] = x_bar
print("Centre grupuri (G) și media generală:")
print(df_centre.round(4))

# CERINȚA 3 – Calculați matricea de împrăștiere totală SST.
# SST = sum_i (x_i - x_bar)(x_i - x_bar)^T.
# Indicii: matrice centrată, operatorul @, .T.
# TODO:
print("\n--- CERINTA 3 ---")
X_centrat = X - x_bar
SST = X_centrat.T @ X_centrat
print("SST:\n", np.round(SST, 4))

# CERINȚA 4 – Calculați matricea intra-grup SSW.
# SSW = sum_k sum_{i in k} (x_i - g_k)(x_i - g_k)^T.
# Indicii: parcurgeți grupurile cu for; folosiți np.zeros((m,m)).
# TODO:
print("\n--- CERINTA 4 ---")
SSW = np.zeros((m, m))
for idx, grup in enumerate(grupuri):
    X_k = X[y == grup]
    X_k_centrat = X_k - G[idx]
    SSW += X_k_centrat.T @ X_k_centrat
print("SSW:\n", np.round(SSW, 4))

# CERINȚA 5 – Calculați matricea inter-grup SSB.
# SSB = sum_k n_k (g_k - x_bar)(g_k - x_bar)^T.
# Verificați SST ≈ SSW + SSB cu np.allclose().
# TODO:
print("\n--- CERINTA 5 ---")
SSB = np.zeros((m, m))
for idx, grup in enumerate(grupuri):
    diff = (G[idx] - x_bar).reshape(-1, 1)  # vector col (m, 1)
    SSB += n_k[idx] * (diff @ diff.T)

print("SSB:\n", np.round(SSB, 4))
identitate_ss = np.allclose(SST, SSW + SSB)

# CERINȚA 6 – Calculați matricile de covarianță T, W, B.
# Convenția din curs: T = SST/n; W = SSW/n; B = SSB/n.
# Verificați T ≈ W + B. Nu confundați cu MST/MSW/MSB.
# TODO:
print("\n--- CERINȚA 6 ---")
T = SST / n
W = SSW / n
B = SSB / n

# CERINȚA 7 – Calculați varianța totală și varianța generalizată.
# Varianța totală: trace(T), trace(W), trace(B).
# Varianța generalizată: det(T), det(W), det(B).
# Indicii: np.trace(), np.linalg.det(). Comentați eventuale valori ~0.
# TODO:
print("\n--- CERINȚA 7 ---")
var_tot_T, var_tot_W, var_tot_B = np.trace(T), np.trace(W), np.trace(B)
var_gen_T, var_gen_W, var_gen_B = np.linalg.det(T), np.linalg.det(W), np.linalg.det(B)

# CERINȚA 8 – Calculați matricile medii de împrăștiere.
# MST = SST/(n-1), MSW = SSW/(n-q), MSB = SSB/(q-1).
# Verificați că n > q și q > 1.
# TODO:
assert n > q and q > 1, "Condițiile n > q și q > 1 nu sunt îndeplinite!"
MST = SST / (n - 1)
MSW = SSW / (n - q)
MSB = SSB / (q - 1)

# CERINȚA 9 – Teste univariate pentru fiecare predictor.
# Formula din curs: F_j = MSB[j,j] / MSW[j,j].
# Grade de libertate: (q-1, n-q).
# Indiciu: scipy.stats.f.sf(F_j, q-1, n-q) pentru p-value.
# Construiți tabel: predictor, F, p_value, semnificativ_la_0_05.
# TODO:
print("\n--- CERINȚA 9 ---")
rezultate_anova = []
for j, col in enumerate(predictori):
    F_j = MSB[j, j] / MSW[j, j]
    p_val = stats.f.sf(F_j, q - 1, n - q)
    rezultate_anova.append({
        "predictor": col,
        "F": F_j,
        "p_value": p_val,
        "semnificativ_la_0_05": p_val < 0.05
    })

df_anova = pd.DataFrame(rezultate_anova).set_index("predictor")
print(df_anova.round(6))

# CERINȚA 10 – Indicator global și interpretare.
# Calculați Lambda Wilks = det(SSW)/det(SST), dacă determinantul
# numitorului este nenul; alternativ folosiți slogdet pentru stabilitate.
# NOTĂ: nu aplicați direct o distribuție F obișnuită lui Lambda.
# Formula de aproximare F globală din Curs 8 se discută separat.
# TODO:
print("\n--- CERINȚA 10 ---")
det_SST = np.linalg.det(SST)
det_SSW = np.linalg.det(SSW)

if not np.isclose(det_SST, 0):
    lambda_wilks = det_SSW / det_SST
else:
    # Alternativă stabilă numeric folosind slogdet
    _, logdet_SSW = np.linalg.slogdet(SSW)
    _, logdet_SST = np.linalg.slogdet(SST)
    lambda_wilks = np.exp(logdet_SSW - logdet_SST)

print(f"Lambda Wilks (det(SSW)/det(SST)): {lambda_wilks:.6f}")

# CERINȚA 11 – Reprezentare grafică și export.
# Funcția scatter_grupuri() este oferită. Alegeți doi predictori.
# Salvați tabelele și matricele în data_out/ și graficul în graphics/.
# Indicii: pd.DataFrame(...), salveaza_csv(), scatter_grupuri().
# TODO:
print("\n--- CERINȚA 11 ---")
# Alegem cei mai discriminanți doi predictori (după valoarea F cea mai mare)
top_2 = df_anova["F"].nlargest(2).index.tolist()
scatter_grupuri(
    df=date,
    x=top_2[0],
    y=top_2[1],
    grup=tinta,
    destinatie=GRAPHICS / "scatter_grupuri.png",
    afiseaza=False
)

# Salvarea tabelelor și matricilor în data_out/
salveaza_csv(df_centre, DATA_OUT / "centre_grupuri.csv")
salveaza_csv(df_anova, DATA_OUT / "teste_univariate_F.csv")
salveaza_csv(pd.DataFrame(SST, index=predictori, columns=predictori), DATA_OUT / "matrice_SST.csv")
salveaza_csv(pd.DataFrame(SSW, index=predictori, columns=predictori), DATA_OUT / "matrice_SSW.csv")
salveaza_csv(pd.DataFrame(SSB, index=predictori, columns=predictori), DATA_OUT / "matrice_SSB.csv")
salveaza_csv(pd.DataFrame(T, index=predictori, columns=predictori), DATA_OUT / "matrice_T.csv")
salveaza_csv(pd.DataFrame(W, index=predictori, columns=predictori), DATA_OUT / "matrice_W.csv")
salveaza_csv(pd.DataFrame(B, index=predictori, columns=predictori), DATA_OUT / "matrice_B.csv")

# CERINȚA 12 – Interpretare (6–10 propoziții).
# Ce grupuri au centre diferite? Ce predictori discriminează mai bine?
# Cum se compară împrăștierea intra- și inter-grup?
# Ce spune Lambda despre separarea grupurilor?
# Ce limitări are analiza pe un set demonstrativ?
# Completați Interpretare.txt (nu introduceți răspunsuri aici).
# TODO:
"""
Model pentru Interpretare.txt:

Analiza discriminantă a fost aplicată pe un eșantion de n observații împărțite în q clase,
folosind 4 indicatori cantitativi. Compararea vectorilor medie pe grupuri (matricea G) arată
diferențe vizibile între centrele claselor, în special între grupurile extreme. Conform testelor
univariate ANOVA (statistica F), predictorii cu cele mai mari valori F și p-value < 0.05 au
cea mai mare putere individuală de discriminare între clase. Descompunerea împrăștierii totale
evidențiază faptul că o pondere semnificativă din variația datelor provine din diferențele
inter-grup (SSB / trace(B)), raportată la dispersia internă a claselor (SSW / trace(W)).
Notăm că determinantul matricei B este zero deoarece rangul acesteia este cel mult q - 1,
fiind mai mic decât numărul predictorilor (m = 4). Indicatorul global Lambda Wilks are o valoare
apropiată de 0 (sau sub 0.5, în funcție de date), ceea ce confirmă o separare globală bună
între grupuri în spațiul multidimensional. Totuși, fiind un set de date demonstrativ, rezultatele
pot fi influențate de dimensiunea redusă a eșantionului și de ipotezele teoretice (normalitate
multivariată și egalitatea matricilor de covarianță intra-grup), necesitând validare pe date noi.
"""

print("\\nProiect pregătit. Completați TODO-urile în ordinea cerințelor.")
