# Seminarul 4 – Analiza în componente principale (PCA) cu Python

**Tema:** Analiza distribuției a 12 haplogrupuri Y-DNA în 39 de țări. Scopul este să reducem numărul variabilelor, păstrând cât mai mult din variația datelor.

## 1. Structura proiectului

- `main.py` – etapele analizei, explicațiile și pauzele pentru prezentare.
- `functii.py` – funcțiile proprii proiectului pentru valori lipsă, PCA și tabelul varianței.
- `grafice.py` – funcții proprii pentru reprezentări grafice.
- `.env` – căile către foldere; `requirements.txt` – bibliotecile de instalat.
- `data_in/ADN/Y_DNA_Tari.csv` – fișierul de intrare (sau calea configurată în `.env`).
- `data_out/Varianta.csv` și `data_out/grafice/Scree_Plot_Y_DNA.png` – rezultate implicite. Dacă `.env` stabilește alte foldere, rezultatele se salvează acolo.

## 2. Instalare și rulare în PyCharm

Deschideți proiectul, configurați interpretul Python și rulați în terminal:

```bash
python -m pip install -r requirements.txt
```

Apoi executați `main.py`. Programul afișează rezultate pe etape și așteaptă apăsarea tastei **ENTER**. La etapa Scree Plot, graficul este salvat și afișat prin Matplotlib, dacă mediul permite o fereastră interactivă.

## 3. Funcții și comenzi: cine le-a creat și ce fac?

**Din Python și bibliotecile instalate – doar le apelăm:**

| Comandă | Ce face / ce înseamnă argumentele |
|---|---|
| `print(...)` | Afișează mesaje sau rezultate în consolă. |
| `input(...)` | Așteaptă introducerea unui text sau apăsarea ENTER. |
| `len(alpha)` | Returnează numărul de elemente. |
| `os.getenv("DATA_FOLDER", "data_in/ADN")` | Citește o setare; al doilea argument este valoarea implicită. |
| `os.path.join(...)` | Construiește calea către un fișier sau folder. |
| `os.makedirs(..., exist_ok=True)` | Creează folderul dacă lipsește; acceptă unul deja existent. |
| `pd.read_csv(..., index_col=0)` | Citește CSV-ul; prima coloană devine index. |
| `set_date.head()` | Afișează primele cinci rânduri. |
| `set_date.shape` | Proprietate: numărul de rânduri și coloane (fără paranteze). |
| `set_date.columns.tolist()` | Obține lista denumirilor coloanelor. |
| `set_date.isna().sum()` | Numără valorile lipsă pe fiecare coloană. |
| `to_numpy(dtype=float)` | Transformă tabelul într-o matrice numerică. |
| `np.round(x, 3)` | Afișează valorile rotunjite la trei zecimale. |
| `np.mean(x, axis=0)` | Calculează media fiecărei coloane. |
| `np.std(x, axis=0, ddof=0)` | Calculează abaterea standard populațională pe coloane. |
| `np.corrcoef(x, rowvar=False)` | Calculează corelațiile dintre coloane (variabilele). |
| `np.linalg.eigh(R)` | Calculează valorile și vectorii proprii ai matricei simetrice `R`. |
| `np.argsort(alpha)[::-1]` | Găsește ordinea de sortare, apoi o inversează (descrescător). |
| `np.sum(alpha > 1)` | Numără valorile proprii mai mari decât 1 (Kaiser). |
| `np.searchsorted(procente, 80)` | Găsește poziția de inserare a pragului 80 într-un șir crescător. |
| `t_varianta.to_csv(...)` | Salvează tabelul ca fișier CSV. |

**Din Matplotlib – nu le definim noi:**

| Comandă | Ce face |
|---|---|
| `plt.figure(figsize=(10, 6))` | Creează figura cu dimensiunea de 10 × 6 inci. |
| `plt.plot(..., marker="o", linewidth=2)` | Desenează curba cu puncte circulare și linie de grosime 2. |
| `plt.axhline(y=1, linestyle="--")` | Desenează linia orizontală pentru pragul Kaiser. |
| `plt.title(...)`, `plt.xlabel(...)`, `plt.ylabel(...)` | Adaugă titlul și denumirile axelor. |
| `plt.xticks(...)`, `plt.grid(...)`, `plt.legend()` | Configurează marcajele, grila și legenda. |
| `plt.tight_layout()` | Ajustează spațierea figurii. |
| `plt.savefig(..., dpi=300)` | Salvează graficul ca imagine la rezoluție de 300 DPI. |
| `plt.show(block=True)` | Solicită afișarea graficului și așteptarea închiderii ferestrei, dacă backend-ul este interactiv. `block=True` este un **argument**, nu o funcție creată de noi. |
| `plt.close()` | Închide figura curentă. |

**Funcții proprii proiectului – sunt definite în fișierele furnizate:**

- `nan_replace_df(set_date)` – tratează valorile lipsă conform implementării din `functii.py`; este apelată de `main.py`.
- `tabelare_varianta(alpha)` – construiește tabelul varianței; este apelată de `main.py`.
- `acp(x)` – funcție PCA din `functii.py`, **disponibilă, dar neapelată** în varianta actuală de `main.py`.
- `plot_varianta(...)` – funcție din `grafice.py`, **disponibilă, dar neapelată** în varianta actuală: graficul este desenat direct cu Matplotlib.

**Funcția definită de noi în `main.py`:**

```python
def pauza():
    input("\nApasati ENTER pentru a continua...")
```

`def` definește o funcție nouă, `pauza` este numele ales de noi, iar `input()` este o funcție deja existentă în Python. `pauza()` o apelează.

## 4. Etapele analizei

1. Citim fișierul CSV și verificăm datele.
2. Completăm valorile lipsă și selectăm cele 12 variabile numerice.
3. Calculăm mediile și abaterile; `x_c = x - medii` centrează datele, iar `x_std = x_c / abateri` le standardizează.
4. Calculăm matricea de corelație `R` (12 × 12). Corelațiile apropiate de +1 sau −1 indică legături liniare puternice; cele apropiate de 0 indică o legătură liniară slabă.
5. Aplicăm PCA pe `R`, ordonăm valorile proprii și construim tabelul varianței.
6. Salvăm `Varianta.csv` și generăm Scree Plot. Pe axa X sunt componentele, iar pe axa Y valorile proprii.
7. Comparăm criteriul Kaiser (valoare proprie > 1) cu pragul de cel puțin 80% din varianța cumulată.

## 5. Ce trebuie urmărit în rezultate?

Matricea numerică trebuie să aibă **39 × 12**, tabelul varianței **12 componente**, iar procentul cumulat final să fie aproximativ **100%**. Interpretăm unde începe să se aplatizeze Scree Plot și justificăm numărul de componente păstrate.

**De reținut:** funcțiile din biblioteci sunt deja implementate și doar le apelăm; funcțiile din `functii.py`/`grafice.py` sunt proprii proiectului; `pauza()` este definită de noi în `main.py`.
