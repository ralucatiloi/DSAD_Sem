#TEMA 3



import os
from dotenv import load_dotenv
load_dotenv()
print(os.getenv("NUME_APLICATIE"))


import numpy as np
import pandas as pd



df_ind = pd.read_csv("IndustriaAlimentara.csv", index_col=0)
df_pop = pd.read_csv("PopulatieLocalitati.csv", index_col=0)
df = df_ind.merge(df_pop, left_index=True, right_index=True)

coloane_non_activitati = ["Judet", "Regiune", "Localitate", "Populatie"]
coloane_activitati = [
    col for col in df_ind.columns if col not in coloane_non_activitati
]



#1


df["Total_Angajati"] = df[coloane_activitati].sum(axis=1)

cerinta1 = df_ind[df["Total_Angajati"]>0]
cerinta1.to_csv("Cerinta1.csv")
print(cerinta1.head())





#2

procente_loc = (
    df[coloane_activitati].div(df["Total_Angajati"], axis=0) * 100
).fillna(0)

cerinta2 = procente_loc
cerinta2.to_csv("Cerinta2.csv")
print(cerinta2.head())



# 3

df_judete = df.groupby("Judet")[["Total_Angajati", "Populatie"]].sum().reset_index()
df_judete["Pondere"]=df_judete["Total_Angajati"]/df_judete["Populatie"]

cerinta3=df_judete.sort_values(by="Pondere", ascending=False)
cerinta3.to_csv("Cerinta3.csv")
print(cerinta3.head())




#4

df_judete_activ=df.groupby("Judet")[coloane_activitati].sum()
activitate_sup=df_judete_activ.idxmax(axis=1)

cerinta4= pd.DataFrame({
    "Judet":activitate_sup.index,
    "Activitate":activitate_sup.values
})
cerinta4.to_csv("Cerinta4.csv")
print(cerinta4.head())



#5

df_cod_jud=pd.read_csv("Coduri_Judete.csv")
df["Judet"]=df["Judet"].astype(str).str.lower()
df_cod_jud["Judet"]=df_cod_jud["Judet"].astype(str).str.lower()
df=df.merge(df_cod_jud, on="Judet", how="left")

ponderate=df[coloane_activitati].mul(df["Populatie"],axis=0)
ponderate["Regiune"]=df["Regiune"]

sume_ponderate = ponderate.groupby("Regiune")[coloane_activitati].sum()
pop_regiuni=df.groupby("Regiune")["Populatie"].sum()

cerinta5=sume_ponderate.div(pop_regiuni,axis=0)
cerinta5.to_csv("Cerinta5.csv")
print(cerinta5.head())




#6

pop_nationala=df["Populatie"].sum()
ang_nationali=df[coloane_activitati].sum()
df_jud = df.groupby("Judet")[coloane_activitati + ["Populatie"]].sum()

pondere_pop_jud= df_jud["Populatie"]/pop_nationala

cerinta6 = pd.DataFrame(index=df_jud.index)

for act in coloane_activitati:
    pondere_act_jud=df_jud[act]/ang_nationali[act]
    cerinta6[act]=pondere_act_jud/pondere_pop_jud



cerinta6.to_csv("Cerinta6.csv")
print(cerinta6.head())