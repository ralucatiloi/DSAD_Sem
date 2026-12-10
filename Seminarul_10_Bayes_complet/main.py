import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.special import logsumexp
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, cohen_kappa_score

# Folderele sunt raportate la locatia acestui script.
P = Path(__file__).resolve().parent
DATA = P / "data_in"
OUT = P / "data_out"
OUT.mkdir(exist_ok=True)

np.set_printoptions(precision=4, suppress=True)
pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)





# CERINȚA 1 – Probabilitatea totală și Bayes
# Exemplu didactic cu două cauze; valorile pot fi modificate.

print("\nCERINȚA 1 — Probabilitatea totală și Bayes")
prior_cauze = np.array([0.6, 0.4])
p_eveniment_cond = np.array([0.2, 0.7])
p_eveniment = np.sum(prior_cauze * p_eveniment_cond)
posteriori_cauze = prior_cauze * p_eveniment_cond / p_eveniment
print(f"P(A) = {p_eveniment:.4f}")
print("P(cauza | A) =", posteriori_cauze)
print(f"Verificare suma posteriorilor = {posteriori_cauze.sum():.6f}")

# CERINȚA 2 – Citirea și separarea datelor

print("\nCERINȚA 2 — Citirea și separarea datelor")
fisier_date = DATA / "observatii_grupuri.csv"
if not fisier_date.exists():
    raise FileNotFoundError(
        f"Nu găsesc {fisier_date}. Păstrează folderul data_in lângă acest script."
    )

df = pd.read_csv(fisier_date)
coloana_tinta = "Grup"
coloane_predictori = [c for c in df.columns if c not in ("ID", coloana_tinta)]
X = df[coloane_predictori].astype(float)
y = df[coloana_tinta].astype(str)

X_train_df, X_test_df, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
clase = np.array(sorted(y_train.unique()))
X_train = X_train_df.to_numpy(dtype=float)
X_test = X_test_df.to_numpy(dtype=float)
y_train_np = y_train.to_numpy()
y_test_np = y_test.to_numpy()
n_train, m = X_train.shape
n_test = X_test.shape[0]
q = len(clase)

print(f"Date: {df.shape[0]} observații, {m} predictori.")
print(f"Train: {n_train}; test: {n_test}; clase: {clase.tolist()}")
print("Predictori:", coloane_predictori)


# CERINȚA 3 – Probabilități apriorice (estimate numai din train)

print("\nCERINȚA 3 — Probabilități apriorice")
frecvente = pd.Series(y_train_np).value_counts().reindex(clase, fill_value=0)
priori = (frecvente / n_train).to_numpy(dtype=float)
print("Frecvențe train:")
print(frecvente)
print("Priorii:", dict(zip(clase, priori)))


# CERINȚA 4 – Densitate prin histograme, margini comune

print("\nCERINȚA 4 — Densitate prin histograme")
valori = X_train_df["Indicator_1"].to_numpy()
nr_binuri = 8
margini = np.histogram_bin_edges(valori, bins=nr_binuri)
densitati_hist = {}
for k in clase:
    valori_k = X_train_df.loc[y_train == k, "Indicator_1"].to_numpy()
    dens, _ = np.histogram(valori_k, bins=margini, density=True)
    densitati_hist[k] = dens
    aria = np.sum(dens * np.diff(margini))
    print(f"{k}: densități={np.round(dens, 4)}; aria={aria:.6f}")

fig, ax = plt.subplots(figsize=(8, 5))
for k in clase:
    valori_k = X_train_df.loc[y_train == k, "Indicator_1"].to_numpy()
    ax.hist(valori_k, bins=margini, density=True, histtype="step",
            linewidth=2, label=str(k))
ax.set_title("Densitatea Indicator_1 pe clase (train)")
ax.set_xlabel("Indicator_1")
ax.set_ylabel("Densitate")
ax.legend()
ax.grid(alpha=0.25)
fig.tight_layout()
fig.savefig(OUT / "04_histograme_densitate.png", dpi=150)
plt.close(fig)


# CERINȚA 5 – Centre și covarianță totală comună
# T = Xc.T @ Xc / n, unde Xc conține abaterile față de centrul clasei.

print("\nCERINȚA 5 — Centre și covarianță totală")
centre = np.vstack([X_train[y_train_np == k].mean(axis=0) for k in clase])
centre_df = pd.DataFrame(centre, index=clase, columns=coloane_predictori)
print("Centrele claselor:")
print(centre_df)

# Centrare în interiorul fiecărei clase (matricea comună within-class).
Xc = np.empty_like(X_train, dtype=float)
for i, k in enumerate(clase):
    mask = (y_train_np == k)
    Xc[mask] = X_train[mask] - centre[i]
T = (Xc.T @ Xc) / n_train
semn, logdet_T = np.linalg.slogdet(T)
if semn <= 0:
    raise np.linalg.LinAlgError(
        "Matricea T nu este pozitiv definită. Verifică predictorii sau datele."
    )
print("Matricea T:")
print(pd.DataFrame(T, index=coloane_predictori, columns=coloane_predictori))
print(f"det(T) = {np.linalg.det(T):.8g}; log|T| = {logdet_T:.6f}")


# CERINȚA 6 – Distanțe Mahalanobis pătratice pentru setul test

print("\nCERINȚA 6 — Distanțe Mahalanobis")
diferente = X_test[:, None, :] - centre[None, :, :]  # n_test x q x m
D2 = np.empty((n_test, q), dtype=float)
for i in range(n_test):
    for j in range(q):
        rezolvare = np.linalg.solve(T, diferente[i, j])
        D2[i, j] = diferente[i, j] @ rezolvare
print(pd.DataFrame(D2, columns=[f"d²({k})" for k in clase]))


# CERINȚA 7 – Densități Gaussiene și posteriori

print("\nCERINȚA 7 — Densități Gaussiene și posteriori")
log_densitati = -0.5 * (m * np.log(2 * np.pi) + logdet_T + D2)
log_joint = log_densitati + np.log(priori)[None, :]
log_evidenta = logsumexp(log_joint, axis=1, keepdims=True)
posteriori_test = np.exp(log_joint - log_evidenta)
print("Posteriori (fiecare rând trebuie să însumeze 1):")
print(pd.DataFrame(posteriori_test, columns=clase))
print("Sume pe rând:", posteriori_test.sum(axis=1))


# CERINȚA 8 – Funcții de clasificare Bayes

print("\nCERINȚA 8 — Funcții de clasificare")
F = np.linalg.solve(T, centre.T).T  # q x m
F0 = np.array([
    -0.5 * centre[i] @ F[i] + np.log(priori[i])
    for i in range(q)
])
print("Coeficienți F:")
print(pd.DataFrame(F, index=clase, columns=coloane_predictori))
print("Constante F0:", dict(zip(clase, F0)))


# CERINȚA 9 – Scoruri și cele trei reguli Bayes echivalente

print("\nCERINȚA 9 — Scoruri și regula Bayes")
scoruri = X_test @ F.T + F0
pred_scor = clase[np.argmax(scoruri, axis=1)]
pred_posterior = clase[np.argmax(posteriori_test, axis=1)]
criteriu_dist = D2 - 2 * np.log(priori)[None, :]
pred_dist = clase[np.argmin(criteriu_dist, axis=1)]

print("Scoruri:")
print(pd.DataFrame(scoruri, columns=clase))
print("Predicții prin scor maxim:       ", pred_scor)
print("Predicții prin posterior maxim:  ", pred_posterior)
print("Predicții prin distanță penaliz.:", pred_dist)
print("Scor și posterior echivalente:", np.array_equal(pred_scor, pred_posterior))
print("Scor și distanță echivalente:  ", np.array_equal(pred_scor, pred_dist))


# CERINȚA 10 – Efectul priorilor și clasificarea observațiilor noi

print("\nCERINȚA 10 — Efectul priorilor și observații noi")
priori_alt = np.array([0.1, 0.2, 0.7], dtype=float)
if q != 3:
    raise ValueError("Scenariul alternativ 0.1/0.2/0.7 presupune exact 3 clase.")
if not np.isclose(priori_alt.sum(), 1):
    raise ValueError("Priorii alternativi trebuie să însumeze 1.")

# Ajustăm scorurile/posteriorii doar prin schimbarea priorilor; modelul nu se reantrenează.
scoruri_alt = scoruri + np.log(priori_alt)[None, :] - np.log(priori)[None, :]
pred_alt = clase[np.argmax(scoruri_alt, axis=1)]
print("Predicții cu priori estimați:", pred_scor)
print("Predicții cu priori 0.1/0.2/0.7:", pred_alt)

fisier_noi = DATA / "observatii_noi.csv"
if fisier_noi.exists():
    df_noi = pd.read_csv(fisier_noi)
    X_noi = df_noi[coloane_predictori].to_numpy(dtype=float)
    diferente_noi = X_noi[:, None, :] - centre[None, :, :]
    D2_noi = np.empty((len(X_noi), q), dtype=float)
    for i in range(len(X_noi)):
        for j in range(q):
            rez = np.linalg.solve(T, diferente_noi[i, j])
            D2_noi[i, j] = diferente_noi[i, j] @ rez

    logdens_noi = -0.5 * (m * np.log(2 * np.pi) + logdet_T + D2_noi)
    logjoint_noi = logdens_noi + np.log(priori)[None, :]
    post_noi = np.exp(logjoint_noi - logsumexp(logjoint_noi, axis=1, keepdims=True))
    scor_noi = X_noi @ F.T + F0
    pred_noi = clase[np.argmax(scor_noi, axis=1)]

    scor_noi_alt = scor_noi + np.log(priori_alt)[None, :] - np.log(priori)[None, :]
    pred_noi_alt = clase[np.argmax(scor_noi_alt, axis=1)]
    rezultate_noi = pd.DataFrame({
        "ID": df_noi["ID"] if "ID" in df_noi.columns else np.arange(len(X_noi)),
        "Clasa_priori_train": pred_noi,
        "Clasa_priori_alternativi": pred_noi_alt,
    })
    for j, k in enumerate(clase):
        rezultate_noi[f"P({k})"] = post_noi[:, j]
    print("Clasificarea observațiilor noi:")
    print(rezultate_noi)
    rezultate_noi.to_csv(OUT / "10_observatii_noi.csv", index=False)
else:
    print("Nu există observatii_noi.csv; sar peste clasificarea observațiilor noi.")


# CERINȚA 11 – Matrice de confuzie și acuratețe

print("\nCERINȚA 11 — Matrice de confuzie și acuratețe")
C = confusion_matrix(y_test_np, pred_scor, labels=clase)
suport = C.sum(axis=1)
acurateti_clasa = np.divide(
    np.diag(C), suport, out=np.zeros(q, dtype=float), where=suport != 0
)
acuratete_medie = acurateti_clasa.mean()
acuratete_globala = np.trace(C) / C.sum()
print("Matrice de confuzie (rânduri=reale, coloane=prezise):")
print(pd.DataFrame(C, index=clase, columns=clase))
print("Acuratețe pe clase:", dict(zip(clase, acurateti_clasa)))
print(f"Acuratețe medie pe clase = {acuratete_medie:.4f}")
print(f"Acuratețe globală        = {acuratete_globala:.4f}")

fig, ax = plt.subplots(figsize=(6, 5))
im = ax.imshow(C)
ax.set_xticks(range(q), labels=clase)
ax.set_yticks(range(q), labels=clase)
ax.set_xlabel("Clasa prezisă")
ax.set_ylabel("Clasa reală")
ax.set_title("Matricea de confuzie — set test")
for i in range(q):
    for j in range(q):
        ax.text(j, i, str(C[i, j]), ha="center", va="center")
fig.colorbar(im, ax=ax, label="Număr observații")
fig.tight_layout()
fig.savefig(OUT / "11_matrice_confuzie.png", dpi=150)
plt.close(fig)


# CERINȚA 12 – Cohen-Kappa și verificare sklearn

print("\nCERINȚA 12 — Indicele Cohen-Kappa")
N = C.sum()
marginale_randuri = C.sum(axis=1)
marginale_coloane = C.sum(axis=0)
P_e = np.sum(marginale_randuri * marginale_coloane) / (N ** 2)
kappa_manual = (acuratete_globala - P_e) / (1 - P_e) if not np.isclose(P_e, 1) else np.nan
kappa_sklearn = cohen_kappa_score(y_test_np, pred_scor, labels=clase)
print(f"Acord așteptat P_e = {P_e:.6f}")
print(f"Kappa calculat manual = {kappa_manual:.6f}")
print(f"Kappa sklearn         = {kappa_sklearn:.6f}")
print("Verificare:", np.isclose(kappa_manual, kappa_sklearn, equal_nan=True))


# Salvarea rezultatelor numerice

rezultate_test = pd.DataFrame({
    "Clasa_reala": y_test_np,
    "Clasa_prezisa": pred_scor,
    "Clasa_priori_alternativi": pred_alt,
})
for j, k in enumerate(clase):
    rezultate_test[f"P({k})"] = posteriori_test[:, j]
    rezultate_test[f"d2({k})"] = D2[:, j]
rezultate_test.to_csv(OUT / "rezultate_test.csv", index=False)

pd.DataFrame(C, index=clase, columns=clase).to_csv(OUT / "matrice_confuzie.csv")
centre_df.to_csv(OUT / "centre_clase.csv")
pd.DataFrame(T, index=coloane_predictori, columns=coloane_predictori).to_csv(
    OUT / "matrice_T.csv"
)

print(f"Rezultatele și graficele au fost salvate în: {OUT}")

