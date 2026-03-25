import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def generate_analysis():
    # Extracción de datos desde SQLite
    conn = sqlite3.connect('datos_mision.db')
    query = "SELECT Plx, Gmag, BPmag, RPmag FROM fuentes_gaia"
    df = pd.read_sql_query(query, conn)
    conn.close()

    # Cálculos
    # El paralaje (Plx) en Gaia está en milisegundos de arco (mas).
    # La distancia en parsecs se calcula como: d = 1000 / Plx
    df['Distancia_pc'] = 1000.0 / df['Plx']

    # Magnitud Absoluta (M_G): M = m - 5*log10(d) + 5
    df['Mag_Absoluta_G'] = df['Gmag'] - 5 * np.log10(df['Distancia_pc']) + 5

    # Índice de Color (BP - RP)
    df['BP_RP'] = df['BPmag'] - df['RPmag']

    # Generación del Diagrama Hertzsprung-Russell
    plt.figure(figsize=(10, 8))
    
    # Gráfica
    scatter = plt.scatter(df['BP_RP'], df['Mag_Absoluta_G'], 
                          s=2, alpha=0.6, c=df['BP_RP'], cmap='coolwarm')
    
    # En astronomía, tenemos las cosas al revés
    plt.gca().invert_yaxis()
    
    plt.xlabel('Índice de Color ($BP - RP$) [Mag]', fontsize=12)
    plt.ylabel('Magnitud Absoluta ($M_G$) [Mag]', fontsize=12)
    plt.title('Diagrama Hertzsprung-Russell', fontsize=14)
    
    plt.grid(True, linestyle='--', alpha=0.3)
    plt.colorbar(scatter, label='Índice de Color BP-RP')
    
    # Se guarda el resultado
    plt.savefig('resultado.png', dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    generate_analysis()