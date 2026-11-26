# Segmentación de clientes de Banca Personas — Banco Financiero

Proyecto integrador del curso **Análisis Multivariado I** (ESAN, 2026-II) — Mg. Omar A. Chincaro Del C.

**Tema:** modelo de clusterización (análisis factorial + K-means) sobre una encuesta de actitudes financieras
de 1,002 clientes, para proponer estrategias de cross-selling, up-selling, fidelización y posicionamiento.

| Integrante | Parte | Notebook | Rama |
|---|---|---|---|
| Hugo | Coordinación, carátula, secciones 1–3, integración | `00_Notebook_Final.ipynb` | `main` |
| Roger | 4. EDA | `01_EDA.ipynb` | `eda-roger` |
| Deivis | 5.1 Análisis factorial | `02_Analisis_Factorial.ipynb` | `factorial-deivis` |
| Ana | 5.2 Clusterización y validación | `03_Clustering.ipynb` | `cluster-ana` |
| Miguel | 5.3 Perfilamiento, 6. Estrategias, 7. Conclusiones | `04_Perfilamiento.ipynb` | `perfil-miguel` |

El detalle de cada parte está en [`docs/PLAN_DE_TRABAJO.md`](docs/PLAN_DE_TRABAJO.md) y la forma de trabajar con Git y Colab en
[`docs/GUIA_GIT_COLAB.md`](docs/GUIA_GIT_COLAB.md).

## Estructura

```
banco_ProyFinal_AM/
├── data/
│   ├── raw/
│   │   ├── BASE_SEGMENTACION.sav             # base original (SPSS)
│   │   ├── BASE_SEGMENTACION.csv             # la misma base en CSV (no necesita pyreadstat)
│   │   └── DICCIONARIO_PROYECTO_INTEGRADOR.xlsx
│   └── processed/                            # archivos que se pasan entre notebooks
├── notebooks/
│   ├── 00_Notebook_Final.ipynb               # entrega final (carátula, secciones 1–7)
│   ├── 01_EDA.ipynb
│   ├── 02_Analisis_Factorial.ipynb
│   ├── 03_Clustering.ipynb
│   └── 04_Perfilamiento.ipynb
├── reports/
│   ├── figuras/                              # PNG que genera cada notebook
│   └── informe_borrador.md                   # texto del informe (secciones 1–3 listas)
├── src/config.py                             # rutas, semilla, ítems, temas, etiquetas y funciones comunes
├── docs/
└── requirements.txt
```

## Cadena de trabajo

```
01_EDA ──► base_limpia.csv ──► 02_Analisis_Factorial ──► scores_factoriales.csv
                                                         nombres_factores.csv
                                         │
                                         ▼
               03_Clustering ──► base_segmentada.csv ──► 04_Perfilamiento ──► perfiles_segmentos.csv
                                                                          │
                                                                          ▼
                                                                00_Notebook_Final
```

| Archivo en `data/processed/` | Lo genera | Columnas obligatorias |
|---|---|---|
| `base_limpia.csv` | Roger | `Enc, s1_1 … s1_47` |
| `scores_factoriales.csv` | Deivis | `Enc, Factor_1 … Factor_k` |
| `cargas_factoriales.csv` | Deivis | `item, Factor_1 … Factor_k` |
| `nombres_factores.csv` | Deivis | `factor, nombre, items_clave` |
| `base_segmentada.csv` | Ana | `Enc, Factor_1 … Factor_k, SEGMENTO` (1 a k) |
| `perfiles_segmentos.csv` | Miguel | `SEGMENTO, nombre, clientes, porcentaje, rasgos_clave` |

## Cómo empezar (Colab)

1. Abre [colab.research.google.com](https://colab.research.google.com) → **Archivo → Abrir notebook → GitHub**, pega
   `Hugo275-maker/banco_ProyFinal_AM`, elige tu rama y abre tu notebook.
2. Ejecuta la primera celda (**Configuración común**): clona el repo, se ubica en la raíz y carga `src/config.py`.
3. Usa `cargar_base()` / `cargar_base_limpia()` para leer los datos y `guardar_fig()` / `guardar_csv()` para guardar resultados.
4. Guarda con **Archivo → Guardar una copia en GitHub** en tu rama.

> Si el repo es **privado**, el `git clone` de la primera celda pide credenciales: ver la sección "Repo privado" en la guía.

## Reglas del equipo

- Semilla única: `SEED = 123` (`random_state=SEED` en todo).
- Cada uno edita **solo su notebook**; Hugo fusiona las ramas en `main`.
- Antes de subir: **Entorno de ejecución → Reiniciar y ejecutar todo** y verificar que corre sin errores.
- Figuras con prefijo de tu notebook: `01_top2box.png`, `02_screeplot.png`, `03_silueta.png`, `04_heatmap_perfiles.png`.
- No cambiar los nombres de columnas de los archivos de `data/processed/`.

## Datos

- 1,002 encuestas (`Enc`) y 47 afirmaciones `s1_1 … s1_47` en escala Likert de 1 a 5. Sin valores perdidos ni duplicados.
- La base no tiene variables demográficas: la segmentación es **actitudinal**.
- El texto de cada ítem está en `ETIQUETAS` y su tema en `TEMAS` (`src/config.py`).
