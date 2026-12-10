# Seminarul 4 – Analiza în componente principale (PCA) cu Python

**Tema:** Analiza distribuției haplogrupurilor Y-DNA în 39 de țări europene, folosind 12 variabile numerice.

Scopul seminarului este să aplicăm PCA pentru a reduce numărul variabilelor, păstrând cât mai multă informație din datele inițiale.

## 1. Structura proiectului

- `main.py` – programul principal, în care executăm analiza.
- `functii.py` – funcțiile pentru completarea valorilor lipsă, PCA și tabelul varianței.
- `grafice.py` – funcția pentru Scree Plot.
- `.env` – configurarea directoarelor.
- `requirements.txt` – bibliotecile necesare.
- `data_in/Y_DNA_Tari.csv` – datele de intrare.
- `data_out/` și `graphics/` – rezultatele generate.

## 2. Instalarea în PyCharm

Deschidem proiectul, apoi terminalul PyCharm și executăm:

```bash
python -m pip install -r requirements.txt
```

Rulăm `main.py`. Programul se oprește între etape prin `input()`, iar pentru continuare apăsăm ENTER.

## 3. Bibliotecile utilizate

```python
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

Aceste biblioteci sunt deja dezvoltate și disponibile în Python sau instalate separat. **Nu creăm noi funcțiile lor, ci le importăm și le apelăm.**

- `os` – lucrul cu directoare și fișiere.
- `numpy` – calcule numerice și matrici.
- `pandas` – citirea și prelucrarea datelor.
- `matplotlib` – generarea și afișarea graficelor.

## 4. Funcțiile folosite în proiect

| Funcție | Cine o definește? | Ce face? |
|---|---|---|
| `pd.read_csv()` | Pandas | Citește fișierul CSV. |
| `head()` | Pandas | Afișează primele rânduri. |
| `isna().sum()` | Pandas | Numără valorile lipsă. |
| `to_numpy()` | Pandas | Transformă datele într-o matrice NumPy. |
| `np.mean()` | NumPy | Calculează mediile. |
| `np.std()` | NumPy | Calculează abaterile standard. |
| `np.corrcoef()` | NumPy | Calculează matricea de corelație. |
| `np.linalg.eigh()` | NumPy | Calculează valorile și vectorii proprii. |
| `np.argsort()` | NumPy | Determină ordinea valorilor. |
| `to_csv()` | Pandas | Salvează rezultatele într-un CSV. |
| `plt.plot()` | Matplotlib | Desenează graficul. |
| `plt.savefig()` | Matplotlib | Salvează graficul ca imagine. |
| `plt.show()` | Matplotlib | Afișează graficul pe ecran. |
| `input()` | Python | Așteaptă introducerea unei valori sau apăsarea ENTER. |

**Toate funcțiile din tabel sunt deja implementate. Noi doar le folosim.**

## 5. Funcțiile definite în fișierele proiectului

În `functii.py` sunt definite:

- `nan_replace_df()` – completează valorile lipsă.
- `acp()` – realizează calculele PCA.
- `tabelare_varianta()` – construiește tabelul varianței.

În `grafice.py` este definită:

- `plot_varianta()` – construiește Scree Plot.

Acestea sunt **funcții proprii proiectului**, nu funcții standard din Python. Dacă fișierele sunt deja furnizate, nu trebuie să le scriem din nou, ci doar să le importăm și să le apelăm.

Exemplu:

```python
from functii import nan_replace_df, tabelare_varianta

nan_replace_df(set_date)
t_varianta = tabelare_varianta(alpha)
```

În varianta actuală a lui `main.py`, PCA și graficul sunt realizate direct cu NumPy și Matplotlib, fără apelarea funcțiilor `acp()` și `plot_varianta()`.

## 6. Ce definim noi în `main.py`?

În programul principal scriem instrucțiunile care leagă toate etapele analizei: citirea datelor, selectarea variabilelor, standardizarea, PCA, salvarea rezultatelor și afișarea graficului.

Definim și o funcție simplă pentru pauze:

```python
def pauza():
    input("\nApasati ENTER pentru a continua...")
```

Aici **`pauza()` este creată de noi**, folosind `def`, în timp ce `input()` este deja definită în Python.

Un alt exemplu:

```python
plt.show(block=True)
```

- `plt.show()` – funcție deja definită în Matplotlib.
- `block=True` – argument prin care solicităm ca programul să aștepte închiderea ferestrei graficului, într-un mediu grafic compatibil.
- Nu creăm o funcție nouă; doar apelăm una existentă.

## 7. Rezultatele analizei

Programul afișează în consolă mediile, abaterile standard, matricea de corelație, valorile proprii și numărul componentelor selectate.

Sunt generate două fișiere:

- `data_out/Varianta.csv` – tabelul varianței explicate.
- `graphics/Scree_Plot_Y_DNA.png` – graficul valorilor proprii.

Pentru selectarea componentelor folosim criteriul Kaiser (valori proprii mai mari decât 1) și pragul de minimum 80% din varianța cumulată.

## 8. Concluzie

În acest seminar utilizăm funcții existente din bibliotecile Python și funcții definite în proiect pentru a realiza o analiză PCA completă.

**Important este să înțelegem ce face fiecare funcție, ce date primește, ce rezultat produce și cum interpretăm rezultatele obținute**, nu să memorăm implementarea internă a bibliotecilor.