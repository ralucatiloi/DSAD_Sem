
"""Analiza activității firmelor în anul 2014 – prelucrare cu Pandas."""




# 1 punct din oficiu.



import os
import pandas as pd

df_firme = pd.read_csv("data_in/I2014.csv")
df_pop = pd.read_csv("data_in/PopulatieLocalitati.csv")

df = df_firme.merge(df_pop[["Siruta", "Judet", "Populatie"]], on="Siruta", how="inner")

# CERINȚA 1 (2 puncte) – Output1.csv
# Calculați raportul dintre cifra de afaceri și numărul de salariați
# Indicii: .loc[], .copy(), /, .sort_values(), .to_csv(index=False).
#col noua
# Ordonați descrescător după raport.
# pentru localitățile cu NrSal > 0.
# Coloane: Siruta, DenLocalitate, Raport CA/NrSal.

c1 = df.loc[df["NrSal"] > 0, ["Siruta", "DenLocalitate", "TotalCifraAfaceri", "NrSal"]].copy()

c1["Raport CA/NrSal"] = c1["TotalCifraAfaceri"] / c1["NrSal"]

c1 = c1[["Siruta", "DenLocalitate", "Raport CA/NrSal"]].sort_values(by="Raport CA/NrSal", ascending=False)
c1.to_csv("Output1.csv", index=False)
print("\n--Cerinta 1--\n")
print(c1)


# CERINȚA 2 (2 puncte) – Output2.csv
# Calculați numărul de salariați la 1000 de locuitori pentru fiecare județ.
# Coloane: Judet, Rata Ocuparii. Ordonați descrescător după rată.
# Atenție: utilizați totalul salariaților / totalul populației pe județ,
# nu media ratelor calculate separat pentru localități.

# Indicii: .groupby("Judet"), .sum(), filtrare Populatie > 0.
df_pop_poz = df.loc[df["Populatie"] > 0].copy()
jud_c2 = df_pop_poz.groupby("Judet")[["NrSal", "Populatie"]].sum().reset_index()
jud_c2["Rata Ocuparii"] = (jud_c2["NrSal"] / jud_c2["Populatie"]) * 1000
#sort desc
c2 = jud_c2[["Judet", "Rata Ocuparii"]].sort_values(by="Rata Ocuparii", ascending=False)
c2.to_csv("Output2.csv", index=False)
print("\n\n\n\n--Cerinta 2--\n")
print(c2)



# CERINȚA 3 (2 puncte) – Output3.csv
# Identificați localitatea cu cel mai mare profit pe locuitor din fiecare județ.
# Coloane: Judet, Localitate.
# Indicii: filtrați Populatie > 0, calculați TotalProfit / Populatie,
# .sort_values(), .drop_duplicates("Judet"), .rename().
#ordine descresc
#luam val cea mai mare pentru fiecare jud si in rest stergem duplicatele fiec judet


c3_temp = df.loc[df["Populatie"] > 0].copy()
c3_temp["Profit_Locuitor"] = c3_temp["TotalProfit"] / c3_temp["Populatie"]
c3_sorted = c3_temp.sort_values(by="Profit_Locuitor", ascending=False)
c3 = (
    c3_sorted.drop_duplicates("Judet")[["Judet", "DenLocalitate"]]
    .rename(columns={"DenLocalitate": "Localitate"})
    .sort_values(by="Judet")
)
c3.to_csv("Output3.csv", index=False)
print("\n\n\n\n--Cerinta 3--\n")
print(c3)


# CERINȚA 4 (3 puncte) – Output4.csv
# Calculați media ponderată cu populația localităților pentru indicatorii:
# NrFirme, NrSal, TotalCifraAfaceri, TotalProfit, TotalPierdere.
# Coloane: Judet și cele cinci valori medii.
# Indicii: indicator * Populatie, .groupby("Judet").sum(),
# împărțire la suma populației din județ.
# Formula: media ponderată = suma(indicator_i * populație_i) /
#                             suma(populație_i).

# impartim suma prod la pop jud
# inmultim fiec vwl cu pop ei
# adunam prod pe jud si pop pe jud

indicatori = ["NrFirme", "NrSal", "TotalCifraAfaceri", "TotalProfit", "TotalPierdere"]


ponderate = df[indicatori].mul(df["Populatie"], axis=0)
ponderate["Judet"] = df["Judet"]

sume_pond = ponderate.groupby("Judet")[indicatori].sum()
pop_jud = df.groupby("Judet")["Populatie"].sum()

c4 = sume_pond.div(pop_jud, axis=0).reset_index()
c4.to_csv("Output4.csv", index=False)

print("\n\n\n\n--Cerinta 4--\n")
print(c4)


print("\n\nAfisare 6")
c6 = c2[["Rata Ocuparii"]].round(2)
c6.to_csv("Output6.csv", index=False)
print(c6)


if os.path.exists("data_out"):
    c1.to_csv("data_out/Output1.csv", index=False)
    c2.to_csv("data_out/Output2.csv", index=False)
    c3.to_csv("data_out/Output3.csv", index=False)
    c4.to_csv("data_out/Output4.csv", index=False)
    c6.to_csv("data_out/Output6.csv", index=False)



print("\n\n\nfisierele generate cu succes\n\n")


