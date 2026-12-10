import numpy as np
import pandas as pd


# 1. COMPLETAM VALORILE LIPSA (DACA EXISTA)
def nan_replace_df(t):
    for coloana in t.columns:
        if t[coloana].isna().any():
            if pd.api.types.is_numeric_dtype(t[coloana]):
                t[coloana] = t[coloana].fillna(t[coloana].mean())
            else:
                t[coloana] = t[coloana].fillna(t[coloana].mode()[0])
    return t


# 2. ANALIZA IN COMPONENTE PRINCIPALE (PCA)
def acp(x, scal=True, ddof=0):
    n, m = x.shape
    x_ = x - np.mean(x, axis=0)

    if scal:
        abateri = np.std(x, axis=0, ddof=ddof)
        if np.any(abateri == 0):
            raise ValueError('O coloana are abaterea standard zero.')
        x_ = x_ / abateri

    R = (x_.T @ x_) / (n - ddof)

    valori, vectori = np.linalg.eigh(R)

    ordine = np.argsort(valori)[::-1]
    alpha = valori[ordine]
    a = vectori[:, ordine]
    return alpha, a


# 3. TABELUL VARIANTEI
def tabelare_varianta(alpha):
    procente = alpha * 100 / np.sum(alpha)

    t = pd.DataFrame({
        'Varianta': alpha,
        'Varianta cumulata': np.cumsum(alpha),
        'Procent varianta': procente,
        'Procent cumulat': np.cumsum(procente)
    }, index=['C' + str(i + 1) for i in range(len(alpha))])
    t.index.name = 'Componenta'
    return t