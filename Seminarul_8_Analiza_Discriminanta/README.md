# Seminarul 8 – Analiza discriminantă | Proiect pentru studenți

Bazat pe **Curs8.pdf**: eșantion de bază, predictori, grupuri,
centre de grup, matrici SST/SSW/SSB, covarianțe T/W/B, varianță totală
și generalizată, test F univariat și Lambda Wilks.

## Pornire în PyCharm
1. Deschideți folderul proiectului.
2. Selectați Python 3.10+.
3. Instalați: `python -m pip install -r requirements.txt`
4. Citiți fișa de seminar și completați TODO-urile din `main.py`.
5. Rulați `python main.py`.
6. Verificați fișierele generate în `data_out/` și `graphics/`.

## Date
`data_in/observatii_grupuri.csv` – **date sintetice demonstrative**,
36 observații, 3 grupuri, 4 predictori; nu sunt date reale și nu
reprezintă rezultatele unui studiu empiric.

## Structură
- `.env` – directoare și parametri
- `main.py` – 12 cerințe cu indicii, fără rezolvări
- `functii.py` – validare și export, oferite
- `grafice.py` – reprezentare scatter, oferită
- `Interpretare.txt` – întrebări de interpretare
- `data_out/`, `graphics/` – rezultate produse după completarea codului

## De predat
`main.py` completat; tabelele cu centrele grupurilor, SST/SSW/SSB,
T/W/B, testele F, Lambda; un grafic și `Interpretare.txt`.

**Atenție:** această fișă pune accentul pe indicatorii de împrăștiere
și testele din Cursul 8. Nu include clasificare predictivă LDA și nu
confundă coeficientul Lambda Wilks cu un test F direct.
