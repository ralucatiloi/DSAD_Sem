# Seminarul 5 – PCA | Varianta pentru studenți

**Date sintetice:** 40 de companii fictive și 8 indicatori energetici. Nu sunt date reale.

## Pornire
1. Deschideți acest folder în PyCharm, cu Python 3.10+.
2. Instalați bibliotecile: `python -m pip install -r requirements.txt`.
3. Citiți fișa `Seminarul_5_Fisa_Studenti.docx`.
4. Completați `TODO`-urile din `main.py` în ordinea cerințelor.
5. Rulați `python main.py` și verificați fișierele din `data_out` și `graphics`.

## Ce este deja oferit?
- CSV-ul, configurarea `.env` și bibliotecile necesare.
- `functii.py`: `pregatire_date()`, `acp()`, `tabel_varianta()`.
- `grafice.py`: `grafic_scoruri()`.
- În `main.py`: citirea datelor, excluderea coloanei `ID`, pregătirea și calculul PCA.

## Ce implementați voi?
Scoruri, tabelul scorurilor, corelații factoriale, clasamente, apelul graficului și interpretare. **Nu sunt incluse rezolvările.**

**Atenție:** coloana `ID` este un identificator numeric și nu trebuie inclusă în matricea PCA.
