import pandas as pd
import sqlite3

def build_db():
    
    df = pd.read_csv('./datos_gaia.csv')

    columns = ['Plx', 'Gmag', 'BPmag', 'RPmag']
    df = df.dropna(subset=columns)

    df = df[df['Plx'] > 0]

    conn = sqlite3.connect('datos_mision.db')

    df.to_sql('fuentes_gaia', conn, if_exists='replace', index=False)

    conn.close()

if __name__ == "__main__":
    build_db()