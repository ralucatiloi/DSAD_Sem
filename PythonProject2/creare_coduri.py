import pandas as pd

# 1. Datele pentru Coduri_Regiuni.csv (cele 8 regiuni de dezvoltare ale României)
regiuni_data = {
    'Cod_Regiune': ['RO11', 'RO12', 'RO21', 'RO22', 'RO31', 'RO32', 'RO41', 'RO42'],
    'Regiune': ['Nord-Vest', 'Centru', 'Nord-Est', 'Sud-Est', 'Sud-Muntenia', 'Bucuresti-Ilfov', 'Sud-Vest Oltenia', 'Vest']
}
df_regiuni = pd.DataFrame(regiuni_data)
df_regiuni.to_csv('Coduri_Regiuni.csv', index=False)

# 2. Datele pentru Coduri_Judete.csv (maparea fiecărui indicativ de județ la regiune)
judete_map = {
    'ab': 'Centru', 'ar': 'Vest', 'ag': 'Sud-Muntenia', 'bc': 'Nord-Est', 'bh': 'Nord-Vest',
    'bn': 'Nord-Vest', 'bt': 'Nord-Est', 'bv': 'Centru', 'br': 'Sud-Est', 'bz': 'Sud-Est',
    'cs': 'Vest', 'cl': 'Sud-Muntenia', 'cj': 'Nord-Vest', 'ct': 'Sud-Est', 'cv': 'Centru',
    'db': 'Sud-Muntenia', 'dj': 'Sud-Vest Oltenia', 'gl': 'Sud-Est', 'gr': 'Sud-Muntenia',
    'gj': 'Sud-Vest Oltenia', 'hr': 'Centru', 'hd': 'Vest', 'il': 'Sud-Muntenia', 'is': 'Nord-Est',
    'if': 'Bucuresti-Ilfov', 'mm': 'Nord-Vest', 'mh': 'Sud-Vest Oltenia', 'ms': 'Centru',
    'nt': 'Nord-Est', 'ot': 'Sud-Vest Oltenia', 'ph': 'Sud-Muntenia', 'sm': 'Nord-Vest',
    'sj': 'Nord-Vest', 'sb': 'Centru', 'sv': 'Nord-Est', 'tr': 'Sud-Muntenia', 'tm': 'Vest',
    'tl': 'Sud-Est', 'vs': 'Nord-Est', 'vl': 'Sud-Vest Oltenia', 'vn': 'Sud-Est', 'b': 'Bucuresti-Ilfov'
}

df_cod_jud = pd.DataFrame(list(judete_map.items()), columns=['Judet', 'Regiune'])
df_cod_jud.to_csv('Coduri_Judete.csv', index=False)

print("Fișierele Coduri_Regiuni.csv și Coduri_Judete.csv au fost create cu succes!")