# Seminarul 7 – Rotația factorilor (Varimax) | Varianta pentru studenți

**Studiu de caz:** șase variabile (V1–V6) și doi factori (F1, F2).
Datele reprezintă o **matrice demonstrativă de corelații factoriale**, nu observații brute și nici rezultate obținute dintr-un set real de date.

## Obiectiv
Înțelegerea rotației ortogonale Varimax: calcularea criteriului, construirea matricei de rotație, aplicarea rotației și compararea încărcărilor factoriale.

## Pornire în PyCharm
1. Dezarhivați proiectul și deschideți folderul `Seminar7`.
2. Selectați un interpretor Python 3.10+.
3. Instalați dependențele: `python -m pip install -r requirements.txt`.
4. Citiți `Seminarul_7_Fisa_Studenti_Varimax.docx`.
5. Completați TODO-urile din `main.py`, în ordine.
6. Rulați `python main.py` și verificați rezultatele în `data_out/` și `graphics/`.

## Structura proiectului
- `.env` – directoare, fișierul de intrare, afișarea graficelor, unghiul exemplului.
- `data_in/Corelatii_Factoriale_Initiale.csv` – matricea L inițială (6 × 2).
- `main.py` – cele **10 cerințe**, numai cu indicii, fără rezolvări.
- `functii.py` – funcții auxiliare oferite pentru validare și salvare.
- `grafice.py` – funcția oferită pentru desenarea cercului corelațiilor.
- `requirements.txt` – bibliotecile necesare.
- `data_out/` – fișierele CSV rezultate.
- `graphics/` – graficele rezultate.
- `Interpretare.txt` – răspunsurile la cerința 10.

## Ce este deja oferit?
Citirea CSV, configurarea proiectului, validarea matricei, salvarea tabelelor și funcția de desenare. **Nu sunt implementate calculele Varimax.**

## Ce implementați voi?
1. Definirea matricei L.
2. Pătratele încărcărilor.
3. Media pătratelor pe factor.
4. Criteriul Varimax inițial.
5. Matricea de rotație pentru unghiul dat.
6. Încărcările factoriale rotite.
7. Verificarea ortogonalității și conservării varianței.
8. Căutarea unghiului optim.
9. Salvarea tabelelor și generarea graficelor.
10. Interpretarea rezultatelor.

## Rezultate de predat
`main.py` completat, `data_out/L_initial.csv`, `data_out/L_varimax.csv`,
`data_out/R_rotatie.csv`, `graphics/Corelatii_initiale.png`,
`graphics/Corelatii_varimax.png` și `Interpretare.txt`.

**Atenție:** pentru o rotație ortogonală se conservă suma pătratelor încărcărilor pe ansamblul factorilor reținuți, nu neapărat suma pe fiecare factor separat. Semnul și ordinea factorilor pot diferi fără a schimba interpretarea de fond.

Nu modificați `functii.py` și `grafice.py` decât dacă vi se cere explicit.
