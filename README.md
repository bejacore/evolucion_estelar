# Evolución Estelar (Arqueología Galáctica)

Este repositorio contiene un pipeline automatizado para la descarga, 
procesamiento y análisis físico de datos astronómicos. El objetivo principal es 
construir un Diagrama Hertzsprung-Russell (HR) a partir de una muestra de 
estrellas, permitiendo la identificación de distintas poblaciones estelares.

## Análisis y Resultados

### Fundamento Matemático

Los datos crudos de Gaia proporcionan parámetros observables. Para construir el 
Diagrama HR, convertimos las magnitudes aparentes en absolutas utilizando el 
módulo de la distancia. Dado que el paralaje ($\pi$) está medido en milisegundos 
de arco (mas), la distancia ($d$) en parsecs y la Magnitud Absoluta ($M_G$) se 
derivan de la siguiente manera: 

$$d = \frac{1000}{\pi}$$

$$M_G = m_G - 5 \log_{10}(d) + 5$$

### Interpretación del Diagrama HR

A continuación se presenta el diagrama color-magnitud generado por el pipeline: 

![Diagrama HR](./resultado.png) 

Al analizar la fotometría de esta muestra, se identifica las siguientes estructuras físicas:

1. **Secuencia Principal:** Es la banda diagonal predominante que cruza el 
gráfico. Las estrellas ubicadas en esta región, como nuestro Sol, se encuentran 
en una fase estable de equilibrio hidrostático, fusionando hidrógeno en helio en 
sus núcleos. La distribución va desde estrellas calientes, masivas y luminosas 
(arriba a la izquierda) hasta enanas rojas frías y tenues (abajo a la derecha).
2. **Rama de las Gigantes Rojas:** Corresponde a la población estelar que se 
desvía hacia la esquina superior derecha del diagrama (alto índice de color 
$BP-RP$, indicando menor temperatura superficial, pero con alta luminosidad o 
valores bajos de $M_G$). Estas estrellas han agotado el hidrógeno en sus 
núcleos, experimentando una expansión de sus capas externas y un enfriamiento 
superficial, mientras fusionan capas de hidrógeno alrededor de un núcleo inerte 
de helio.

## Uso y Reproducibilidad

El diseño del pipeline asegura que el análisis completo se ejecute sin 
intervención humana. Desde la terminal, ejecute el script principal:

```bash
# Otorga permisos de ejecución (solo la primera vez)
chmod +x pipeline.sh

# Ejecuta el pipeline
./pipeline.sh
```

El script descargará los datos, construirá la base de datos y generará el 
archivo `resultado.png` en el directorio raíz.