# ============================================================
# SEMINAR 4 - GRAFICUL VARIANTEI (SCREE PLOT)
# ============================================================

import numpy as np
import matplotlib.pyplot as plt


# 1. REPREZENTAM VALORILE PROPRII
def plot_varianta(alpha, cale_grafic, scal=True, procent_minimal=80):
    # x = numerele componentelor: 1, 2, 3, ...
    x = np.arange(1, len(alpha) + 1)

    plt.figure(figsize=(9, 6))
    plt.plot(x, alpha, marker='o')
    plt.title('Scree Plot - PCA Y-DNA')
    plt.xlabel('Componenta principala')
    plt.ylabel('Valoare proprie (varianta)')
    plt.xticks(x)
    plt.grid(True)

    # Criteriul Kaiser: pastram valorile proprii mai mari decat 1.
    if scal:
        plt.axhline(1, color='green', linestyle='--', label='Kaiser: valoare > 1')

    # Procentul cumulat ne arata cate componente explica cel putin 80%.
    procente_cumulate = np.cumsum(alpha * 100 / np.sum(alpha))
    k = np.where(procente_cumulate >= procent_minimal)[0][0] + 1
    plt.axvline(k, color='purple', linestyle='--', label=f'Prag {procent_minimal}%: {k} componente')
    plt.legend()
    plt.tight_layout()

    # Salvam graficul in folderul graphics, configurat in .env.
    plt.savefig(cale_grafic, dpi=150)
    plt.show()