import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt




import os

import numpy as np

import pandas as pd

from dotenv import load_dotenv

from functii import nan_replace_df, tabelare_varianta


def pauza():
    input("\nApasati ENTER pentru a continua...")


print("=" * 60)
print("SEMINAR 4 - ANALIZA IN COMPONENTE PRINCIPALE")
print("Distributia haplogrupurilor Y-DNA")
print("=" * 60)

# Apelam functia definita de noi.
pauza()


load_dotenv()


data_folder = os.getenv("DATA_FOLDER", "data_in/ADN")

output_folder = os.getenv("OUTPUT_FOLDER", "data_out")

graphics_folder = os.getenv(
    "GRAPHICS_FOLDER",
    os.path.join(output_folder, "grafice")
)


os.makedirs(output_folder, exist_ok=True)
os.makedirs(graphics_folder, exist_ok=True)

print("\nFolderul cu date:", data_folder)
print("Folderul pentru rezultate:", output_folder)
print("Folderul pentru grafice:", graphics_folder)

pauza()



cale_fisier = os.path.join(
    data_folder,
    "Y_DNA_Tari.csv"
)

set_date = pd.read_csv(cale_fisier, index_col=0)

# Fara argumente, afiseaza primele 5 randuri.

print("\nPrimele cinci inregistrari:")
print(set_date.head())

# shape este o proprietate, nu o functie.


print("\nDimensiunea tabelului:")
print(set_date.shape)


print("\nDenumirile coloanelor:")
print(set_date.columns.tolist())




print("\nNumarul valorilor lipsa:")
print(set_date.isna().sum())

pauza()




rezultat_nan = nan_replace_df(set_date)


if isinstance(rezultat_nan, pd.DataFrame):
    set_date = rezultat_nan

print("\nValori lipsa dupa prelucrare:")
print(set_date.isna().sum())


variabile_observate = [
    "I1", "I2a", "I2b", "R1a", "R1b", "G",
    "J2", "J1", "E1b1b", "T", "Q", "N"
]


x = set_date[variabile_observate].to_numpy(dtype=float)

print("\nVariabilele selectate:")
print(variabile_observate)


print("\nDimensiunea matricei x:")
print(x.shape)


print("\nPrimele cinci randuri ale matricei x:")
print(np.round(x[:5], 3))


if not np.isfinite(x).all():
    raise ValueError(
        "Matricea x contine valori lipsa sau invalide."
    )

pauza()






medii = np.mean(x, axis=0)


abateri = np.std(x, axis=0, ddof=0)

print("\nMediile variabilelor:")
print(np.round(medii, 3))

print("\nAbaterile standard:")
print(np.round(abateri, 3))


x_c = x - medii


if np.any(abateri == 0):
    raise ValueError(
        "Exista variabile cu abatere standard zero."
    )



x_std = x_c / abateri

print("\nPrimele cinci randuri din matricea centrata:")
print(np.round(x_c[:5], 3))

print("\nPrimele cinci randuri din matricea standardizata:")
print(np.round(x_std[:5], 3))

print("\nMediile dupa standardizare:")
print(np.round(np.mean(x_std, axis=0), 3))

print("\nAbaterile standard dupa standardizare:")
print(np.round(np.std(x_std, axis=0, ddof=0), 3))

pauza()


from functii import acp
from grafice import plot_varianta




R = np.corrcoef(x_std, rowvar=False)

print("\n--- Cerinta 5: Matricea de corelatie R (rotunjita la 3 zecimale) ---")
print(np.round(R, 3))

pauza()




alpha, a = acp(x_std)

print("\n--- Cerinta 6: Valorile proprii ordonate descrescator (alpha) ---")
print(np.round(alpha, 3))
print(f"\nComponenta cu cea mai mare valoare proprie este C1, avand valoarea: {alpha[0]:.3f}")

pauza()


tabel_varianta = tabelare_varianta(alpha)

print("\n--- Cerinta 7: Tabelul variantei ---")
print(tabel_varianta.round(3))

pauza()




cale_export_csv = os.path.join(output_folder, "Varianta.csv")

tabel_varianta.round(3).to_csv(cale_export_csv)

if os.path.exists(cale_export_csv):
    print(f"\n--- Cerinta 8: Fisierul '{cale_export_csv}' a fost salvat cu succes! ---")

pauza()




cale_grafic = os.path.join(graphics_folder, "ScreePlot.png")

print("\n--- Cerinta 9: Generare Scree Plot ---")
plot_varianta(alpha, cale_grafic=cale_grafic, scal=True, procent_minimal=80)

pauza()




kaiser_comp = np.sum(alpha > 1)

peste_80_comp = np.where(tabel_varianta['Procent cumulat'].values >= 80)[0][0] + 1

print("\n--- Cerinta 10: Numar de componente recomandate ---")
print(f"1. Criteriul Kaiser (valori proprii > 1) recomanda: {kaiser_comp} componente.")
print(f"2. Pragul de 80% varianta cumulata recomanda: {peste_80_comp} componente.")


print("ANALIZA A FOST FINALIZATA CU SUCCES!")

