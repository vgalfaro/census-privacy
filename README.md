# census-privacy

Análisis del riesgo de reidentificación en los microdatos públicos del Censo de Población y Vivienda 2024 de Chile (INE).

## Contexto

El Censo publica microdatos a nivel de persona sin identificadores directos (nombre, RUT, dirección), pero sí con **cuasi-identificadores** (comuna, edad, sexo, lugar de nacimiento, escolaridad, ocupación, etc.) que, combinados entre sí o con información externa, pueden permitir reidentificar a las personas encuestadas.

Este proyecto cuantifica ese riesgo:

- Mide **riesgo global** (fragmentación del dataset) y **riesgo base / tasa de unicidad** (proporción de personas con una combinación de atributos exclusiva) para distintos conjuntos de cuasi-identificadores.
- Evalúa el **poder identificador** de cada variable mediante un análisis *leave-one-out*.
- Busca combinaciones de variables de alto riesgo con un algoritmo **glotón (greedy)**.
- Georreferencia el riesgo por comuna y lo visualiza en mapas de coropletas.

## Estructura del repositorio

```
census-privacy/
├── scr/
│   ├── analisis-riesgo.ipynb        # Definición de QIs/atributos sensibles, métricas de riesgo,
│   │                                 # leave-one-out, algoritmo glotón
│   ├── analisis-geografico.ipynb    # Cálculo de riesgo por comuna y mapas de coropletas
│   └── utils.py                     # Funciones de riesgo reutilizadas por ambos notebooks
├── others/
│   ├── slide-3MThesis.pdf           # Slide ganadora del concurso "Tu Investigación en 3 Minutos"
│   └── poster-WSMDS.pdf             # Póster presentado en el WSMDS 2026 (PUC Chile)
├── .gitignore
└── README.md
```

Las siguientes carpetas son usadas por los notebooks pero **no están versionadas** (ver `.gitignore`), ya que contienen datos, resultados derivados o archivos pesados que cada quien debe generar/descargar localmente:

| Carpeta        | Contenido esperado                                                                                                                              |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `databases/`   | CSVs de entrada: `personas_censo2024.csv`, `division_politico_administrativo.csv`, `cod_territoriales.csv`, `cod_territoriales_especificos.csv` |
| `cartography/` | Shapefiles del INE por región (ej. `SHP_APC2023_R13/Comunal.shp`)                                                                               |
| `risk/`        | CSVs de riesgo por comuna generados por `analisis-geografico.ipynb`                                                                             |
| `resources/`   | Mapas e imágenes exportadas (PNG)                                                                                                               |
| `env_censo/`   | Entorno virtual / dependencias locales                                                                                                          |

## Requisitos

Los notebooks usan [RAPIDS cuDF](https://docs.rapids.ai/api/cudf/stable/) como reemplazo acelerado por GPU de `pandas` (`import cudf as pd`), además de `pandas`, `geopandas`, `numpy` y `matplotlib`. Se necesita una GPU NVIDIA con CUDA para ejecutar `analisis-riesgo.ipynb`; `analisis-geografico.ipynb` combina `pandas`/`geopandas` con `cudf`.

## Uso

1. Colocar los CSV del Censo y de codificación territorial en `databases/`.
2. Para el análisis geográfico, colocar los shapefiles comunales del INE en `cartography/`.
3. Ejecutar `scr/analisis-riesgo.ipynb` para clasificar variables, calcular riesgo global/base por feature y por combinaciones, y correr el algoritmo glotón.
4. Ejecutar `scr/analisis-geografico.ipynb` para exportar el riesgo por comuna a `risk/riesgo-por-comuna.csv` y generar los mapas de coropletas en `resources/`.

## Métricas de riesgo

Sea $N$ el total de personas y $n$ la cantidad de vectores (combinaciones de cuasi-identificadores) únicos. Para cada vector $k$ con frecuencia $f_k$:

- **Riesgo individual**: $r_k = 1/f_k$
- **Riesgo global**: $R_{global} = n/N$ (fracción de vectores distintos sobre el total de personas)
- **Riesgo base / tasa de unicidad**: proporción de personas cuyo vector tiene $f_k = 1$, es decir, son identificables de forma única con esos atributos

Estas funciones están implementadas en [scr/utils.py](scr/utils.py).

## Material de difusión

En [`others/`](others/) se encuentra el material con el que se ha presentado este trabajo:

- [`slide-3MThesis.pdf`](others/slide-3MThesis.pdf): slide ganadora del concurso **"Tu Investigación en 3 Minutos"**.
- [`poster-WSMDS.pdf`](others/poster-WSMDS.pdf): póster presentado en el **Workshop on Statistical Modeling and Data Science 2026**, organizado por la Facultad de Matemáticas de la Pontificia Universidad Católica de Chile.
