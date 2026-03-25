#!/bin/bash

echo "Iniciando pipeline de Evolución Estelar...\n"

echo "Descargando datos de Gaia...\n"
URL="https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync?request=doQuery&lang=ADQL&format=csv&query=SELECT+TOP+50000+Source,Plx,Gmag,BPmag,RPmag+FROM+%22I/355/gaiadr3%22+WHERE+Plx%3E5"
wget -q -O datos_gaia.csv "$URL"
echo "Descarga completada.\n\n"

echo "Construyendo base de datos...\n"
python3 constructor_db.py
echo "Base de datos construida.\n\n"

echo "Generando Diagrama Hertzsprung-Russell...\n"
python3 analisis_visual.py
echo "Imagen resultado.png generada correctamente.\n\n"

echo "¡Melo!, pipeline ejecutado exitosamente"
echo "Revisa el diagrama resultado.png."